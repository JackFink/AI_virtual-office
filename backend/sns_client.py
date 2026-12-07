"""
SNS 채널 하이브리드 연결 관리 클라이언트
- 지원 플랫폼 (6개): instagram, threads, x, youtube, facebook, linkedin
- 각 채널별로 두 가지 방식을 모두 지원:
  1) 공식 API / OAuth 2.0 토큰 저장 및 읽기 전용 엔드포인트 실검증
  2) 전용 브라우저(네이버 웨일 기본 · Chrome · Edge) 격리 프로필 CDP 로그인 세션 열기/관리
     (로그인/2FA/CAPTCHA 우회 금지 — 사용자가 직접 수동 로그인)
"""
from __future__ import annotations

import json
import os
import subprocess
import threading
import time
from typing import Any, Dict, List, Optional

import requests

from backend.browser_agent import (
    _wait_cdp_ready,
    bring_cdp_page_to_front,
    close_cdp_browser,
    detect_installed_browsers,
    find_local_browser_exe,
    is_non_interactive_desktop,
    probe_cdp_ready,
)
from backend.config_paths import (
    BOT_PROFILES_DIR,
    SNS_CHANNELS_CONFIG_FILE,
    ensure_config_directories,
)

_SNS_LOCK = threading.RLock()
_SNS_BROWSER_PROCS: Dict[str, Dict[str, Any]] = {}

VALID_BROWSER_TYPES = ("whale", "chrome", "edge")
VALID_CONNECTION_MODES = ("hybrid", "api", "browser")

SNS_PLATFORMS: List[Dict[str, Any]] = [
    {
        "id": "instagram",
        "name": "Instagram",
        "label_ko": "인스타그램",
        "default_cdp_port": 19291,
        "login_url": "https://www.instagram.com/accounts/login/",
        "home_url": "https://www.instagram.com/",
        "dev_console_url": "https://developers.facebook.com/apps/",
        "account_id_label": "IG 비즈니스/크리에이터 ID (또는 me)",
        "token_label": "Meta / Instagram Access Token",
        "api_key_label": "Meta App ID (선택)",
        "api_guide": "Meta Graph API(프로페셔널/비즈니스 계정) 토큰을 검증하거나 전용 브라우저로 직접 로그인합니다.",
    },
    {
        "id": "threads",
        "name": "Threads",
        "label_ko": "스레드",
        "default_cdp_port": 19292,
        "login_url": "https://www.threads.net/login",
        "home_url": "https://www.threads.net/",
        "dev_console_url": "https://developers.facebook.com/apps/",
        "account_id_label": "Threads User ID (선택)",
        "token_label": "Threads OAuth Access Token",
        "api_key_label": "Threads App ID (선택)",
        "api_guide": "Threads API(graph.threads.net) OAuth 토큰을 검증하거나 전용 브라우저로 로그인 세션을 유지합니다.",
    },
    {
        "id": "x",
        "name": "X",
        "label_ko": "X (구 트위터)",
        "default_cdp_port": 19293,
        "login_url": "https://x.com/i/flow/login",
        "home_url": "https://x.com/home",
        "dev_console_url": "https://developer.x.com/en/portal/dashboard",
        "account_id_label": "X User ID (선택)",
        "token_label": "OAuth 2.0 User Access Token (또는 Bearer)",
        "api_key_label": "Client ID / API Key (선택)",
        "api_guide": "X API v2(/2/users/me) 토큰 검증과 전용 브라우저 세션을 함께 관리합니다.",
    },
    {
        "id": "youtube",
        "name": "YouTube",
        "label_ko": "유튜브",
        "default_cdp_port": 19294,
        "login_url": "https://studio.youtube.com/",
        "home_url": "https://www.youtube.com/",
        "dev_console_url": "https://console.cloud.google.com/apis/library/youtube.googleapis.com",
        "account_id_label": "YouTube 채널 ID (UC..., API Key 조회 시 필요)",
        "token_label": "YouTube OAuth 2.0 Access Token (업로드/내 채널)",
        "api_key_label": "Google API Key (선택 · 채널 ID 조회용)",
        "api_guide": "YouTube Data API v3 토큰/API Key 확인 및 YouTube Studio 전용 브라우저 세션을 제공합니다.",
    },
    {
        "id": "facebook",
        "name": "Facebook",
        "label_ko": "페이스북 페이지",
        "default_cdp_port": 19295,
        "login_url": "https://www.facebook.com/login/",
        "home_url": "https://www.facebook.com/",
        "dev_console_url": "https://developers.facebook.com/apps/",
        "account_id_label": "Facebook Page ID (또는 me)",
        "token_label": "Facebook Page / User Access Token",
        "api_key_label": "Meta App ID (선택)",
        "api_guide": "Facebook Graph API(v21.0) 페이지 토큰을 확인하거나 전용 브라우저 세션을 연결합니다.",
    },
    {
        "id": "linkedin",
        "name": "LinkedIn",
        "label_ko": "링크드인",
        "default_cdp_port": 19296,
        "login_url": "https://www.linkedin.com/login",
        "home_url": "https://www.linkedin.com/feed/",
        "dev_console_url": "https://www.linkedin.com/developers/apps",
        "account_id_label": "Person/Organization URN 또는 ID (선택)",
        "token_label": "LinkedIn OAuth 2.0 Access Token",
        "api_key_label": "Client ID (선택)",
        "api_guide": "LinkedIn OAuth 2.0(/v2/userinfo) 토큰 검증과 전용 브라우저 세션을 함께 관리합니다.",
    },
]

