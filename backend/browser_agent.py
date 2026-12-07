"""
격리 Chrome / Chromium CDP 브라우저 제어 에이전트 (`websockets` 기반)
- 로컬 PC(Docker 미사용/폴백): chrome.exe / msedge.exe 를 봇별 격리 --user-data-dir 로 기동해 CDP 제어
- Docker 가상 워크스테이션: 컨테이너 내부 Chromium CDP 포트(19222+)에 그대로 접속해 동일 API로 제어
- 로그인 / 2FA / CAPTCHA 감지 시 우회하지 않고 즉시 needs_human=True 를 반환해 사람 승인 게이트로 인계
"""
from __future__ import annotations

import asyncio
import json
import os
import shutil
import socket
import subprocess
import threading
import time
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.request import ProxyHandler, Request, build_opener

import websockets

from backend.config_paths import BOT_PROFILES_DIR, ensure_config_directories

_SESSION_LOCK = threading.RLock()
_BOT_BROWSER_SESSIONS: Dict[str, Dict[str, Any]] = {}


def detect_installed_browsers() -> Dict[str, Optional[str]]:
    """로컬 환경에서 사용 가능한 웨일(Whale), Chrome, Edge 실행 파일 경로를 각각 탐지합니다."""
    if os.name == "nt":
        mapping = {
            "whale": [
                r"C:\Program Files\Naver\Naver Whale\Application\whale.exe",
                r"C:\Program Files (x86)\Naver\Naver Whale\Application\whale.exe",
                os.path.expandvars(r"%LOCALAPPDATA%\Naver\Naver Whale\Application\whale.exe"),
            ],
            "chrome": [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
            ],
            "edge": [
                r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            ],
        }
        found: Dict[str, Optional[str]] = {"whale": None, "chrome": None, "edge": None}
        for btype, paths in mapping.items():
            for p in paths:
                if p and os.path.exists(p):
                    found[btype] = p
                    break
        if not found["whale"]:
            found["whale"] = shutil.which("whale") or shutil.which("naver-whale")
        if not found["chrome"]:
            found["chrome"] = shutil.which("chrome") or shutil.which("google-chrome")
        if not found["edge"]:
            found["edge"] = shutil.which("msedge")
        return found
    return {
        "whale": shutil.which("naver-whale") or shutil.which("whale"),
        "chrome": shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser") or shutil.which("chrome"),
        "edge": shutil.which("microsoft-edge") or shutil.which("msedge"),
    }


def find_local_browser_exe(
    preferred: Optional[str] = None,
    custom_path: Optional[str] = None,
) -> Optional[str]:
    """로컬 환경에서 지정 또는 기본 브라우저(Whale/Chrome/Edge) 실행 파일 경로를 탐지합니다."""
    if custom_path and str(custom_path).strip() and os.path.exists(str(custom_path).strip()):
        return str(custom_path).strip()

    installed = detect_installed_browsers()
    pref = str(preferred or "").strip().lower()
    if pref == "whale":
        order = ("whale", "chrome", "edge")
    elif pref == "edge":
        order = ("edge", "chrome", "whale")
    elif pref == "chrome":
        order = ("chrome", "edge", "whale")
    else:
        order = ("chrome", "edge", "whale")

    for key in order:
        exe = installed.get(key)
        if exe:
            return exe
    return None


def _is_port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.3)
        return s.connect_ex(("127.0.0.1", port)) != 0


def find_free_cdp_port(start: int = 19240, end: int = 19320) -> int:
    with _SESSION_LOCK:
        used = {int(v.get("cdp_port") or 0) for v in _BOT_BROWSER_SESSIONS.values()}
    for p in range(start, end):
        if p not in used and _is_port_free(p):
            return p
    raise RuntimeError("사용 가능한 CDP 포트를 확보하지 못했습니다.")


_DIRECT_OPENER = build_opener(ProxyHandler({}))


