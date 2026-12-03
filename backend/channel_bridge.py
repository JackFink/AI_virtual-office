"""
외부 메신저 채널 브리지 (Telegram Long-Polling · Discord Gateway WebSocket/Bot API · Slack Webhook/Bot API)
- 별도 공인 IP나 인바운드 터널 없이 로컬 PC에서 Telegram getUpdates Long-Polling 및 Discord Gateway WebSocket(wss://gateway.discord.gg)으로 양방향 명령 수신 가능.
- 비밀 토큰은 config/cli/bot_channels.json (.gitignore 등록)에 격리 저장하고 UI 반환 시 마스킹 처리.
"""
from __future__ import annotations

import asyncio
import json
import os
import random
import re
import threading
import time
from datetime import datetime
from typing import Any, Callable, Dict, List, Optional
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import websockets

from backend.config_paths import BOT_CHANNELS_FILE, ensure_config_directories

DISCORD_API_BASE = "https://discord.com/api/v10"
DISCORD_USER_AGENT = "DiscordBot (https://github.com/vinco-office, 1.0)"
DISCORD_INTENTS_FULL = 1 | 512 | 4096 | 32768  # GUILDS | GUILD_MESSAGES | DIRECT_MESSAGES | MESSAGE_CONTENT
DISCORD_INTENTS_MINIMAL = 1 | 512 | 4096       # Non-privileged fallback (DM, @mention, Interactions)

_CHAN_LOCK = threading.RLock()


def _now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def _mask_secret(val: str) -> str:
    s = str(val or "").strip()
    if not s:
        return ""
    if len(s) <= 10:
        return s[:2] + "***" + s[-2:]
    return s[:6] + "****" + s[-4:]


def _default_channel_config() -> Dict[str, Any]:
    return {
        "schema_version": 1,
        "telegram": {
            "enabled": False,
            "bot_token": "",
            "default_chat_id": "",
            "allowed_chat_ids": [],
            "poll_updates": True,
            "last_update_id": 0,
            "bot_username": "",
        },
        "slack": {
            "enabled": False,
            "webhook_url": "",
            "bot_token": "",
            "default_channel": "",
        },
        "discord": {
            "enabled": False,
            "bot_token": "",
            "webhook_url": "",
            "default_channel_id": "",
            "allowed_channel_ids": [],
            "listen_gateway": True,
            "message_content_intent": True,
            "bot_user_id": "",
            "bot_username": "",
            "gateway_url": "",
        },
        "notify_on_mission_done": True,
        "notify_on_approval_gate": True,
        "notify_on_bot_run": True,
        "updated_at": _now_iso(),
    }


def load_channel_config() -> Dict[str, Any]:
    ensure_config_directories()
    with _CHAN_LOCK:
        if not BOT_CHANNELS_FILE.exists():
            return _default_channel_config()
        try:
            raw = json.loads(BOT_CHANNELS_FILE.read_text(encoding="utf-8"))
        except Exception:
            return _default_channel_config()
        base = _default_channel_config()
        if isinstance(raw, dict):
            if isinstance(raw.get("telegram"), dict):
                base["telegram"].update(raw["telegram"])
            if isinstance(raw.get("slack"), dict):
                base["slack"].update(raw["slack"])
            if isinstance(raw.get("discord"), dict):
                base["discord"].update(raw["discord"])
            for k in ("notify_on_mission_done", "notify_on_approval_gate", "notify_on_bot_run", "updated_at"):
                if k in raw:
                    base[k] = raw[k]
        return base