_PLATFORM_MAP: Dict[str, Dict[str, Any]] = {p["id"]: p for p in SNS_PLATFORMS}


def _utc_now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _mask_secret(raw: str) -> str:
    s = str(raw or "").strip()
    if not s:
        return ""
    if len(s) <= 8:
        return "*" * len(s)
    return f"{s[:4]}****{s[-4:]}"


def _require_platform(platform: str) -> Dict[str, Any]:
    key = str(platform or "").strip().lower()
    meta = _PLATFORM_MAP.get(key)
    if not meta:
        supported = ", ".join(_PLATFORM_MAP.keys())
        raise ValueError(f"지원하지 않는 SNS 플랫폼입니다: {platform} (지원: {supported})")
    return meta


def _normalize_browser_type(raw: Any) -> str:
    val = str(raw or "").strip().lower()
    if val in VALID_BROWSER_TYPES:
        return val
    return "whale"


def _normalize_mode(raw: Any) -> str:
    val = str(raw or "").strip().lower()
    if val in VALID_CONNECTION_MODES:
        return val
    return "hybrid"


def _read_raw_store() -> Dict[str, Any]:
    if not SNS_CHANNELS_CONFIG_FILE.is_file():
        return {"channels": {}, "updated_at": ""}
    try:
        data = json.loads(SNS_CHANNELS_CONFIG_FILE.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return data
    except Exception:
        pass
    return {"channels": {}, "updated_at": ""}


def _write_raw_store(payload: Dict[str, Any]) -> None:
    SNS_CHANNELS_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = SNS_CHANNELS_CONFIG_FILE.with_suffix(SNS_CHANNELS_CONFIG_FILE.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(SNS_CHANNELS_CONFIG_FILE)


def _default_channel_record(meta: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "platform": meta["id"],
        "enabled": False,
        "connection_mode": "hybrid",
        "browser_type": "whale",
        "cdp_port": int(meta["default_cdp_port"]),
        "account_handle": "",
        "account_id": "",
        "api_key": "",
        "client_secret": "",
        "access_token": "",
        "api_connected": False,
        "verified_account": None,
        "last_verified_at": "",
        "last_error": "",
        "updated_at": "",
    }


def _load_channel_record(platform: str) -> Dict[str, Any]:
    meta = _require_platform(platform)
    store = _read_raw_store()
    channels = store.get("channels") if isinstance(store.get("channels"), dict) else {}
    raw = channels.get(meta["id"]) if isinstance(channels.get(meta["id"]), dict) else {}
    rec = _default_channel_record(meta)
    for k in ("enabled", "account_handle", "account_id", "api_key", "client_secret", "access_token", "api_connected", "verified_account", "last_verified_at", "last_error", "updated_at"):
        if k in raw and raw[k] is not None:
            rec[k] = raw[k]
    rec["enabled"] = bool(rec["enabled"])
    rec["connection_mode"] = _normalize_mode(raw.get("connection_mode"))
    rec["browser_type"] = _normalize_browser_type(raw.get("browser_type"))
    try:
        rec["cdp_port"] = int(raw.get("cdp_port") or meta["default_cdp_port"])
    except (TypeError, ValueError):
        rec["cdp_port"] = int(meta["default_cdp_port"])
    for text_k in ("account_handle", "account_id", "api_key", "client_secret", "access_token", "last_verified_at", "last_error", "updated_at"):
        rec[text_k] = str(rec.get(text_k) or "").strip()
    rec["api_connected"] = bool(rec["api_connected"])
    return rec


def _sanitize_channel_status(
    meta: Dict[str, Any],
    rec: Dict[str, Any],
    installed: Optional[Dict[str, Optional[str]]] = None,
) -> Dict[str, Any]:
    port = int(rec.get("cdp_port") or meta["default_cdp_port"])
    cdp_info = probe_cdp_ready(port, timeout_sec=0.25)
    btype = _normalize_browser_type(rec.get("browser_type"))
    profile_dir = (BOT_PROFILES_DIR / f"sns-{meta['id']}-{btype}").resolve()
    has_tok = bool(rec.get("access_token"))
    has_key = bool(rec.get("api_key"))
    has_sec = bool(rec.get("client_secret"))
    browser_running = cdp_info is not None
    connected = bool(rec.get("api_connected") or browser_running)
    return {
        "platform": meta["id"],
        "name": meta["name"],
        "label_ko": meta["label_ko"],
        "login_url": meta["login_url"],
        "home_url": meta["home_url"],
        "dev_console_url": meta["dev_console_url"],
        "account_id_label": meta["account_id_label"],
        "token_label": meta["token_label"],
        "api_key_label": meta["api_key_label"],
        "api_guide": meta["api_guide"],
        "enabled": bool(rec.get("enabled")),
        "connection_mode": rec.get("connection_mode") or "hybrid",
        "browser_type": btype,
        "cdp_port": port,
        "profile_dir": str(profile_dir),
        "browser_running": browser_running,
        "browser": (cdp_info or {}).get("Browser", ""),
        "account_handle": rec.get("account_handle") or "",
        "account_id": rec.get("account_id") or "",
        "has_access_token": has_tok,
        "access_token_preview": _mask_secret(rec.get("access_token") or ""),
        "has_api_key": has_key,
        "api_key_preview": _mask_secret(rec.get("api_key") or ""),
        "has_client_secret": has_sec,
        "api_connected": bool(rec.get("api_connected")),
        "verified_account": rec.get("verified_account"),
        "last_verified_at": rec.get("last_verified_at") or "",
        "last_error": rec.get("last_error") or "",
        "updated_at": rec.get("updated_at") or "",
        "connected": connected,
        "configured": bool(has_tok or has_key or rec.get("account_handle") or rec.get("account_id") or browser_running),
        "installed_browsers": installed if installed is not None else detect_installed_browsers(),
    }


def save_sns_channel_config(platform: str, updates: Dict[str, Any]) -> Dict[str, Any]:
    meta = _require_platform(platform)
    with _SNS_LOCK:
        store = _read_raw_store()
        channels = store.get("channels") if isinstance(store.get("channels"), dict) else {}
        rec = _load_channel_record(meta["id"])

        if "enabled" in updates and updates["enabled"] is not None:
            rec["enabled"] = bool(updates["enabled"])
        if "connection_mode" in updates and updates["connection_mode"] is not None:
            rec["connection_mode"] = _normalize_mode(updates["connection_mode"])
        if "browser_type" in updates and updates["browser_type"] is not None:
            rec["browser_type"] = _normalize_browser_type(updates["browser_type"])
        if "cdp_port" in updates and updates["cdp_port"] is not None:
            try:
                port_val = int(updates["cdp_port"])
                if not (1024 <= port_val <= 65535):
                    raise ValueError("CDP 포트는 1024~65535 사이여야 합니다.")
                rec["cdp_port"] = port_val
            except (TypeError, ValueError) as exc:
                raise ValueError(f"유효하지 않은 CDP 포트입니다: {exc}") from exc

        for k in ("account_handle", "account_id"):
            if k in updates and updates[k] is not None:
                rec[k] = str(updates[k]).strip()

        clear_creds = bool(updates.get("clear_credentials"))
        cred_changed = False
        for sec_k in ("access_token", "api_key", "client_secret"):
            if sec_k in updates and updates[sec_k] is not None:
                val = str(updates[sec_k]).strip()
                if val:
                    if val != rec.get(sec_k):
                        cred_changed = True
                    rec[sec_k] = val
                elif clear_creds:
                    rec[sec_k] = ""
                    cred_changed = True

        if clear_creds or cred_changed:
            rec["api_connected"] = False
            rec["verified_account"] = None
            rec["last_error"] = ""

        if rec["account_handle"] or rec["account_id"] or rec["access_token"] or rec["api_key"]:
            if "enabled" not in updates:
                rec["enabled"] = True

        rec["updated_at"] = _utc_now_iso()
        channels[meta["id"]] = rec
        store["channels"] = channels
        store["updated_at"] = rec["updated_at"]
        _write_raw_store(store)
        return _sanitize_channel_status(meta, rec)


def get_sns_channel_status(platform: str) -> Dict[str, Any]:
    meta = _require_platform(platform)
    with _SNS_LOCK:
        rec = _load_channel_record(meta["id"])
        return {"ok": True, "item": _sanitize_channel_status(meta, rec)}


def get_all_sns_status() -> Dict[str, Any]:
    installed = detect_installed_browsers()
    with _SNS_LOCK:
        items = [_sanitize_channel_status(meta, _load_channel_record(meta["id"]), installed=installed) for meta in SNS_PLATFORMS]
    connected_count = sum(1 for it in items if it.get("connected"))
    browser_active_count = sum(1 for it in items if it.get("browser_running"))
    api_connected_count = sum(1 for it in items if it.get("api_connected"))
    return {
        "ok": True,
        "total": len(items),
        "connected_count": connected_count,
        "api_connected_count": api_connected_count,
        "browser_active_count": browser_active_count,
        "installed_browsers": installed,
        "items": items,
    }


def _extract_api_error(resp: requests.Response) -> str:
    try:
        payload = resp.json()
        if isinstance(payload, dict):
            err = payload.get("error")
            if isinstance(err, dict):
                return str(err.get("message") or err.get("type") or err)
            if err:
                return str(err)
            if payload.get("detail"):
                return str(payload["detail"])
            if payload.get("message"):
                return str(payload["message"])
    except Exception:
        pass
    return (resp.text or f"HTTP {resp.status_code}")[:300]


def verify_sns_channel_api(platform: str) -> Dict[str, Any]:
    """플랫폼별 공식 API 읽기 전용 엔드포인트로 토큰/키 유효성을 검증합니다."""
    meta = _require_platform(platform)
    pid = meta["id"]
    with _SNS_LOCK:
        rec = _load_channel_record(pid)

    token = rec.get("access_token") or ""
    api_key = rec.get("api_key") or ""
    account_id = rec.get("account_id") or ""

    if not token and not (pid == "youtube" and api_key and account_id):
        raise ValueError(f"{meta['name']} 공식 API 검증을 위해 Access Token(또는 YouTube API Key + 채널 ID)을 먼저 입력·저장하세요.")

    verified_account: Optional[Dict[str, Any]] = None
    try:
        if pid == "instagram":
            node = account_id or "me"
            resp = requests.get(
                f"https://graph.facebook.com/v21.0/{node}",
                params={"fields": "id,username,name", "access_token": token},
                timeout=10,
            )
            if not resp.ok:
                raise RuntimeError(_extract_api_error(resp))
            data = resp.json()
            verified_account = {
                "id": data.get("id", ""),
                "name": data.get("username") or data.get("name") or "",
            }
        elif pid == "threads":
            node = account_id or "me"
            resp = requests.get(
                f"https://graph.threads.net/v1.0/{node}",
                params={"fields": "id,username,name", "access_token": token},
                timeout=10,
            )
            if not resp.ok:
                raise RuntimeError(_extract_api_error(resp))
            data = resp.json()
            verified_account = {
                "id": data.get("id", ""),
                "name": data.get("username") or data.get("name") or "",
            }
        elif pid == "x":
            resp = requests.get(
                "https://api.x.com/2/users/me",
                headers={"Authorization": f"Bearer {token}"},
                timeout=10,
            )
            if not resp.ok:
                raise RuntimeError(_extract_api_error(resp))
            data = resp.json().get("data") or {}
            verified_account = {
                "id": data.get("id", ""),
                "name": f"@{data['username']}" if data.get("username") else (data.get("name") or ""),
            }
        elif pid == "youtube":
            if token:
                resp = requests.get(
                    "https://www.googleapis.com/youtube/v3/channels",
                    params={"part": "snippet", "mine": "true"},
                    headers={"Authorization": f"Bearer {token}"},
                    timeout=10,
                )
            else:
                resp = requests.get(
                    "https://www.googleapis.com/youtube/v3/channels",
                    params={"part": "snippet", "id": account_id, "key": api_key},
                    timeout=10,
                )
            if not resp.ok:
                raise RuntimeError(_extract_api_error(resp))
            items = (resp.json() or {}).get("items") or []
            if not items:
                raise RuntimeError("조회된 YouTube 채널이 없습니다. 채널 ID 또는 OAuth 권한(youtube.readonly)을 확인하세요.")
            ch = items[0]
            verified_account = {
                "id": ch.get("id", ""),
                "name": ((ch.get("snippet") or {}).get("title") or ""),
            }
        elif pid == "facebook":
            node = account_id or "me"
            resp = requests.get(
                f"https://graph.facebook.com/v21.0/{node}",
                params={"fields": "id,name", "access_token": token},
                timeout=10,
            )
            if not resp.ok:
                raise RuntimeError(_extract_api_error(resp))
            data = resp.json()
            verified_account = {
                "id": data.get("id", ""),
                "name": data.get("name", ""),
            }
        elif pid == "linkedin":
            resp = requests.get(
                "https://api.linkedin.com/v2/userinfo",
                headers={"Authorization": f"Bearer {token}"},
                timeout=10,
            )
            if resp.status_code in (401, 403):
                resp2 = requests.get(
                    "https://api.linkedin.com/v2/me",
                    headers={"Authorization": f"Bearer {token}"},
                    timeout=10,
                )
                if not resp2.ok:
                    raise RuntimeError(_extract_api_error(resp2))
                data2 = resp2.json()
                full_name = f"{data2.get('localizedFirstName', '')} {data2.get('localizedLastName', '')}".strip()
                verified_account = {"id": data2.get("id", ""), "name": full_name}
            elif not resp.ok:
                raise RuntimeError(_extract_api_error(resp))
            else:
                data = resp.json()
                verified_account = {
                    "id": data.get("sub", ""),
                    "name": data.get("name") or data.get("email") or "",
                }
    except Exception as exc:
        with _SNS_LOCK:
            store = _read_raw_store()
            channels = store.get("channels") if isinstance(store.get("channels"), dict) else {}
            cur = _load_channel_record(pid)
            cur["api_connected"] = False
            cur["last_error"] = str(exc)
            cur["updated_at"] = _utc_now_iso()
            channels[pid] = cur
            store["channels"] = channels
            store["updated_at"] = cur["updated_at"]
            _write_raw_store(store)
        return {
            "ok": False,
            "platform": pid,
            "error": str(exc),
            "item": _sanitize_channel_status(meta, cur),
        }

    with _SNS_LOCK:
        store = _read_raw_store()
        channels = store.get("channels") if isinstance(store.get("channels"), dict) else {}
        cur = _load_channel_record(pid)
        cur["enabled"] = True
        cur["api_connected"] = True
        cur["verified_account"] = verified_account
        cur["last_verified_at"] = _utc_now_iso()
        cur["last_error"] = ""
        cur["updated_at"] = cur["last_verified_at"]
        if verified_account and verified_account.get("id") and not cur.get("account_id"):
            cur["account_id"] = str(verified_account["id"])
        if verified_account and verified_account.get("name") and not cur.get("account_handle"):
            cur["account_handle"] = str(verified_account["name"])
        channels[pid] = cur
        store["channels"] = channels
        store["updated_at"] = cur["updated_at"]
        _write_raw_store(store)
        return {
            "ok": True,
            "platform": pid,
            "verified_account": verified_account,
            "message": f"{meta['name']} 공식 API 연결 확인 완료 ({(verified_account or {}).get('name') or '인증됨'})",
            "item": _sanitize_channel_status(meta, cur),
        }


def launch_sns_browser(
    platform: str,
    browser_type: Optional[str] = None,
    open_login: bool = True,
    cdp_port: Optional[int] = None,
) -> Dict[str, Any]:
    """해당 SNS 플랫폼 전용 격리 브라우저(웨일 기본/Chrome/Edge)를 열어 수동 로그인할 수 있게 합니다."""
    ensure_config_directories()
    meta = _require_platform(platform)
    pid = meta["id"]
    with _SNS_LOCK:
        rec = _load_channel_record(pid)
        btype = _normalize_browser_type(browser_type or rec.get("browser_type"))
        port = int(cdp_port or rec.get("cdp_port") or meta["default_cdp_port"])
        profile_dir = (BOT_PROFILES_DIR / f"sns-{pid}-{btype}").resolve()

    desktop_warning = (
        "현재 server.py가 에이전트 격리 데스크톱에서 실행 중이라 새 브라우저 창이 사용자 모니터에 보이지 않을 수 있습니다. "
        "직접 창을 보려면 stop_server.bat 후 start_server.bat을 직접 실행해 서버를 기동한 뒤 다시 눌러주세요."
        if is_non_interactive_desktop()
        else ""
    )

    existing = probe_cdp_ready(port, timeout_sec=0.35)
    if existing:
        bring_cdp_page_to_front(port)
        out_reused: Dict[str, Any] = {
            "ok": True,
            "reused": True,
            "platform": pid,
            "browser_type": btype,
            "cdp_port": port,
            "browser": existing.get("Browser", ""),
            "profile_dir": str(profile_dir),
            "item": _sanitize_channel_status(meta, _load_channel_record(pid)),
        }
        if desktop_warning:
            out_reused["desktop_warning"] = desktop_warning
        return out_reused

    if is_non_interactive_desktop():
        return {
            "ok": False,
            "needs_interactive_desktop": True,
            "platform": pid,
            "browser_type": btype,
            "cdp_port": port,
            "error": (
                "현재 server.py가 에이전트 격리 데스크톱에서 실행 중이라 사용자 모니터에 브라우저 창을 직접 띄울 수 없습니다. "
                "stop_server.bat 후 start_server.bat을 직접 실행한 뒤 다시 눌러주세요."
            ),
            "item": _sanitize_channel_status(meta, _load_channel_record(pid)),
        }

    exe = find_local_browser_exe(preferred=btype)
    if not exe:
        raise RuntimeError(f"로컬 브라우저({btype}/Chrome/Edge)를 찾을 수 없습니다.")

    profile_dir.mkdir(parents=True, exist_ok=True)
    start_url = meta["login_url"] if open_login else meta["home_url"]
    args = [
        exe,
        f"--user-data-dir={profile_dir}",
        f"--remote-debugging-port={port}",
        "--remote-allow-origins=*",
        "--no-first-run",
        "--no-default-browser-check",
        "--window-size=1280,860",
        start_url,
    ]
    proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ver = _wait_cdp_ready(port, timeout_sec=12.0)
    if not ver:
        try:
            proc.terminate()
        except Exception:
            pass
        raise RuntimeError(f"{meta['name']} 전용 브라우저({btype}) CDP 기동 타임아웃 (port={port})")

    with _SNS_LOCK:
        _SNS_BROWSER_PROCS[pid] = {"proc": proc, "pid": proc.pid, "port": port, "browser_type": btype}
        save_sns_channel_config(pid, {"browser_type": btype, "cdp_port": port, "enabled": True})

    out_launched: Dict[str, Any] = {
        "ok": True,
        "reused": False,
        "platform": pid,
        "browser_type": btype,
        "browser_exe": exe,
        "cdp_port": port,
        "pid": proc.pid,
        "browser": ver.get("Browser", ""),
        "start_url": start_url,
        "profile_dir": str(profile_dir),
        "message": f"{meta['name']} 전용 {btype} 브라우저를 열었습니다. 창에서 직접 로그인을 완료하세요.",
        "item": _sanitize_channel_status(meta, _load_channel_record(pid)),
    }
    if desktop_warning:
        out_launched["desktop_warning"] = desktop_warning
    return out_launched


def stop_sns_browser(platform: str) -> Dict[str, Any]:
    meta = _require_platform(platform)
    pid = meta["id"]
    with _SNS_LOCK:
        rec = _load_channel_record(pid)
        proc_info = _SNS_BROWSER_PROCS.pop(pid, None) or {}
        port = int(proc_info.get("port") or rec.get("cdp_port") or meta["default_cdp_port"])
        proc = proc_info.get("proc")
        proc_pid = proc_info.get("pid")
        stopped = False
        if proc is not None:
            try:
                proc.terminate()
                proc.wait(timeout=3)
                stopped = True
            except Exception:
                try:
                    proc.kill()
                    stopped = True
                except Exception:
                    pass
        elif proc_pid and os.name == "nt":
            try:
                subprocess.run(["taskkill", "/PID", str(proc_pid), "/T", "/F"], capture_output=True, timeout=4)
                stopped = True
            except Exception:
                pass
        if not stopped:
            stopped = close_cdp_browser(port)
        return {
            "ok": True,
            "platform": pid,
            "stopped": stopped,
            "cdp_port": port,
            "item": _sanitize_channel_status(meta, _load_channel_record(pid)),
        }


def disconnect_sns_channel(platform: str, stop_browser: bool = False) -> Dict[str, Any]:
    meta = _require_platform(platform)
    pid = meta["id"]
    if stop_browser:
        stop_sns_browser(pid)
    with _SNS_LOCK:
        store = _read_raw_store()
        channels = store.get("channels") if isinstance(store.get("channels"), dict) else {}
        cur = _load_channel_record(pid)
        cur["access_token"] = ""
        cur["api_key"] = ""
        cur["client_secret"] = ""
        cur["api_connected"] = False
        cur["verified_account"] = None
        cur["last_verified_at"] = ""
        cur["last_error"] = ""
        cur["enabled"] = False
        cur["updated_at"] = _utc_now_iso()
        channels[pid] = cur
        store["channels"] = channels
        store["updated_at"] = cur["updated_at"]
        _write_raw_store(store)
        return {
            "ok": True,
            "platform": pid,
            "message": f"{meta['name']} 저장 토큰 및 연결 정보가 해제되었습니다.",
            "item": _sanitize_channel_status(meta, cur),
        }