def _http_get_json(url: str, timeout: float = 2.0) -> Any:
    req = Request(url, headers={"Accept": "application/json"})
    with _DIRECT_OPENER.open(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def _wait_cdp_ready(port: int, timeout_sec: float = 10.0) -> Optional[Dict[str, Any]]:
    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        try:
            ver = _http_get_json(f"http://127.0.0.1:{port}/json/version", timeout=1.5)
            if isinstance(ver, dict) and ver.get("webSocketDebuggerUrl"):
                return ver
        except Exception:
            pass
        time.sleep(0.25)
    return None


def probe_cdp_ready(port: int, timeout_sec: float = 0.25) -> Optional[Dict[str, Any]]:
    """포트 오픈 여부를 빠르게 확인한 뒤 열려 있을 때만 CDP /json/version을 조회합니다."""
    if _is_port_free(int(port)):
        return None
    return _wait_cdp_ready(int(port), timeout_sec=timeout_sec)


def is_non_interactive_desktop() -> bool:
    """Windows에서 현재 프로세스가 사용자 가시 데스크톱(Default)이 아닌 격리 데스크톱에서 실행 중인지 확인합니다."""
    if os.name != "nt":
        return False
    try:
        import ctypes
        import ctypes.wintypes as wt

        u32 = ctypes.windll.user32
        k32 = ctypes.windll.kernel32
        hdesk = u32.GetThreadDesktop(k32.GetCurrentThreadId())
        if not hdesk:
            return False
        buf = ctypes.create_unicode_buffer(256)
        need = wt.DWORD()
        if not u32.GetUserObjectInformationW(hdesk, 2, buf, 512, ctypes.byref(need)):
            return False
        name = str(buf.value or "").strip()
        return bool(name and name.lower() != "default")
    except Exception:
        return False


def bring_cdp_page_to_front(port: int, navigate_url: Optional[str] = None) -> bool:
    """이미 실행 중인 CDP 브라우저의 활성 페이지 탭을 전면으로 가져오고 필요 시 URL을 엽니다."""
    target = get_active_page_target(int(port))
    ws_url = (target or {}).get("webSocketDebuggerUrl")
    if not ws_url:
        return False

    async def _front() -> bool:
        async with websockets.connect(ws_url, open_timeout=3.0, close_timeout=2.0, proxy=None) as ws:
            msg_id = 1
            await ws.send(json.dumps({"id": msg_id, "method": "Page.enable"}))
            try:
                await asyncio.wait_for(ws.recv(), timeout=1.5)
            except Exception:
                pass
            if navigate_url:
                msg_id += 1
                await ws.send(json.dumps({"id": msg_id, "method": "Page.navigate", "params": {"url": navigate_url}}))
                try:
                    await asyncio.wait_for(ws.recv(), timeout=2.0)
                except Exception:
                    pass
            msg_id += 1
            await ws.send(json.dumps({"id": msg_id, "method": "Page.bringToFront"}))
            try:
                await asyncio.wait_for(ws.recv(), timeout=1.5)
            except Exception:
                pass
        return True

    try:
        return asyncio.run(_front())
    except Exception:
        return False


def close_cdp_browser(port: int) -> bool:
    """CDP Browser.close 명령을 전송해 열린 브라우저 프로세스를 종료합니다."""
    ver = probe_cdp_ready(int(port), timeout_sec=0.5)
    ws_url = (ver or {}).get("webSocketDebuggerUrl")
    if not ws_url:
        return False

    async def _send_close() -> bool:
        async with websockets.connect(ws_url, open_timeout=2.5, close_timeout=2.0, proxy=None) as ws:
            await ws.send(json.dumps({"id": 1, "method": "Browser.close"}))
            try:
                await asyncio.wait_for(ws.recv(), timeout=1.5)
            except Exception:
                pass
        return True

    try:
        return asyncio.run(_send_close())
    except Exception:
        return False


def get_active_page_target(cdp_port: int) -> Optional[Dict[str, Any]]:
    """현재 CDP 포트의 활성 페이지 탭 정보를 조회하거나, 없으면 새 탭을 엽니다."""
    try:
        items = _http_get_json(f"http://127.0.0.1:{cdp_port}/json/list", timeout=2.5)
    except Exception:
        return None
    if isinstance(items, list):
        for it in items:
            if (
                isinstance(it, dict)
                and it.get("type") == "page"
                and it.get("webSocketDebuggerUrl")
                and not str(it.get("url") or "").startswith(("devtools://", "chrome-extension://"))
            ):
                return it
    try:
        req = Request(f"http://127.0.0.1:{cdp_port}/json/new?about:blank", method="PUT")
        with _DIRECT_OPENER.open(req, timeout=3.0) as resp:
            created = json.loads(resp.read().decode("utf-8", errors="replace"))
            if isinstance(created, dict) and created.get("webSocketDebuggerUrl"):
                return created
    except Exception:
        pass
    return None


def open_fresh_page_target(cdp_port: int, url: str = "about:blank") -> Optional[Dict[str, Any]]:
    """이전 탭의 막힌 알림창/상태와 분리된 새 페이지 탭을 생성해 반환합니다(실패 시 기존 활성 탭 폴백)."""
    from urllib.parse import quote as _url_quote

    safe_url = _url_quote(str(url or "about:blank"), safe=":/?=&")
    try:
        req = Request(f"http://127.0.0.1:{cdp_port}/json/new?{safe_url}", method="PUT")
        with _DIRECT_OPENER.open(req, timeout=3.5) as resp:
            created = json.loads(resp.read().decode("utf-8", errors="replace"))
            if isinstance(created, dict) and created.get("webSocketDebuggerUrl"):
                return created
    except Exception:
        pass
    return get_active_page_target(cdp_port)


def start_local_chrome_session(
    bot_id: str,
    start_url: str = "http://127.0.0.1:8080/design-catalog.html",
    headless: bool = False,
) -> Dict[str, Any]:
    """호스트 PC에서 봇별 격리 프로필로 Chrome/Edge를 기동합니다."""
    ensure_config_directories()
    with _SESSION_LOCK:
        cur = _BOT_BROWSER_SESSIONS.get(bot_id)
        if cur and cur.get("cdp_port") and _wait_cdp_ready(int(cur["cdp_port"]), timeout_sec=0.8):
            return {k: v for k, v in cur.items() if k != "proc"}

        exe = find_local_browser_exe()
        if not exe:
            raise RuntimeError("로컬 Chrome 또는 Edge 브라우저를 찾을 수 없습니다.")

        cdp_port = find_free_cdp_port()
        profile_dir = (BOT_PROFILES_DIR / bot_id).resolve()
        profile_dir.mkdir(parents=True, exist_ok=True)
        args = [
            exe,
            f"--user-data-dir={profile_dir}",
            f"--remote-debugging-port={cdp_port}",
            "--remote-allow-origins=*",
            "--no-first-run",
            "--no-default-browser-check",
            "--window-size=1280,820",
        ]
        if headless:
            args.append("--headless=new")
        if start_url:
            args.append(start_url)

        creationflags = 0
        if os.name == "nt" and headless:
            creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)

        proc = subprocess.Popen(
            args,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creationflags,
        )
        ver = _wait_cdp_ready(cdp_port, timeout_sec=10.0)
        if not ver:
            try:
                proc.terminate()
            except Exception:
                pass
            raise RuntimeError(f"로컬 브라우저 CDP 기동 타임아웃 (port={cdp_port})")

        sess = {
            "bot_id": bot_id,
            "mode": "local_chrome_cdp",
            "headless": bool(headless),
            "cdp_port": cdp_port,
            "pid": proc.pid,
            "proc": proc,
            "profile_dir": str(profile_dir),
            "browser": ver.get("Browser", ""),
            "started_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        _BOT_BROWSER_SESSIONS[bot_id] = sess
        return {k: v for k, v in sess.items() if k != "proc"}


def register_external_cdp_session(bot_id: str, cdp_port: int, mode: str = "docker_novnc", extra: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    with _SESSION_LOCK:
        sess: Dict[str, Any] = {
            "bot_id": bot_id,
            "mode": mode,
            "cdp_port": int(cdp_port),
            "started_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        if extra:
            sess.update(extra)
        _BOT_BROWSER_SESSIONS[bot_id] = sess
        return dict(sess)


def get_bot_cdp_session(bot_id: str) -> Optional[Dict[str, Any]]:
    with _SESSION_LOCK:
        s = _BOT_BROWSER_SESSIONS.get(bot_id)
        if not s:
            return None
        return {k: v for k, v in s.items() if k != "proc"}


def stop_local_chrome_session(bot_id: str) -> bool:
    with _SESSION_LOCK:
        sess = _BOT_BROWSER_SESSIONS.pop(bot_id, None)
        if not sess:
            return False
        proc = sess.get("proc")
        pid = sess.get("pid")
        if proc is not None:
            try:
                proc.terminate()
                proc.wait(timeout=3)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass
        elif pid and os.name == "nt":
            try:
                subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True, timeout=4)
            except Exception:
                pass
        return True


async def _cdp_exec_async(ws_url: str, calls: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    results: List[Dict[str, Any]] = []
    async with websockets.connect(ws_url, max_size=30 * 1024 * 1024, open_timeout=8) as ws:
        msg_id = 1
        for call in calls:
            method = call["method"]
            params = call.get("params") or {}
            wait_after = float(call.get("wait_after") or 0.0)
            req_id = msg_id
            msg_id += 1
            await ws.send(json.dumps({"id": req_id, "method": method, "params": params}))
            while True:
                raw = await asyncio.wait_for(ws.recv(), timeout=15.0)
                data = json.loads(raw)
                if data.get("id") == req_id:
                    results.append(data)
                    break
            if wait_after > 0:
                await asyncio.sleep(wait_after)
    return results


def cdp_eval(cdp_port: int, expression: str, await_promise: bool = False) -> Any:
    target = get_active_page_target(cdp_port)
    if not target:
        raise RuntimeError(f"활성 CDP 페이지가 없습니다 (port={cdp_port}).")
    ws_url = str(target["webSocketDebuggerUrl"])
    res = asyncio.run(
        _cdp_exec_async(
            ws_url,
            [
                {
                    "method": "Runtime.evaluate",
                    "params": {
                        "expression": expression,
                        "returnByValue": True,
                        "awaitPromise": bool(await_promise),
                    },
                }
            ],
        )
    )
    top = res[0] if res else {}
    if "error" in top:
        raise RuntimeError(str(top["error"]))
    r_obj = (top.get("result") or {}).get("result") or {}
    if top.get("result", {}).get("exceptionDetails"):
        desc = (r_obj.get("description") or top["result"]["exceptionDetails"].get("text") or "JS evaluation error")
        raise RuntimeError(str(desc))
    return r_obj.get("value")


def cdp_call(cdp_port: int, method: str, params: Optional[Dict[str, Any]] = None, wait_after: float = 0.0) -> Dict[str, Any]:
    target = get_active_page_target(cdp_port)
    if not target:
        raise RuntimeError(f"활성 CDP 페이지가 없습니다 (port={cdp_port}).")
    res = asyncio.run(
        _cdp_exec_async(
            str(target["webSocketDebuggerUrl"]),
            [{"method": method, "params": params or {}, "wait_after": wait_after}],
        )
    )
    return res[0] if res else {}


def navigate(cdp_port: int, url: str, wait_sec: float = 1.8) -> Dict[str, Any]:
    target = get_active_page_target(cdp_port)
    if not target:
        raise RuntimeError(f"활성 CDP 페이지가 없습니다 (port={cdp_port}).")
    asyncio.run(
        _cdp_exec_async(
            str(target["webSocketDebuggerUrl"]),
            [
                {"method": "Page.enable"},
                {"method": "Page.navigate", "params": {"url": str(url)}, "wait_after": wait_sec},
            ],
        )
    )
    return get_page_info(cdp_port)


def get_page_info(cdp_port: int) -> Dict[str, Any]:
    val = cdp_eval(
        cdp_port,
        "(() => ({url: location.href, title: document.title || '', readyState: document.readyState}))()",
    )
    return val if isinstance(val, dict) else {"url": "", "title": "", "readyState": "unknown"}


def capture_screenshot_b64(cdp_port: int, fmt: str = "jpeg", quality: int = 75) -> str:
    params: Dict[str, Any] = {"format": fmt}
    if fmt == "jpeg":
        params["quality"] = max(20, min(100, int(quality)))
    res = cdp_call(cdp_port, "Page.captureScreenshot", params=params)
    return str(((res.get("result") or {}).get("data")) or "")


def extract_text(cdp_port: int, max_chars: int = 4000) -> Dict[str, Any]:
    val = cdp_eval(
        cdp_port,
        f"""(() => {{
            const txt = (document.body ? document.body.innerText : '') || '';
            return {{
                url: location.href,
                title: document.title || '',
                text: txt.slice(0, {int(max_chars)})
            }};
        }})()""",
    )
    return val if isinstance(val, dict) else {"url": "", "title": "", "text": ""}


def snapshot_interactive(cdp_port: int, limit: int = 80) -> List[Dict[str, Any]]:
    js = f"""(() => {{
        const els = Array.from(document.querySelectorAll(
            'a, button, input, textarea, select, [role="button"], [role="link"]'
        ));
        const out = [];
        let refNo = 1;
        for (const el of els) {{
            if (out.length >= {int(limit)}) break;
            const rect = el.getBoundingClientRect();
            const st = getComputedStyle(el);
            if (rect.width <= 1 || rect.height <= 1 || st.visibility === 'hidden' || st.display === 'none') continue;
            el.setAttribute('data-vinco-ref', String(refNo));
            let selector = '';
            if (el.id) selector = '#' + CSS.escape(el.id);
            else if (el.getAttribute('name')) selector = el.tagName.toLowerCase() + '[name="' + el.getAttribute('name').replace(/"/g, '\\\\"') + '"]';
            else selector = '[data-vinco-ref="' + refNo + '"]';
            out.push({{
                ref: refNo,
                tag: el.tagName.toLowerCase(),
                type: (el.getAttribute('type') || '').toLowerCase(),
                id: el.id || '',
                name: el.getAttribute('name') || '',
                placeholder: el.getAttribute('placeholder') || '',
                text: (el.innerText || el.value || el.getAttribute('aria-label') || '').trim().slice(0, 80),
                selector
            }});
            refNo++;
        }}
        return out;
    }})()"""
    val = cdp_eval(cdp_port, js)
    return val if isinstance(val, list) else []


def detect_human_gate(cdp_port: int) -> Dict[str, Any]:
    """로그인/2FA/CAPTCHA 등 사람 직접 개입 필요 여부를 탐지합니다 (절대 자동 우회하지 않음)."""
    js = r"""(() => {
        const href = (location.href || '').toLowerCase();
        const title = (document.title || '').toLowerCase();
        const bodyTxt = ((document.body && document.body.innerText) || '').slice(0, 5000).toLowerCase();

        const hasCaptchaFrame = !!document.querySelector(
            'iframe[src*="recaptcha"], iframe[src*="hcaptcha"], iframe[src*="turnstile"], .g-recaptcha, .h-captcha, .cf-turnstile, [data-sitekey]'
        );
        const captchaWords = ['보안문자', '자동입력 방지', '로봇이 아닙니다', 'verify you are human', 'complete the captcha', 'i am human'];
        const hasCaptchaWord = captchaWords.some(w => bodyTxt.includes(w) || title.includes(w));
        if (hasCaptchaFrame || hasCaptchaWord) {
            return { needs_human: true, gate_type: 'captcha', url: location.href, reason: 'CAPTCHA / 사람 인증 화면이 감지되어 직접 조작이 필요합니다.' };
        }

        const hasTwoFaInput = !!document.querySelector('input[autocomplete="one-time-code"], input[name*="otp" i], input[name*="2fa" i], input[id*="otp" i]');
        const twoFaWords = ['2단계 인증', '인증번호 입력', 'otp', 'two-factor', '2fa', 'authenticator code'];
        if (hasTwoFaInput || twoFaWords.some(w => bodyTxt.includes(w) && (bodyTxt.includes('인증') || bodyTxt.includes('code')))) {
            return { needs_human: true, gate_type: '2fa', url: location.href, reason: '2단계 인증(OTP/2FA) 입력 단계가 감지되어 사람 승인이 필요합니다.' };
        }

        const pwdEl = document.querySelector('input[type="password"]');
        const pwdVisible = pwdEl && (() => {
            const r = pwdEl.getBoundingClientRect();
            const s = getComputedStyle(pwdEl);
            return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden';
        })();
        const loginUrl = ['/login', '/signin', '/accounts/login', 'nid.naver.com', 'accounts.google.com', '/oauth'].some(p => href.includes(p));
        if (pwdVisible || loginUrl) {
            return { needs_human: true, gate_type: 'login', url: location.href, reason: '로그인 화면이 감지되어 계정 인증을 사람에게 인계합니다.' };
        }
        return { needs_human: false, gate_type: '', url: location.href, reason: '' };
    })()"""
    val = cdp_eval(cdp_port, js)
    return val if isinstance(val, dict) else {"needs_human": False, "gate_type": "", "url": "", "reason": ""}


def perform_action(
    cdp_port: int,
    action: str,
    selector: str = "",
    value: str = "",
    ref: Optional[int] = None,
    url: str = "",
    secrets_map: Optional[Dict[str, str]] = None,
) -> Dict[str, Any]:
    act = str(action or "").strip().lower()
    if act in ("goto", "navigate", "open"):
        target_url = str(url or value or "").strip()
        info = navigate(cdp_port, target_url, wait_sec=1.5)
        return {"ok": True, "action": "navigate", "info": info}

    if act == "wait":
        ms = max(50, min(15000, int(float(value or 600))))
        time.sleep(ms / 1000.0)
        return {"ok": True, "action": "wait", "ms": ms}

    if act == "scroll":
        dy = int(float(value or 480))
        cdp_eval(cdp_port, f"window.scrollBy(0, {dy}); true;")
        return {"ok": True, "action": "scroll", "dy": dy}

    resolved_val = str(value or "")
    if resolved_val.startswith("{{SECRET:") and resolved_val.endswith("}}"):
        s_key = resolved_val[len("{{SECRET:"):-2].strip()
        if secrets_map and s_key in secrets_map and secrets_map[s_key]:
            resolved_val = str(secrets_map[s_key])
        else:
            return {
                "ok": False,
                "needs_human": True,
                "gate_type": "secret_required",
                "secret_key": s_key,
                "reason": f"비밀 입력 변수 '{s_key}' 값이 필요해 사람 입력/승인이 필요합니다.",
            }

    sel_target = str(selector or "").strip()
    if not sel_target and ref is not None:
        sel_target = f'[data-vinco-ref="{int(ref)}"]'

    if act == "click":
        sel_js = json.dumps(sel_target)
        res = cdp_eval(
            cdp_port,
            f"""(() => {{
                const el = document.querySelector({sel_js});
                if (!el) return {{ok: false, error: '요소를 찾을 수 없습니다: ' + {sel_js}}};
                el.scrollIntoView({{block: 'center', inline: 'center'}});
                el.click();
                return {{ok: true, tag: el.tagName.toLowerCase(), text: (el.innerText || el.value || '').slice(0, 80)}};
            }})()""",
        )
        time.sleep(0.45)
        return res if isinstance(res, dict) else {"ok": False, "error": "click failed"}

    if act in ("type", "input", "fill", "change"):
        sel_js = json.dumps(sel_target)
        val_js = json.dumps(resolved_val)
        res = cdp_eval(
            cdp_port,
            f"""(() => {{
                const el = document.querySelector({sel_js});
                if (!el) return {{ok: false, error: '입력 요소를 찾을 수 없습니다: ' + {sel_js}}};
                el.scrollIntoView({{block: 'center', inline: 'center'}});
                el.focus();
                if (el.tagName === 'SELECT') {{
                    el.value = {val_js};
                    el.dispatchEvent(new Event('change', {{bubbles: true}}));
                    return {{ok: true, action: 'select'}};
                }}
                const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
                const desc = Object.getOwnPropertyDescriptor(proto, 'value');
                if (desc && desc.set) desc.set.call(el, {val_js});
                else el.value = {val_js};
                el.dispatchEvent(new Event('input', {{bubbles: true}}));
                el.dispatchEvent(new Event('change', {{bubbles: true}}));
                return {{ok: true, tag: el.tagName.toLowerCase()}};
            }})()""",
        )
        time.sleep(0.2)
        return res if isinstance(res, dict) else {"ok": False, "error": "type failed"}

    if act in ("press", "keydown"):
        key_name = resolved_val or "Enter"
        cdp_call(cdp_port, "Input.dispatchKeyEvent", {"type": "keyDown", "key": key_name, "text": "\r" if key_name == "Enter" else ""})
        cdp_call(cdp_port, "Input.dispatchKeyEvent", {"type": "keyUp", "key": key_name})
        time.sleep(0.4)
        return {"ok": True, "action": "press", "key": key_name}

    return {"ok": False, "error": f"지원하지 않는 브라우저 액션입니다: {action}"}