def sanitize_channel_config(cfg: Dict[str, Any]) -> Dict[str, Any]:
    tg = dict(cfg.get("telegram") or {})
    sl = dict(cfg.get("slack") or {})
    dc = dict(cfg.get("discord") or {})
    tg_tok = str(tg.get("bot_token") or "")
    sl_hook = str(sl.get("webhook_url") or "")
    sl_tok = str(sl.get("bot_token") or "")
    dc_tok = str(dc.get("bot_token") or "")
    dc_hook = str(dc.get("webhook_url") or "")
    return {
        "telegram": {
            "enabled": bool(tg.get("enabled")),
            "has_token": bool(tg_tok),
            "bot_token_masked": _mask_secret(tg_tok),
            "default_chat_id": str(tg.get("default_chat_id") or ""),
            "allowed_chat_ids": list(tg.get("allowed_chat_ids") or []),
            "poll_updates": bool(tg.get("poll_updates", True)),
            "bot_username": str(tg.get("bot_username") or ""),
        },
        "slack": {
            "enabled": bool(sl.get("enabled")),
            "has_webhook_url": bool(sl_hook),
            "webhook_url_masked": _mask_secret(sl_hook),
            "has_bot_token": bool(sl_tok),
            "bot_token_masked": _mask_secret(sl_tok),
            "default_channel": str(sl.get("default_channel") or ""),
        },
        "discord": {
            "enabled": bool(dc.get("enabled")),
            "has_token": bool(dc_tok),
            "bot_token_masked": _mask_secret(dc_tok),
            "has_webhook_url": bool(dc_hook),
            "webhook_url_masked": _mask_secret(dc_hook),
            "default_channel_id": str(dc.get("default_channel_id") or ""),
            "allowed_channel_ids": list(dc.get("allowed_channel_ids") or []),
            "listen_gateway": bool(dc.get("listen_gateway", True)),
            "message_content_intent": bool(dc.get("message_content_intent", True)),
            "bot_user_id": str(dc.get("bot_user_id") or ""),
            "bot_username": str(dc.get("bot_username") or ""),
        },
        "notify_on_mission_done": bool(cfg.get("notify_on_mission_done", True)),
        "notify_on_approval_gate": bool(cfg.get("notify_on_approval_gate", True)),
        "notify_on_bot_run": bool(cfg.get("notify_on_bot_run", True)),
        "updated_at": str(cfg.get("updated_at") or ""),
    }


def save_channel_config(payload: Dict[str, Any]) -> Dict[str, Any]:
    with _CHAN_LOCK:
        cur = load_channel_config()
        tg_in = payload.get("telegram") if isinstance(payload.get("telegram"), dict) else {}
        sl_in = payload.get("slack") if isinstance(payload.get("slack"), dict) else {}
        dc_in = payload.get("discord") if isinstance(payload.get("discord"), dict) else {}

        if "enabled" in tg_in:
            cur["telegram"]["enabled"] = bool(tg_in["enabled"])
        if tg_in.get("clear_token"):
            cur["telegram"]["bot_token"] = ""
            cur["telegram"]["bot_username"] = ""
        elif str(tg_in.get("bot_token") or "").strip():
            tok = str(tg_in["bot_token"]).strip()
            if "****" not in tok:
                cur["telegram"]["bot_token"] = tok
        if "default_chat_id" in tg_in:
            cur["telegram"]["default_chat_id"] = str(tg_in.get("default_chat_id") or "").strip()
        if "allowed_chat_ids" in tg_in:
            raw_ids = tg_in["allowed_chat_ids"]
            if isinstance(raw_ids, str):
                cur["telegram"]["allowed_chat_ids"] = [x.strip() for x in raw_ids.split(",") if x.strip()]
            elif isinstance(raw_ids, list):
                cur["telegram"]["allowed_chat_ids"] = [str(x).strip() for x in raw_ids if str(x).strip()]
        if "poll_updates" in tg_in:
            cur["telegram"]["poll_updates"] = bool(tg_in["poll_updates"])
        if "bot_username" in tg_in:
            cur["telegram"]["bot_username"] = str(tg_in.get("bot_username") or "").strip()
        if "last_update_id" in tg_in:
            cur["telegram"]["last_update_id"] = int(tg_in.get("last_update_id") or 0)

        if "enabled" in sl_in:
            cur["slack"]["enabled"] = bool(sl_in["enabled"])
        if sl_in.get("clear_webhook_url"):
            cur["slack"]["webhook_url"] = ""
        elif str(sl_in.get("webhook_url") or "").strip():
            hook = str(sl_in["webhook_url"]).strip()
            if "****" not in hook:
                cur["slack"]["webhook_url"] = hook
        if sl_in.get("clear_bot_token"):
            cur["slack"]["bot_token"] = ""
        elif str(sl_in.get("bot_token") or "").strip():
            stok = str(sl_in["bot_token"]).strip()
            if "****" not in stok:
                cur["slack"]["bot_token"] = stok
        if "default_channel" in sl_in:
            cur["slack"]["default_channel"] = str(sl_in.get("default_channel") or "").strip()

        if "enabled" in dc_in:
            cur["discord"]["enabled"] = bool(dc_in["enabled"])
        if dc_in.get("clear_token"):
            cur["discord"]["bot_token"] = ""
            cur["discord"]["bot_username"] = ""
            cur["discord"]["bot_user_id"] = ""
        elif str(dc_in.get("bot_token") or "").strip():
            dtok = str(dc_in["bot_token"]).strip()
            if dtok.lower().startswith("bot "):
                dtok = dtok[4:].strip()
            if "****" not in dtok:
                cur["discord"]["bot_token"] = dtok
        if dc_in.get("clear_webhook_url"):
            cur["discord"]["webhook_url"] = ""
        elif str(dc_in.get("webhook_url") or "").strip():
            dhook = str(dc_in["webhook_url"]).strip()
            if "****" not in dhook:
                cur["discord"]["webhook_url"] = dhook
        if "default_channel_id" in dc_in:
            cur["discord"]["default_channel_id"] = str(dc_in.get("default_channel_id") or "").strip()
        if "allowed_channel_ids" in dc_in:
            raw_dids = dc_in["allowed_channel_ids"]
            if isinstance(raw_dids, str):
                cur["discord"]["allowed_channel_ids"] = [x.strip() for x in raw_dids.split(",") if x.strip()]
            elif isinstance(raw_dids, list):
                cur["discord"]["allowed_channel_ids"] = [str(x).strip() for x in raw_dids if str(x).strip()]
        if "listen_gateway" in dc_in:
            cur["discord"]["listen_gateway"] = bool(dc_in["listen_gateway"])
        if "message_content_intent" in dc_in:
            cur["discord"]["message_content_intent"] = bool(dc_in["message_content_intent"])
        if "bot_username" in dc_in:
            cur["discord"]["bot_username"] = str(dc_in.get("bot_username") or "").strip()
        if "bot_user_id" in dc_in:
            cur["discord"]["bot_user_id"] = str(dc_in.get("bot_user_id") or "").strip()
        if "gateway_url" in dc_in:
            cur["discord"]["gateway_url"] = str(dc_in.get("gateway_url") or "").strip()

        for k in ("notify_on_mission_done", "notify_on_approval_gate", "notify_on_bot_run"):
            if k in payload:
                cur[k] = bool(payload[k])
        cur["updated_at"] = _now_iso()

        BOT_CHANNELS_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = BOT_CHANNELS_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(cur, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, BOT_CHANNELS_FILE)
        return sanitize_channel_config(cur)


def _http_json(
    url: str,
    body: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, str]] = None,
    timeout: float = 10.0,
    method: Optional[str] = None,
) -> Dict[str, Any]:
    hdrs = {"Accept": "application/json"}
    data_bytes = None
    if body is not None:
        hdrs["Content-Type"] = "application/json; charset=utf-8"
        data_bytes = json.dumps(body, ensure_ascii=False).encode("utf-8")
    if headers:
        hdrs.update(headers)
    req_method = method or ("POST" if data_bytes is not None else "GET")
    req = Request(url, data=data_bytes, headers=hdrs, method=req_method)
    try:
        with urlopen(req, timeout=timeout) as resp:
            txt = resp.read().decode("utf-8", errors="replace")
            try:
                return json.loads(txt) if txt.strip() else {"ok": True}
            except Exception:
                return {"ok": resp.status in (200, 201, 202), "raw": txt}
    except HTTPError as exc:
        err_txt = exc.read().decode("utf-8", errors="replace") if exc.fp else str(exc)
        return {"ok": False, "status": exc.code, "error": err_txt}
    except URLError as exc:
        return {"ok": False, "error": str(exc.reason)}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


def send_telegram_message(
    text: str,
    chat_id: Optional[str] = None,
    inline_buttons: Optional[List[List[Dict[str, str]]]] = None,
) -> Dict[str, Any]:
    cfg = load_channel_config()
    tg = cfg.get("telegram") or {}
    tok = str(tg.get("bot_token") or "").strip()
    cid = str(chat_id or tg.get("default_chat_id") or "").strip()
    if not tok:
        return {"ok": False, "error": "Telegram Bot Token이 설정되지 않았습니다."}
    if not cid:
        return {"ok": False, "error": "Telegram Chat ID가 설정되지 않았습니다."}
    body: Dict[str, Any] = {"chat_id": cid, "text": str(text)[:3900]}
    if inline_buttons:
        body["reply_markup"] = {"inline_keyboard": inline_buttons}
    return _http_json(f"https://api.telegram.org/bot{tok}/sendMessage", body=body, timeout=10.0)


def verify_telegram_connection() -> Dict[str, Any]:
    cfg = load_channel_config()
    tok = str((cfg.get("telegram") or {}).get("bot_token") or "").strip()
    if not tok:
        return {"ok": False, "error": "Telegram Bot Token이 설정되어 있지 않습니다."}
    res = _http_json(f"https://api.telegram.org/bot{tok}/getMe", timeout=8.0)
    if res.get("ok") and isinstance(res.get("result"), dict):
        uname = str(res["result"].get("username") or "")
        save_channel_config({"telegram": {"bot_username": uname}})
    return res


def send_slack_message(text: str, channel: Optional[str] = None) -> Dict[str, Any]:
    cfg = load_channel_config()
    sl = cfg.get("slack") or {}
    hook = str(sl.get("webhook_url") or "").strip()
    bot_tok = str(sl.get("bot_token") or "").strip()
    ch = str(channel or sl.get("default_channel") or "").strip()
    if hook:
        res = _http_json(hook, body={"text": str(text)[:3900]}, timeout=10.0)
        return {"ok": bool(res.get("ok") or res.get("raw") == "ok"), **res}
    if bot_tok and ch:
        return _http_json(
            "https://slack.com/api/chat.postMessage",
            body={"channel": ch, "text": str(text)[:3900]},
            headers={"Authorization": f"Bearer {bot_tok}"},
            timeout=10.0,
        )
    return {"ok": False, "error": "Slack Webhook URL 또는 Bot Token + Channel이 설정되지 않았습니다."}


def _discord_headers(bot_token: str = "") -> Dict[str, str]:
    hdrs = {"User-Agent": DISCORD_USER_AGENT}
    if bot_token:
        hdrs["Authorization"] = f"Bot {bot_token}"
    return hdrs


def _discord_approval_components(approval_id: str) -> List[Dict[str, Any]]:
    return [
        {
            "type": 1,
            "components": [
                {
                    "type": 2,
                    "style": 3,
                    "label": "✅ 승인 재개",
                    "custom_id": f"approve:{approval_id}",
                },
                {
                    "type": 2,
                    "style": 4,
                    "label": "❌ 거절",
                    "custom_id": f"reject:{approval_id}",
                },
            ],
        }
    ]


def verify_discord_connection(api_base: str = DISCORD_API_BASE) -> Dict[str, Any]:
    cfg = load_channel_config()
    tok = str((cfg.get("discord") or {}).get("bot_token") or "").strip()
    if not tok:
        return {"ok": False, "error": "Discord Bot Token이 설정되어 있지 않습니다."}
    me = _http_json(f"{api_base}/users/@me", headers=_discord_headers(tok), timeout=8.0)
    if me.get("id"):
        uname = str(me.get("username") or "")
        uid = str(me.get("id") or "")
        save_channel_config({"discord": {"bot_user_id": uid, "bot_username": uname}})
        return {"ok": True, "user": me}
    return {"ok": False, "error": str(me.get("error") or me.get("message") or "Discord 연결 확인 실패"), "detail": me}


def register_discord_slash_commands(api_base: str = DISCORD_API_BASE) -> Dict[str, Any]:
    """Discord Global Slash Commands (/bots, /run, /approvals, /approve, /reject)를 등록합니다."""
    cfg = load_channel_config()
    dc = cfg.get("discord") or {}
    tok = str(dc.get("bot_token") or "").strip()
    if not tok:
        return {"ok": False, "error": "Discord Bot Token이 필요합니다."}
    app_id = str(dc.get("bot_user_id") or "").strip()
    if not app_id:
        ver = verify_discord_connection(api_base=api_base)
        if not ver.get("ok"):
            return ver
        app_id = str((ver.get("user") or {}).get("id") or "")
    commands = [
        {"name": "bots", "description": "등록된 자율 봇 목록 조회", "type": 1},
        {
            "name": "run",
            "description": "자율 봇 작업 즉시 실행",
            "type": 1,
            "options": [
                {"name": "bot_id", "description": "대상 봇 ID", "type": 3, "required": False},
                {"name": "prompt", "description": "실행할 지시 내용", "type": 3, "required": False},
            ],
        },
        {"name": "approvals", "description": "대기 중인 승인 게이트 조회", "type": 1},
        {
            "name": "approve",
            "description": "승인 게이트 승인 및 재개",
            "type": 1,
            "options": [{"name": "approval_id", "description": "승인 ID (apr-...)", "type": 3, "required": True}],
        },
        {
            "name": "reject",
            "description": "승인 게이트 작업 거절",
            "type": 1,
            "options": [{"name": "approval_id", "description": "승인 ID (apr-...)", "type": 3, "required": True}],
        },
    ]
    req_hdrs = _discord_headers(tok)
    req_hdrs["Content-Type"] = "application/json; charset=utf-8"
    req = Request(
        f"{api_base}/applications/{app_id}/commands",
        data=json.dumps(commands, ensure_ascii=False).encode("utf-8"),
        headers=req_hdrs,
        method="PUT",
    )
    try:
        with urlopen(req, timeout=12.0) as resp:
            registered = json.loads(resp.read().decode("utf-8", errors="replace"))
            return {"ok": True, "count": len(registered) if isinstance(registered, list) else 0, "commands": registered}
    except HTTPError as exc:
        err_txt = exc.read().decode("utf-8", errors="replace") if exc.fp else str(exc)
        return {"ok": False, "status": exc.code, "error": err_txt}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


def send_discord_message(
    text: str,
    channel_id: Optional[str] = None,
    approval_id: Optional[str] = None,
    api_base: str = DISCORD_API_BASE,
) -> Dict[str, Any]:
    cfg = load_channel_config()
    dc = cfg.get("discord") or {}
    tok = str(dc.get("bot_token") or "").strip()
    cid = str(channel_id or dc.get("default_channel_id") or "").strip()
    hook = str(dc.get("webhook_url") or "").strip()
    payload: Dict[str, Any] = {"content": str(text)[:1950]}
    if tok and cid:
        if approval_id:
            payload["components"] = _discord_approval_components(approval_id)
        res = _http_json(
            f"{api_base}/channels/{cid}/messages",
            body=payload,
            headers=_discord_headers(tok),
            timeout=10.0,
        )
        return {"ok": bool(res.get("id")), **res}
    if hook:
        res = _http_json(hook, body=payload, headers={"User-Agent": DISCORD_USER_AGENT}, timeout=10.0)
        return {"ok": bool(res.get("ok") or res.get("id") or not res.get("error")), **res}
    return {"ok": False, "error": "Discord Bot Token + Channel ID 또는 Webhook URL이 설정되지 않았습니다."}


def notify_channels(title: str, body: str, approval_id: Optional[str] = None, category: str = "bot_run") -> Dict[str, Any]:
    cfg = load_channel_config()
    if category == "mission_done" and not cfg.get("notify_on_mission_done", True):
        return {"ok": True, "skipped": True}
    if category == "approval_gate" and not cfg.get("notify_on_approval_gate", True):
        return {"ok": True, "skipped": True}
    if category == "bot_run" and not cfg.get("notify_on_bot_run", True):
        return {"ok": True, "skipped": True}

    msg = f"[{title}]\n{body}"
    results: Dict[str, Any] = {}
    tg = cfg.get("telegram") or {}
    if tg.get("enabled") and tg.get("bot_token") and tg.get("default_chat_id"):
        buttons = None
        if approval_id:
            buttons = [
                [
                    {"text": "✅ 승인 재개", "callback_data": f"approve:{approval_id}"},
                    {"text": "❌ 거절", "callback_data": f"reject:{approval_id}"},
                ]
            ]
        results["telegram"] = send_telegram_message(msg, inline_buttons=buttons)

    dc = cfg.get("discord") or {}
    if dc.get("enabled") and ((dc.get("bot_token") and dc.get("default_channel_id")) or dc.get("webhook_url")):
        results["discord"] = send_discord_message(msg, approval_id=approval_id)

    sl = cfg.get("slack") or {}
    if sl.get("enabled") and (sl.get("webhook_url") or (sl.get("bot_token") and sl.get("default_channel"))):
        results["slack"] = send_slack_message(msg)
    return {"ok": True, "results": results}


class ChannelBridgeDaemon:
    """Telegram Long-Polling 및 Discord Gateway WebSocket 양방향 수신 브리지."""

    def __init__(self, command_handler: Callable[[str, str, str], str]) -> None:
        """
        command_handler(source_channel, sender_id, text) -> reply_text
        """
        self._handler = command_handler
        self._stop_event = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._discord_thread: Optional[threading.Thread] = None
        self.last_poll_at: str = ""
        self.last_error: str = ""
        self.discord_connected: bool = False
        self.discord_last_event_at: str = ""
        self.discord_error: str = ""
        self.discord_intents_mode: str = "full"

    def start(self) -> None:
        self._stop_event.clear()
        if not (self._thread and self._thread.is_alive()):
            self._thread = threading.Thread(target=self._loop, name="TelegramBridgeDaemon", daemon=True)
            self._thread.start()
        if not (self._discord_thread and self._discord_thread.is_alive()):
            self._discord_thread = threading.Thread(target=self._discord_loop, name="DiscordGatewayDaemon", daemon=True)
            self._discord_thread.start()

    def stop(self) -> None:
        self._stop_event.set()
        for t in (self._thread, self._discord_thread):
            if t and t.is_alive():
                t.join(timeout=3.0)

    def _is_chat_allowed(self, chat_id: str, tg_cfg: Dict[str, Any]) -> bool:
        allowed = [str(x).strip() for x in (tg_cfg.get("allowed_chat_ids") or []) if str(x).strip()]
        def_id = str(tg_cfg.get("default_chat_id") or "").strip()
        if allowed:
            return chat_id in allowed
        if def_id:
            return chat_id == def_id
        return True

    def _is_discord_channel_allowed(self, channel_id: str, dc_cfg: Dict[str, Any], is_dm: bool) -> bool:
        allowed = [str(x).strip() for x in (dc_cfg.get("allowed_channel_ids") or []) if str(x).strip()]
        def_id = str(dc_cfg.get("default_channel_id") or "").strip()
        if allowed:
            return channel_id in allowed
        if not is_dm and def_id:
            return channel_id == def_id
        return True

    def _handle_discord_dispatch(self, event_name: str, data: Dict[str, Any], tok: str, api_base: str) -> None:
        if event_name == "READY":
            self.discord_connected = True
            self.discord_error = ""
            self.discord_last_event_at = _now_iso()
            user = data.get("user") or {}
            uid = str(user.get("id") or "")
            uname = str(user.get("username") or "")
            if uid or uname:
                save_channel_config({"discord": {"bot_user_id": uid, "bot_username": uname}})
            return

        if event_name == "MESSAGE_CREATE":
            author = data.get("author") or {}
            if author.get("bot"):
                return
            cfg = load_channel_config()
            dc = cfg.get("discord") or {}
            bot_uid = str(dc.get("bot_user_id") or "")
            if bot_uid and str(author.get("id") or "") == bot_uid:
                return
            cid = str(data.get("channel_id") or "").strip()
            raw_content = str(data.get("content") or "").strip()
            is_dm = not data.get("guild_id")
            if not cid or not raw_content:
                return

            mentioned = bool(
                (bot_uid and re.search(rf"<@!?{re.escape(bot_uid)}>", raw_content))
                or any(str(m.get("id") or "") == bot_uid for m in (data.get("mentions") or []) if isinstance(m, dict))
            )
            cleaned = re.sub(rf"<@!?{re.escape(bot_uid)}>", "", raw_content).strip() if bot_uid else raw_content
            if cleaned.startswith("!"):
                cleaned = "/" + cleaned[1:].strip()

            if is_dm and not str(dc.get("default_channel_id") or "").strip() and cleaned in ("/start", "/help", "help"):
                save_channel_config({"discord": {"default_channel_id": cid}})
            elif not is_dm and not str(dc.get("default_channel_id") or "").strip() and cleaned.startswith("/"):
                save_channel_config({"discord": {"default_channel_id": cid}})

            if not self._is_discord_channel_allowed(cid, dc, is_dm=is_dm):
                return
            if not (cleaned.startswith("/") or mentioned or is_dm):
                return
            if not cleaned:
                cleaned = "/help"
            elif not cleaned.startswith("/"):
                cleaned = "/run bot-research-scout " + cleaned

            self.discord_last_event_at = _now_iso()
            reply = self._handler("discord", cid, cleaned)
            if reply:
                send_discord_message(reply, channel_id=cid, api_base=api_base)
            return

        if event_name == "INTERACTION_CREATE":
            itype = int(data.get("type") or 0)
            iid = str(data.get("id") or "")
            itok = str(data.get("token") or "")
            cid = str(data.get("channel_id") or "")
            if not iid or not itok:
                return
            self.discord_last_event_at = _now_iso()

            if itype == 3:  # MESSAGE_COMPONENT (Button click)
                custom_id = str((data.get("data") or {}).get("custom_id") or "").strip()
                cmd_txt = custom_id.replace(":", " ", 1)
                if cmd_txt and not cmd_txt.startswith("/"):
                    cmd_txt = "/" + cmd_txt
                reply = self._handler("discord", cid, cmd_txt)
                orig_content = str(((data.get("message") or {}).get("content")) or "")
                updated_content = (orig_content + f"\n\n---\n{reply}")[:1950] if orig_content else reply[:1950]
                _http_json(
                    f"{api_base}/interactions/{iid}/{itok}/callback",
                    body={
                        "type": 7,  # UPDATE_MESSAGE: 버튼 비활성화/제거 및 결과 반영
                        "data": {"content": updated_content, "components": []},
                    },
                    headers={"User-Agent": DISCORD_USER_AGENT},
                    timeout=8.0,
                )
            elif itype == 2:  # APPLICATION_COMMAND (/bots, /run, ...)
                d_obj = data.get("data") or {}
                cmd_name = str(d_obj.get("name") or "").strip().lower()
                opts = {
                    str(o.get("name") or ""): str(o.get("value") or "")
                    for o in (d_obj.get("options") or [])
                    if isinstance(o, dict)
                }
                if cmd_name == "run":
                    cmd_str = f"/run {opts.get('bot_id', 'bot-research-scout')} {opts.get('prompt', '')}".strip()
                elif cmd_name in ("approve", "reject"):
                    cmd_str = f"/{cmd_name} {opts.get('approval_id', '')}".strip()
                else:
                    cmd_str = f"/{cmd_name}"
                reply = self._handler("discord", cid, cmd_str)
                _http_json(
                    f"{api_base}/interactions/{iid}/{itok}/callback",
                    body={"type": 4, "data": {"content": reply[:1950]}},
                    headers={"User-Agent": DISCORD_USER_AGENT},
                    timeout=8.0,
                )

    async def _run_discord_ws_once(self, ws_url: str, tok: str, intents: int, api_base: str) -> None:
        last_seq: Optional[int] = None
        hb_task: Optional[asyncio.Task] = None
        async with websockets.connect(ws_url, max_size=10 * 1024 * 1024, open_timeout=12) as ws:
            hello_raw = await asyncio.wait_for(ws.recv(), timeout=12.0)
            hello = json.loads(hello_raw)
            hb_ms = int(((hello.get("d") or {}).get("heartbeat_interval")) or 41250)

            async def heartbeat_loop() -> None:
                await asyncio.sleep((hb_ms / 1000.0) * random.uniform(0.1, 0.5))
                while not self._stop_event.is_set():
                    await ws.send(json.dumps({"op": 1, "d": last_seq}))
                    await asyncio.sleep(hb_ms / 1000.0)

            hb_task = asyncio.create_task(heartbeat_loop())
            try:
                await ws.send(
                    json.dumps(
                        {
                            "op": 2,
                            "d": {
                                "token": tok,
                                "intents": intents,
                                "properties": {
                                    "os": "windows",
                                    "browser": "vinco_office",
                                    "device": "vinco_office",
                                },
                            },
                        }
                    )
                )
                while not self._stop_event.is_set():
                    try:
                        raw = await asyncio.wait_for(ws.recv(), timeout=2.0)
                    except asyncio.TimeoutError:
                        continue
                    except websockets.exceptions.ConnectionClosedOK:
                        break
                    pkt = json.loads(raw)
                    if pkt.get("s") is not None:
                        last_seq = pkt["s"]
                    op = pkt.get("op")
                    if op == 1:
                        await ws.send(json.dumps({"op": 1, "d": last_seq}))
                    elif op == 7:  # Reconnect
                        break
                    elif op == 9:  # Invalid session
                        break
                    elif op == 0:
                        ev_name = str(pkt.get("t") or "")
                        ev_data = pkt.get("d") if isinstance(pkt.get("d"), dict) else {}
                        await asyncio.to_thread(self._handle_discord_dispatch, ev_name, ev_data, tok, api_base)
            finally:
                if hb_task:
                    hb_task.cancel()
                    try:
                        await hb_task
                    except BaseException:
                        pass

    def _discord_loop(self) -> None:
        minimal_fallback = False
        while not self._stop_event.is_set():
            cfg = load_channel_config()
            dc = cfg.get("discord") or {}
            tok = str(dc.get("bot_token") or "").strip()
            if not (dc.get("enabled") and dc.get("listen_gateway", True) and tok):
                self.discord_connected = False
                self._stop_event.wait(4.0)
                continue

            api_base = DISCORD_API_BASE
            gw_url = str(dc.get("gateway_url") or "").strip()
            if not gw_url:
                gw_info = _http_json(f"{api_base}/gateway/bot", headers=_discord_headers(tok), timeout=8.0)
                gw_url = str(gw_info.get("url") or "").strip()
                if not gw_url:
                    self.discord_connected = False
                    self.discord_error = str(gw_info.get("error") or gw_info.get("message") or "Discord Gateway 조회 실패")[:240]
                    self._stop_event.wait(6.0)
                    continue
                if "v=" not in gw_url:
                    gw_url = gw_url.rstrip("/") + "/?v=10&encoding=json"

            want_full = bool(dc.get("message_content_intent", True)) and not minimal_fallback
            intents = DISCORD_INTENTS_FULL if want_full else DISCORD_INTENTS_MINIMAL
            self.discord_intents_mode = "full" if want_full else "minimal"
            try:
                asyncio.run(self._run_discord_ws_once(gw_url, tok, intents, api_base))
                self.discord_connected = False
                self._stop_event.wait(2.0)
            except websockets.exceptions.ConnectionClosed as cc:
                self.discord_connected = False
                if getattr(cc, "code", 0) == 4014 and want_full:
                    minimal_fallback = True
                    self.discord_error = "MESSAGE_CONTENT Intent 미활성화(4014) -> DM/@멘션·버튼 전용 모드로 자동 전환했습니다."
                    save_channel_config({"discord": {"message_content_intent": False}})
                else:
                    self.discord_error = f"Discord Gateway 종료 (code={getattr(cc, 'code', '?')}): {str(cc)[:180]}"
                self._stop_event.wait(4.0)
            except Exception as exc:
                self.discord_connected = False
                self.discord_error = f"Discord Gateway 오류: {str(exc)[:200]}"
                self._stop_event.wait(5.0)

    def _loop(self) -> None:
        while not self._stop_event.is_set():
            cfg = load_channel_config()
            tg = cfg.get("telegram") or {}
            tok = str(tg.get("bot_token") or "").strip()
            if not (tg.get("enabled") and tg.get("poll_updates", True) and tok):
                self._stop_event.wait(5.0)
                continue

            offset = int(tg.get("last_update_id") or 0) + 1
            res = _http_json(
                f"https://api.telegram.org/bot{tok}/getUpdates?timeout=15&offset={offset}",
                timeout=20.0,
            )
            self.last_poll_at = _now_iso()
            if not res.get("ok"):
                self.last_error = str(res.get("error") or "Telegram polling error")[:240]
                self._stop_event.wait(5.0)
                continue
            self.last_error = ""
            updates = res.get("result") or []
            max_uid = int(tg.get("last_update_id") or 0)
            for upd in updates:
                if not isinstance(upd, dict):
                    continue
                uid = int(upd.get("update_id") or 0)
                if uid > max_uid:
                    max_uid = uid
                cb = upd.get("callback_query")
                if isinstance(cb, dict):
                    msg_obj = cb.get("message") or {}
                    cid = str((msg_obj.get("chat") or {}).get("id") or "")
                    data_str = str(cb.get("data") or "").strip()
                    cb_id = str(cb.get("id") or "")
                    if cid and self._is_chat_allowed(cid, tg) and data_str:
                        cmd_txt = data_str.replace(":", " ", 1)
                        if not cmd_txt.startswith("/"):
                            cmd_txt = "/" + cmd_txt
                        reply = self._handler("telegram", cid, cmd_txt)
                        if cb_id:
                            _http_json(
                                f"https://api.telegram.org/bot{tok}/answerCallbackQuery",
                                body={"callback_query_id": cb_id, "text": reply[:180]},
                                timeout=6.0,
                            )
                        send_telegram_message(reply, chat_id=cid)
                    continue

                msg = upd.get("message") or upd.get("edited_message")
                if isinstance(msg, dict):
                    cid = str((msg.get("chat") or {}).get("id") or "")
                    txt = str(msg.get("text") or "").strip()
                    if not cid or not txt:
                        continue
                    if not str(tg.get("default_chat_id") or "").strip() and txt in ("/start", "/help"):
                        save_channel_config({"telegram": {"default_chat_id": cid}})
                    if not self._is_chat_allowed(cid, tg):
                        continue
                    reply = self._handler("telegram", cid, txt)
                    if reply:
                        send_telegram_message(reply, chat_id=cid)
            if max_uid > int(tg.get("last_update_id") or 0):
                save_channel_config({"telegram": {"last_update_id": max_uid}})
