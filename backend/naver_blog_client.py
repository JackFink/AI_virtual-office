"""
네이버 블로그 스마트에디터 ONE CDP 자동화 클라이언트
- 네이버 공식 글쓰기 오픈 API가 2020.05.06 종료되어 Chrome/Edge CDP(DevTools Protocol)로 제어
- 전용 Chrome 프로필(--user-data-dir)로 로그인 세션 유지 (로그인/2FA/CAPTCHA 감지 시 우회 금지, needs_human=True 반환)
- 기본값: 제목 + 본문 + 로컬 사진(직접 첨부) + '저장'(임시저장)까지 자동화
- 옵션(auto_publish=True / --publish): 임시저장 후 발행 레이어 → 태그 → 최종 '발행' 클릭까지 자동화
"""
from __future__ import annotations

import asyncio
import html as _html
import json
import os
import re
import subprocess
import threading
import time
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.request import Request, urlopen

import websockets

from backend.browser_agent import (
    _http_get_json,
    _wait_cdp_ready,
    bring_cdp_page_to_front,
    close_cdp_browser,
    detect_installed_browsers,
    find_local_browser_exe,
    get_active_page_target,
    is_non_interactive_desktop,
    open_fresh_page_target,
    probe_cdp_ready,
)
from backend.config_paths import (
    BOT_PROFILES_DIR,
    NAVER_BLOG_CONFIG_FILE,
    ensure_config_directories,
)
from backend.image_optimizer import optimize_image_for_blog

NAVER_BLOG_BOT_ID = "naver-blog-publisher"
DEFAULT_NAVER_CDP_PORT = 19288
DEFAULT_NAVER_BROWSER_TYPE = "whale"
VALID_NAVER_BROWSER_TYPES = ("whale", "chrome", "edge")

_NAVER_LOCK = threading.RLock()
_NAVER_BROWSER_PROC: Dict[str, Any] = {}


def _normalize_browser_type(raw: Any) -> str:
    val = str(raw or "").strip().lower()
    if val in VALID_NAVER_BROWSER_TYPES:
        return val
    return DEFAULT_NAVER_BROWSER_TYPE


def _resolve_naver_profile_dir(browser_type: str) -> Path:
    btype = _normalize_browser_type(browser_type)
    if btype == "whale":
        return (BOT_PROFILES_DIR / "naver-blog-whale").resolve()
    if btype == "edge":
        return (BOT_PROFILES_DIR / "naver-blog-edge").resolve()
    return (BOT_PROFILES_DIR / NAVER_BLOG_BOT_ID).resolve()


def _utc_now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _read_json_safe(path: Path) -> Optional[Dict[str, Any]]:
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def _write_json_atomic(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def load_naver_config() -> Dict[str, Any]:
    with _NAVER_LOCK:
        raw = _read_json_safe(NAVER_BLOG_CONFIG_FILE) or {}
        tags_raw = raw.get("default_tags")
        tags = [str(t).strip() for t in tags_raw if str(t).strip()] if isinstance(tags_raw, list) else []
        try:
            port = int(raw.get("cdp_port") or DEFAULT_NAVER_CDP_PORT)
        except (TypeError, ValueError):
            port = DEFAULT_NAVER_CDP_PORT
        return {
            "blog_id": str(raw.get("blog_id") or "").strip(),
            "cdp_port": port,
            "browser_type": _normalize_browser_type(raw.get("browser_type")),
            "browser_exe": str(raw.get("browser_exe") or "").strip(),
            "default_tags": tags,
            "default_category": str(raw.get("default_category") or "").strip(),
            "updated_at": str(raw.get("updated_at") or ""),
        }


def save_naver_config(
    blog_id: Optional[str] = None,
    cdp_port: Optional[int] = None,
    default_tags: Optional[List[str]] = None,
    default_category: Optional[str] = None,
    browser_type: Optional[str] = None,
    browser_exe: Optional[str] = None,
) -> Dict[str, Any]:
    with _NAVER_LOCK:
        cur = load_naver_config()
        if blog_id is not None:
            cur["blog_id"] = str(blog_id).strip()
        if cdp_port is not None:
            cur["cdp_port"] = int(cdp_port)
        if browser_type is not None:
            cur["browser_type"] = _normalize_browser_type(browser_type)
        if browser_exe is not None:
            cur["browser_exe"] = str(browser_exe).strip()
        if default_tags is not None:
            cur["default_tags"] = [str(t).strip() for t in default_tags if str(t).strip()]
        if default_category is not None:
            cur["default_category"] = str(default_category).strip()
        cur["updated_at"] = _utc_now_iso()
        _write_json_atomic(NAVER_BLOG_CONFIG_FILE, cur)
        return cur


def get_naver_status() -> Dict[str, Any]:
    cfg = load_naver_config()
    port = int(cfg.get("cdp_port") or DEFAULT_NAVER_CDP_PORT)
    btype = _normalize_browser_type(cfg.get("browser_type"))
    custom_exe = str(cfg.get("browser_exe") or "").strip() or None
    installed = detect_installed_browsers()
    resolved_exe = find_local_browser_exe(preferred=btype, custom_path=custom_exe)
    cdp_info = probe_cdp_ready(port, timeout_sec=0.3)
    profile_dir = _resolve_naver_profile_dir(btype)
    return {
        "ok": True,
        "configured": bool(cfg.get("blog_id")),
        "blog_id": cfg.get("blog_id") or "",
        "cdp_port": port,
        "browser_type": btype,
        "browser_exe": resolved_exe or "",
        "installed_browsers": installed,
        "browser_running": cdp_info is not None,
        "browser": (cdp_info or {}).get("Browser", ""),
        "profile_dir": str(profile_dir),
        "default_tags": cfg.get("default_tags") or [],
        "default_category": cfg.get("default_category") or "",
        "updated_at": cfg.get("updated_at") or "",
        "official_api_notice": "네이버 블로그 공식 글쓰기 오픈 API는 2020.05.06 종료되어 네이버 웨일(기본)·Chrome/Edge CDP 자동화 방식을 사용합니다.",
    }


def launch_naver_browser(
    blog_id: Optional[str] = None,
    open_login: bool = True,
    cdp_port: Optional[int] = None,
    browser_type: Optional[str] = None,
    browser_exe: Optional[str] = None,
) -> Dict[str, Any]:
    ensure_config_directories()
    cfg = load_naver_config()
    bid = str(blog_id or cfg.get("blog_id") or "").strip()
    port = int(cdp_port or cfg.get("cdp_port") or DEFAULT_NAVER_CDP_PORT)
    btype = _normalize_browser_type(browser_type or cfg.get("browser_type"))
    custom_exe = str(browser_exe or cfg.get("browser_exe") or "").strip() or None
    profile_dir = _resolve_naver_profile_dir(btype)

    desktop_warning = (
        "현재 server.py가 에이전트 격리 데스크톱에서 실행 중이라 새로 열린 브라우저 창이 사용자 모니터에 보이지 않을 수 있습니다. "
        "사용자 화면에 웨일 창을 띄우려면 프로젝트 폴더의 open_naver_whale_login.bat을 직접 실행하거나 "
        "stop_server.bat 후 start_server.bat을 직접 실행하세요."
        if is_non_interactive_desktop()
        else ""
    )

    existing = probe_cdp_ready(port, timeout_sec=0.4)
    if existing:
        bring_cdp_page_to_front(port)
        out_reused: Dict[str, Any] = {
            "ok": True,
            "reused": True,
            "cdp_port": port,
            "blog_id": bid,
            "browser_type": btype,
            "browser": existing.get("Browser", ""),
            "profile_dir": str(profile_dir),
        }
        if desktop_warning:
            out_reused["desktop_warning"] = desktop_warning
        return out_reused

    if is_non_interactive_desktop():
        return {
            "ok": False,
            "needs_interactive_desktop": True,
            "cdp_port": port,
            "blog_id": bid,
            "browser_type": btype,
            "error": (
                "현재 server.py가 에이전트 격리 데스크톱에서 실행 중이라 사용자 모니터에 브라우저 창을 직접 띄울 수 없습니다. "
                "탐색기에서 open_naver_whale_login.bat을 실행하거나 stop_server.bat 후 start_server.bat을 직접 실행하세요."
            ),
        }

    exe = find_local_browser_exe(preferred=btype, custom_path=custom_exe)
    if not exe:
        raise RuntimeError(f"로컬 브라우저({btype}/Chrome/Edge)를 찾을 수 없습니다.")

    profile_dir.mkdir(parents=True, exist_ok=True)

    target_url = f"https://blog.naver.com/{bid}/postwrite" if bid else "https://blog.naver.com"
    if open_login:
        start_url = f"https://nid.naver.com/nidlogin.login?url={target_url}"
    else:
        start_url = target_url

    args = [
        exe,
        f"--user-data-dir={profile_dir}",
        f"--remote-debugging-port={port}",
        "--remote-allow-origins=*",
        "--no-first-run",
        "--no-default-browser-check",
        "--window-size=1320,900",
        start_url,
    ]
    proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ver = _wait_cdp_ready(port, timeout_sec=12.0)
    if not ver:
        try:
            proc.terminate()
        except Exception:
            pass
        raise RuntimeError(f"네이버 블로그용 브라우저({btype}) CDP 기동 타임아웃 (port={port})")

    with _NAVER_LOCK:
        _NAVER_BROWSER_PROC["proc"] = proc
        _NAVER_BROWSER_PROC["pid"] = proc.pid
        _NAVER_BROWSER_PROC["port"] = port

    out_launched: Dict[str, Any] = {
        "ok": True,
        "reused": False,
        "cdp_port": port,
        "pid": proc.pid,
        "blog_id": bid,
        "browser_type": btype,
        "browser_exe": exe,
        "browser": ver.get("Browser", ""),
        "profile_dir": str(profile_dir),
        "start_url": start_url,
    }
    if desktop_warning:
        out_launched["desktop_warning"] = desktop_warning
    return out_launched


def wait_naver_browser_exit(cdp_port: Optional[int] = None) -> None:
    """Blocks until the launched Naver browser CDP port closes (used by CLI --keep-alive daemon mode)."""
    with _NAVER_LOCK:
        proc = _NAVER_BROWSER_PROC.get("proc")
        port = int(cdp_port or _NAVER_BROWSER_PROC.get("port") or load_naver_config().get("cdp_port") or DEFAULT_NAVER_CDP_PORT)
    if proc is not None:
        try:
            proc.wait()
        except Exception:
            pass
    while probe_cdp_ready(port, timeout_sec=1.0) is not None:
        time.sleep(2.0)


def stop_naver_browser(cdp_port: Optional[int] = None) -> Dict[str, Any]:
    with _NAVER_LOCK:
        proc = _NAVER_BROWSER_PROC.pop("proc", None)
        pid = _NAVER_BROWSER_PROC.pop("pid", None)
        saved_port = _NAVER_BROWSER_PROC.pop("port", None)
        port = int(cdp_port or saved_port or load_naver_config().get("cdp_port") or DEFAULT_NAVER_CDP_PORT)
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
        elif pid and os.name == "nt":
            try:
                subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True, timeout=4)
                stopped = True
            except Exception:
                pass
        if not stopped:
            stopped = close_cdp_browser(port)
    return {"ok": True, "stopped": stopped, "cdp_port": port}


# ---------------------------------------------------------------------------
# Markdown Parser & Offline naver_ready.html Generator
# ---------------------------------------------------------------------------

def _strip_inline_md(text: str) -> str:
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", s)
    return s.strip()


def parse_markdown_for_naver(
    md_path: Path | str,
    optimize_images: bool = True,
    max_image_width: int = 1600,
) -> Dict[str, Any]:
    path = Path(md_path).resolve()
    if not path.is_file():
        raise FileNotFoundError(f"마크다운 파일을 찾을 수 없습니다: {path}")

    text = path.read_text(encoding="utf-8")
    title = ""
    title_consumed = False
    blocks: List[Dict[str, Any]] = []
    images: List[Dict[str, Any]] = []
    in_code = False
    code_lines: List[str] = []

    for raw in text.splitlines():
        stripped = raw.strip()
        if stripped.startswith("```"):
            if not in_code:
                in_code = True
                code_lines.clear()
            else:
                if code_lines:
                    blocks.append({"type": "paragraph", "text": "\n".join(code_lines)})
                in_code = False
                code_lines.clear()
            continue
        if in_code:
            code_lines.append(raw)
            continue
        if not stripped:
            continue

        h1_m = re.match(r"^#\s+(.+)$", stripped)
        if h1_m:
            if not title_consumed:
                title = _strip_inline_md(h1_m.group(1))
                title_consumed = True
            else:
                blocks.append({"type": "heading", "level": 2, "text": _strip_inline_md(h1_m.group(1))})
            continue

        h2_m = re.match(r"^(#{2,3})\s+(.+)$", stripped)
        if h2_m:
            blocks.append(
                {
                    "type": "heading",
                    "level": len(h2_m.group(1)),
                    "text": _strip_inline_md(h2_m.group(2)),
                }
            )
            continue

        img_m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if img_m:
            alt_txt = img_m.group(1).strip()
            src_raw = img_m.group(2).strip()
            if re.match(r"^https?://", src_raw, re.IGNORECASE):
                img_item = {
                    "type": "image_url",
                    "alt": alt_txt,
                    "src": src_raw,
                    "resolved_path": "",
                    "exists": False,
                }
                blocks.append(img_item)
                continue

            cand = (path.parent / src_raw).resolve()
            resolved = cand
            opt_meta: Dict[str, Any] = {
                "optimized": False,
                "original_bytes": cand.stat().st_size if cand.is_file() else 0,
                "final_bytes": cand.stat().st_size if cand.is_file() else 0,
                "width": 0,
                "height": 0,
            }
            if cand.is_file() and optimize_images:
                opt_res = optimize_image_for_blog(
                    cand,
                    max_width=max_image_width,
                    cache_dir=path.parent / ".optimized_cache",
                )
                resolved = Path(opt_res["path"])
                opt_meta = opt_res
            img_item = {
                "type": "image",
                "alt": alt_txt,
                "original_src": src_raw,
                "resolved_path": str(resolved),
                "exists": resolved.is_file(),
                "optimized": bool(opt_meta.get("optimized")),
                "original_bytes": int(opt_meta.get("original_bytes") or 0),
                "final_bytes": int(opt_meta.get("final_bytes") or 0),
            }
            blocks.append(img_item)
            images.append(img_item)
            continue

        if re.match(r"^(?:-{3,}|\*{3,}|_{3,})$", stripped):
            blocks.append({"type": "hr"})
            continue

        clean_txt = _strip_inline_md(stripped.lstrip(">").strip())
        if clean_txt:
            blocks.append({"type": "paragraph", "text": clean_txt})

    return {
        "title": title or path.stem,
        "blocks": blocks,
        "images": images,
        "source_md": str(path),
    }


def prepare_naver_html(
    md_path: Path | str,
    tags: Optional[List[str]] = None,
    optimize_images: bool = True,
) -> Dict[str, Any]:
    parsed = parse_markdown_for_naver(md_path, optimize_images=optimize_images)
    src_path = Path(parsed["source_md"])
    out_html = src_path.parent / "naver_ready.html"
    tag_list = tags or load_naver_config().get("default_tags") or []

    body_nodes: List[str] = []
    for blk in parsed["blocks"]:
        btype = blk["type"]
        if btype == "heading":
            tag = f"h{min(3, max(2, int(blk.get('level') or 2)))}"
            body_nodes.append(f"<{tag}>{_html.escape(blk['text'])}</{tag}>")
        elif btype == "paragraph":
            body_nodes.append(f"<p>{_html.escape(blk['text'])}</p>")
        elif btype == "hr":
            body_nodes.append("<hr />")
        elif btype in ("image", "image_url"):
            label = blk.get("resolved_path") or blk.get("src") or blk.get("original_src") or ""
            body_nodes.append(
                f"<p style=\"color:#0f766e;font-weight:700;background:#f0fdfa;padding:8px 12px;border-radius:6px;\">"
                f"[사진 첨부 위치: {_html.escape(Path(label).name if label else '이미지')}] ({_html.escape(blk.get('alt') or '')})</p>"
            )

    img_list_html = "".join(
        f"<li><code>{_html.escape(im['resolved_path'])}</code> "
        f"({im['original_bytes']:,}B → {im['final_bytes']:,}B)</li>"
        for im in parsed["images"]
    )
    doc = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8" />
<title>네이버 스마트에디터 붙여넣기 도우미 - {_html.escape(parsed['title'])}</title>
<style>
  body {{ font-family: 'Noto Sans KR', sans-serif; max-width: 820px; margin: 32px auto; padding: 0 20px; color: #1e293b; line-height: 1.7; }}
  .toolbar {{ display: flex; flex-wrap: wrap; gap: 10px; padding: 14px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 10px; margin-bottom: 24px; }}
  button {{ cursor: pointer; border: 0; background: #03c75a; color: #fff; padding: 9px 14px; border-radius: 8px; font-weight: 700; }}
  button.sec {{ background: #334155; }}
  #postTitle {{ font-size: 24px; font-weight: 800; padding: 12px; border: 1px dashed #94a3b8; border-radius: 8px; margin-bottom: 18px; }}
  #postBody {{ padding: 18px; border: 1px solid #cbd5e1; border-radius: 10px; background: #fff; }}
</style>
</head>
<body>
  <div class="toolbar">
    <button onclick="copyText('postTitle')">1. 제목 복사</button>
    <button onclick="copyRich('postBody')">2. 본문 서식 복사 (스마트에디터 붙여넣기)</button>
    <button class="sec" onclick="copyPlain('tagLine')">3. 태그 복사</button>
    <span id="statusMsg" style="align-self:center;font-size:13px;color:#0f766e;"></span>
  </div>
  <div id="postTitle">{_html.escape(parsed['title'])}</div>
  <div id="tagLine" style="margin-bottom:14px;color:#475569;">{_html.escape(', '.join(tag_list))}</div>
  <div id="postBody">{''.join(body_nodes)}</div>
  <h3>첨부용 경량화 이미지 파일 ({len(parsed['images'])}장)</h3>
  <ul>{img_list_html}</ul>
<script>
function setMsg(t) {{ document.getElementById('statusMsg').textContent = t; }}
function copyText(id) {{
  navigator.clipboard.writeText(document.getElementById(id).innerText);
  setMsg('복사 완료!');
}}
function copyPlain(id) {{ copyText(id); }}
function copyRich(id) {{
  const el = document.getElementById(id);
  const range = document.createRange();
  range.selectNodeContents(el);
  const sel = window.getSelection();
  sel.removeAllRanges();
  sel.addRange(range);
  document.execCommand('copy');
  sel.removeAllRanges();
  setMsg('본문 서식 복사 완료! 스마트에디터 본문에 Ctrl+V 하세요.');
}}
</script>
</body>
</html>"""
    out_html.write_text(doc, encoding="utf-8")
    return {
        "ok": True,
        "html_path": str(out_html),
        "title": parsed["title"],
        "images": parsed["images"],
        "blocks_count": len(parsed["blocks"]),
    }


# ---------------------------------------------------------------------------
# SmartEditor ONE CDP Automation Core
# ---------------------------------------------------------------------------

class _CdpSession:
    """Async websockets CDP helper keeping RPC responses and async events cleanly separated."""

    def __init__(self, ws_url: str):
        self.ws_url = ws_url
        self.ws: Any = None
        self._msg_id = 0
        self.contexts: List[Dict[str, Any]] = []
        self.events: List[Dict[str, Any]] = []
        self.alerts_seen: List[Dict[str, Any]] = []
        self.popups_seen: List[Dict[str, Any]] = []

    async def __aenter__(self) -> "_CdpSession":
        self.ws = await websockets.connect(self.ws_url, max_size=30 * 1024 * 1024, open_timeout=10, proxy=None)
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        if self.ws is not None:
            await self.ws.close()

    def _record_event(self, payload: Dict[str, Any]) -> None:
        method = payload.get("method")
        params = payload.get("params") or {}
        if method == "Runtime.executionContextCreated":
            ctx = params.get("context") or {}
            if ctx.get("id") is not None:
                self.contexts.append(ctx)
        elif method == "Runtime.executionContextDestroyed":
            cid = params.get("executionContextId")
            self.contexts = [c for c in self.contexts if c.get("id") != cid]
        elif method == "Runtime.executionContextsCleared":
            self.contexts.clear()
        elif method == "Page.javascriptDialogOpening":
            self.alerts_seen.append(
                {
                    "type": str(params.get("type") or ""),
                    "message": str(params.get("message") or ""),
                    "url": str(params.get("url") or ""),
                }
            )
        self.events.append(payload)

    async def handle_js_dialogs(self, accept: bool = True) -> List[Dict[str, Any]]:
        handled: List[Dict[str, Any]] = []
        for ev in list(self.events):
            if ev.get("method") == "Page.javascriptDialogOpening":
                self.events.remove(ev)
                p = ev.get("params") or {}
                try:
                    await self.call("Page.handleJavaScriptDialog", {"accept": accept})
                except Exception:
                    pass
                handled.append({"type": p.get("type", ""), "message": p.get("message", "")})
        return handled

    async def call(self, method: str, params: Optional[Dict[str, Any]] = None, timeout: float = 15.0) -> Dict[str, Any]:
        self._msg_id += 1
        req_id = self._msg_id
        await self.ws.send(json.dumps({"id": req_id, "method": method, "params": params or {}}))
        deadline = time.time() + timeout
        while True:
            rem = max(0.1, deadline - time.time())
            try:
                raw = await asyncio.wait_for(self.ws.recv(), timeout=rem)
            except asyncio.TimeoutError as exc:
                raise TimeoutError(f"CDP {method} 응답 시간 초과 ({timeout}s)") from exc
            data = json.loads(raw)
            if data.get("id") == req_id:
                if "error" in data and data["error"]:
                    raise RuntimeError(f"CDP {method} 오류: {data['error']}")
                return data.get("result") or {}
            if data.get("method") == "Page.javascriptDialogOpening" and method != "Page.handleJavaScriptDialog":
                self._record_event(data)
                self._msg_id += 1
                await self.ws.send(
                    json.dumps(
                        {
                            "id": self._msg_id,
                            "method": "Page.handleJavaScriptDialog",
                            "params": {"accept": True},
                        }
                    )
                )
                continue
            self._record_event(data)

    async def wait_for_event(self, event_name: str, timeout: float = 8.0) -> Dict[str, Any]:
        for idx, ev in enumerate(self.events):
            if ev.get("method") == event_name:
                self.events.pop(idx)
                return ev.get("params") or {}
        deadline = time.time() + timeout
        while time.time() < deadline:
            rem = max(0.1, deadline - time.time())
            raw = await asyncio.wait_for(self.ws.recv(), timeout=rem)
            data = json.loads(raw)
            if data.get("method") == event_name:
                return data.get("params") or {}
            self._record_event(data)
        raise TimeoutError(f"CDP 이벤트 대기 시간 초과: {event_name}")

    async def drain_events(self, wait_sec: float = 0.3) -> None:
        deadline = time.time() + wait_sec
        while time.time() < deadline:
            try:
                raw = await asyncio.wait_for(self.ws.recv(), timeout=0.08)
                data = json.loads(raw)
                if "method" in data:
                    self._record_event(data)
            except asyncio.TimeoutError:
                break

    async def eval_in_ctx(self, ctx_id: Optional[int], expr: str) -> Any:
        params: Dict[str, Any] = {"expression": expr, "returnByValue": True, "awaitPromise": True}
        if ctx_id is not None:
            params["contextId"] = ctx_id
        res = await self.call("Runtime.evaluate", params, timeout=12.0)
        if res.get("exceptionDetails"):
            return None
        return (res.get("result") or {}).get("value")

    async def click_point(self, x: float, y: float) -> None:
        await self.call(
            "Input.dispatchMouseEvent",
            {"type": "mouseMoved", "x": x, "y": y, "button": "none", "clickCount": 0},
        )
        await self.call(
            "Input.dispatchMouseEvent",
            {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1},
        )
        await self.call(
            "Input.dispatchMouseEvent",
            {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1},
        )

    async def press_enter(self) -> None:
        for ev_type in ("keyDown", "keyUp"):
            await self.call(
                "Input.dispatchKeyEvent",
                {
                    "type": ev_type,
                    "key": "Enter",
                    "code": "Enter",
                    "windowsVirtualKeyCode": 13,
                    "nativeVirtualKeyCode": 13,
                },
            )

    async def toggle_bold(self) -> None:
        await self.call(
            "Input.dispatchKeyEvent",
            {
                "type": "keyDown",
                "key": "b",
                "code": "KeyB",
                "modifiers": 2,
                "windowsVirtualKeyCode": 66,
            },
        )
        await self.call(
            "Input.dispatchKeyEvent",
            {
                "type": "keyUp",
                "key": "b",
                "code": "KeyB",
                "modifiers": 2,
                "windowsVirtualKeyCode": 66,
            },
        )


def _rect_center_js(selector: str, iframe_hint: bool = True) -> str:
    sel_json = json.dumps(selector)
    return f"""(() => {{
        const el = document.querySelector({sel_json});
        if (!el) return null;
        el.scrollIntoView({{ block: 'center', inline: 'nearest' }});
        const r = el.getBoundingClientRect();
        if (r.width <= 0 || r.height <= 0) return null;
        let ox = 0, oy = 0;
        if ({'true' if iframe_hint else 'false'} && window.frameElement) {{
            const fr = window.frameElement.getBoundingClientRect();
            ox = fr.left;
            oy = fr.top;
        }}
        return {{ x: ox + r.left + r.width / 2, y: oy + r.top + r.height / 2 }};
    }})()"""


async def _inspect_and_handle_dom_popups(
    cdp: _CdpSession,
    editor_ctx_id: Optional[int],
    dismiss_known: bool = True,
) -> List[Dict[str, Any]]:
    """스마트에디터 ONE 내부 HTML 팝업·알림창·토스트 메시지를 감지해 기록하고, 알려진 차단 팝업을 닫습니다."""
    js_scan = """(() => {
        const els = Array.from(document.querySelectorAll(
            '[role="dialog"], [role="alertdialog"], [role="alert"], .se-popup, .se-popup-alert, .se-toast, [class*="popup_layer"], [class*="alert_layer"]'
        ));
        const items = [];
        for (const el of els) {
            const cls = (el.className || '').toString();
            if (cls.includes('se-flayer-unified-toolbar')) continue;
            const r = el.getBoundingClientRect();
            const st = window.getComputedStyle(el);
            if (r.width <= 12 || r.height <= 12 || st.display === 'none' || st.visibility === 'hidden' || st.opacity === '0') continue;
            const txt = (el.innerText || '').replace(/\\s+/g, ' ').trim().slice(0, 240);
            if (!txt) continue;
            const btns = Array.from(el.querySelectorAll('button')).map(b => (b.innerText || '').trim()).filter(Boolean).slice(0, 6);
            items.push({ cls: cls.slice(0, 90), text: txt, buttons: btns });
        }
        return items.slice(0, 10);
    })()"""
    found: List[Dict[str, Any]] = []
    seen_texts = {str(p.get("text") or "") for p in cdp.popups_seen}
    for ctx_id in ({editor_ctx_id, None}):
        try:
            res = await cdp.eval_in_ctx(ctx_id, js_scan)
            if isinstance(res, list):
                for item in res:
                    if isinstance(item, dict) and item.get("text"):
                        found.append(item)
                        if item["text"] not in seen_texts:
                            cdp.popups_seen.append(item)
                            seen_texts.add(item["text"])
        except Exception:
            pass

    if dismiss_known and editor_ctx_id is not None:
        for sel in (
            ".se-popup-button-cancel",
            ".se-help-panel-close-button",
            ".se-popup-alert .se-popup-button-confirm",
        ):
            try:
                pt = await cdp.eval_in_ctx(editor_ctx_id, _rect_center_js(sel))
                if isinstance(pt, dict):
                    await cdp.click_point(pt["x"], pt["y"])
                    await asyncio.sleep(0.5)
            except Exception:
                pass
    return found


async def _cleanup_stale_postwrite_tabs(cdp_port: int, keep_target_id: Optional[str] = None) -> int:
    """이전 실행에서 알림창 등으로 남아 있는 구 /postwrite 탭을 정리해 화면 팝업 잔존을 방지합니다."""
    try:
        ver = probe_cdp_ready(int(cdp_port), timeout_sec=0.5)
        b_ws = (ver or {}).get("webSocketDebuggerUrl")
        tabs = _http_get_json(f"http://127.0.0.1:{int(cdp_port)}/json/list", timeout=2.5)
    except Exception:
        return 0
    if not isinstance(tabs, list) or not b_ws:
        return 0

    stale = [
        t
        for t in tabs
        if isinstance(t, dict)
        and t.get("type") == "page"
        and str(t.get("id") or "") != str(keep_target_id or "")
        and "/postwrite" in str(t.get("url") or "")
    ]
    if not stale:
        return 0

    closed = 0
    for t in stale:
        t_ws = t.get("webSocketDebuggerUrl")
        if t_ws:
            try:
                async with websockets.connect(t_ws, open_timeout=2.5, close_timeout=1.5, proxy=None) as ws:
                    await ws.send(json.dumps({"id": 1, "method": "Page.handleJavaScriptDialog", "params": {"accept": True}}))
                    try:
                        await asyncio.wait_for(ws.recv(), timeout=1.0)
                    except Exception:
                        pass
            except Exception:
                pass
    try:
        async with websockets.connect(b_ws, open_timeout=3.0, close_timeout=1.5, proxy=None) as bws:
            for idx, t in enumerate(stale, start=1):
                tid = str(t.get("id") or "")
                if not tid:
                    continue
                await bws.send(json.dumps({"id": idx, "method": "Target.closeTarget", "params": {"targetId": tid}}))
                try:
                    await asyncio.wait_for(bws.recv(), timeout=2.0)
                    closed += 1
                except Exception:
                    pass
    except Exception:
        pass
    return closed


async def _naver_cdp_publish_async(
    parsed: Dict[str, Any],
    blog_id: str,
    tags: List[str],
    auto_publish: bool,
    is_private: bool,
    cdp_port: int,
) -> Dict[str, Any]:
    target = open_fresh_page_target(cdp_port, "about:blank")
    if not target:
        raise RuntimeError(f"활성 브라우저 페이지가 없습니다 (port={cdp_port}).")
    await _cleanup_stale_postwrite_tabs(cdp_port, keep_target_id=str(target.get("id") or ""))

    ws_url = str(target["webSocketDebuggerUrl"])
    write_url = f"https://blog.naver.com/{blog_id}/postwrite"

    async with _CdpSession(ws_url) as cdp:
        try:
            await cdp.call("Page.handleJavaScriptDialog", {"accept": True}, timeout=1.5)
        except Exception:
            pass
        await cdp.call("Page.enable")
        await cdp.call("Runtime.enable")
        await cdp.call("DOM.enable")
        await cdp.eval_in_ctx(None, "try { window.onbeforeunload = null; } catch (_) {}")
        await cdp.call("Page.navigate", {"url": write_url})

        # Wait for either login/CAPTCHA gate OR SmartEditor ONE title element
        editor_ctx_id: Optional[int] = None
        deadline = time.time() + 28.0
        while time.time() < deadline:
            await cdp.drain_events(0.45)
            for ev in list(cdp.events):
                if ev.get("method") == "Page.javascriptDialogOpening":
                    cdp.events.remove(ev)
                    try:
                        await cdp.call("Page.handleJavaScriptDialog", {"accept": True})
                    except Exception:
                        pass
            href = await cdp.eval_in_ctx(None, "window.location.href") or ""
            body_head = await cdp.eval_in_ctx(None, "(document.body && document.body.innerText || '').slice(0, 600)") or ""
            if "nid.naver.com" in href or any(
                kw in body_head for kw in ("자동입력 방지", "보안문자", "2단계 인증", "일회용 인증")
            ):
                return {
                    "ok": False,
                    "needs_human": True,
                    "reason": "네이버 로그인 또는 보안 인증(2단계 인증/CAPTCHA)이 필요합니다. 열린 전용 브라우저(웨일) 창에서 직접 로그인 완료 후 다시 실행해 주세요.",
                    "current_url": href,
                    "cdp_port": cdp_port,
                }

            for ctx in reversed(list(cdp.contexts)):
                cid = ctx.get("id")
                has_ed = await cdp.eval_in_ctx(
                    cid,
                    "Boolean(document.querySelector('.se-documentTitle, .se-section-documentTitle'))",
                )
                if has_ed:
                    editor_ctx_id = cid
                    break
            if editor_ctx_id is not None:
                break
            await asyncio.sleep(0.5)

        if editor_ctx_id is None:
            raise RuntimeError("스마트에디터 ONE 로딩을 감지하지 못했습니다 (blog_id 또는 로그인 상태를 확인하세요).")

        await cdp.call("Page.bringToFront")
        await asyncio.sleep(1.2)
        await cdp.drain_events(0.25)
        await cdp.handle_js_dialogs(accept=True)
        await _inspect_and_handle_dom_popups(cdp, editor_ctx_id, dismiss_known=True)
        await asyncio.sleep(0.8)
        await _inspect_and_handle_dom_popups(cdp, editor_ctx_id, dismiss_known=True)

        # 1) Focus Title, insert text, and verify title actually landed in DOM
        title_inserted = False
        title_check_prefix = parsed["title"][: min(6, len(parsed["title"]))].strip()
        for _attempt in range(3):
            await cdp.call("Page.bringToFront")
            await cdp.eval_in_ctx(editor_ctx_id, "window.scrollTo(0, 0)")
            await asyncio.sleep(0.15)
            title_pt = await cdp.eval_in_ctx(
                editor_ctx_id,
                _rect_center_js(".se-documentTitle .se-text-paragraph, .se-section-documentTitle .se-text-paragraph, .se-section-documentTitle"),
            )
            if not isinstance(title_pt, dict):
                raise RuntimeError("스마트에디터 제목 영역 좌표를 찾지 못했습니다.")
            await cdp.click_point(title_pt["x"], title_pt["y"])
            await asyncio.sleep(0.25)
            await cdp.call("Input.insertText", {"text": parsed["title"]})
            await asyncio.sleep(0.35)
            cur_title = await cdp.eval_in_ctx(
                editor_ctx_id,
                "(() => { const el = document.querySelector('.se-documentTitle .se-text-paragraph, .se-section-documentTitle .se-text-paragraph, .se-section-documentTitle'); return el ? (el.innerText || '') : ''; })()",
            ) or ""
            if title_check_prefix and title_check_prefix in cur_title:
                title_inserted = True
                break
        if not title_inserted:
            raise RuntimeError("스마트에디터 제목 입력 검증에 실패했습니다 (제목이 에디터에 반영되지 않음).")

        # 2) Focus initial body paragraph
        body_pt = await cdp.eval_in_ctx(
            editor_ctx_id,
            _rect_center_js(".se-component.se-text:not(.se-documentTitle) .se-text-paragraph, .se-section-text:not(.se-section-documentTitle) .se-text-paragraph"),
        )
        if isinstance(body_pt, dict):
            await cdp.click_point(body_pt["x"], body_pt["y"])
        else:
            await cdp.press_enter()
        await asyncio.sleep(0.3)

        # 3) Write sequential blocks (headings, paragraphs, local images)
        uploaded_images_count = 0
        for blk in parsed["blocks"]:
            btype = blk["type"]
            if btype == "heading":
                await cdp.toggle_bold()
                await cdp.call("Input.insertText", {"text": blk["text"]})
                await cdp.toggle_bold()
                await cdp.press_enter()
                await cdp.press_enter()
                await asyncio.sleep(0.08)
            elif btype == "paragraph":
                await cdp.call("Input.insertText", {"text": blk["text"]})
                await cdp.press_enter()
                await cdp.press_enter()
                await asyncio.sleep(0.06)
            elif btype == "hr":
                await cdp.call("Input.insertText", {"text": "──────────"})
                await cdp.press_enter()
                await cdp.press_enter()
            elif btype == "image":
                img_path = Path(blk.get("resolved_path") or "")
                if not img_path.is_file():
                    continue
                before_cnt = int(
                    await cdp.eval_in_ctx(
                        editor_ctx_id,
                        "document.querySelectorAll('.se-section-image, .se-image-resource').length",
                    )
                    or 0
                )
                img_btn = await cdp.eval_in_ctx(
                    editor_ctx_id,
                    _rect_center_js("button[data-name='image'], .se-image-toolbar-button button, .se-image-toolbar-button"),
                )
                if not isinstance(img_btn, dict):
                    raise RuntimeError("스마트에디터 사진 업로드 툴바 버튼을 찾지 못했습니다.")

                cdp.events = [e for e in cdp.events if e.get("method") != "Page.fileChooserOpened"]
                await cdp.call("Page.setInterceptFileChooserDialog", {"enabled": True})
                try:
                    await cdp.click_point(img_btn["x"], img_btn["y"])
                    fc_params = await cdp.wait_for_event("Page.fileChooserOpened", timeout=8.0)
                    backend_node_id = fc_params.get("backendNodeId")
                    if not backend_node_id:
                        raise RuntimeError("파일 선택기 backendNodeId를 받지 못했습니다.")
                    await cdp.call(
                        "DOM.setFileInputFiles",
                        {"files": [str(img_path)], "backendNodeId": int(backend_node_id)},
                    )
                finally:
                    await cdp.call("Page.setInterceptFileChooserDialog", {"enabled": False})

                wait_img_dl = time.time() + 18.0
                while time.time() < wait_img_dl:
                    cur_cnt = int(
                        await cdp.eval_in_ctx(
                            editor_ctx_id,
                            "document.querySelectorAll('.se-section-image, .se-image-resource').length",
                        )
                        or 0
                    )
                    if cur_cnt > before_cnt:
                        uploaded_images_count += 1
                        break
                    await asyncio.sleep(0.4)
                await asyncio.sleep(0.3)
                await cdp.press_enter()

        # 4) Always save draft first ('저장')
        save_pt = await cdp.eval_in_ctx(
            editor_ctx_id,
            """(() => {
                const btns = Array.from(document.querySelectorAll('button'));
                const target = btns.find(b => (b.className || '').includes('save') || (b.innerText || '').trim().startsWith('저장'));
                if (!target) return null;
                const r = target.getBoundingClientRect();
                let ox = 0, oy = 0;
                if (window.frameElement) { const fr = window.frameElement.getBoundingClientRect(); ox = fr.left; oy = fr.top; }
                return { x: ox + r.left + r.width / 2, y: oy + r.top + r.height / 2 };
            })()""",
        )
        saved_draft = False
        if isinstance(save_pt, dict):
            await cdp.click_point(save_pt["x"], save_pt["y"])
            saved_draft = True
            await asyncio.sleep(1.6)
            await cdp.drain_events(0.25)
            await cdp.handle_js_dialogs(accept=True)
            await _inspect_and_handle_dom_popups(cdp, editor_ctx_id, dismiss_known=True)

        cur_url = await cdp.eval_in_ctx(None, "window.location.href") or write_url

        if not auto_publish:
            return {
                "ok": True,
                "status": "DRAFT",
                "saved_draft": saved_draft,
                "auto_publish": False,
                "blog_id": blog_id,
                "title": parsed["title"],
                "images_uploaded": uploaded_images_count,
                "post_url": cur_url,
                "alerts_seen": cdp.alerts_seen,
                "popups_seen": cdp.popups_seen,
                "message": "네이버 블로그 임시저장 완료. 열린 브라우저에서 검토 후 발행하거나 --publish 옵션을 사용하세요.",
            }

        # 5) Optional Auto Publish (--publish)
        pub_open_pt = await cdp.eval_in_ctx(
            editor_ctx_id,
            """(() => {
                let target = document.querySelector("button.publish_btn__v_kS9, button[data-click-area='tpb.publish']");
                if (!target) {
                    const btns = Array.from(document.querySelectorAll('button'));
                    target = btns.find(b => (b.innerText || '').trim() === '발행' && !(b.className || '').includes('confirm'));
                }
                if (!target) return null;
                const r = target.getBoundingClientRect();
                let ox = 0, oy = 0;
                if (window.frameElement) { const fr = window.frameElement.getBoundingClientRect(); ox = fr.left; oy = fr.top; }
                return { x: ox + r.left + r.width / 2, y: oy + r.top + r.height / 2 };
            })()""",
        )
        if not isinstance(pub_open_pt, dict):
            raise RuntimeError("상단 '발행' 버튼을 찾지 못했습니다.")
        await cdp.click_point(pub_open_pt["x"], pub_open_pt["y"])
        await asyncio.sleep(1.2)
        await cdp.drain_events(0.25)
        await cdp.handle_js_dialogs(accept=True)
        await _inspect_and_handle_dom_popups(cdp, editor_ctx_id, dismiss_known=True)

        if tags:
            tag_pt = await cdp.eval_in_ctx(
                editor_ctx_id,
                _rect_center_js("input[placeholder*='태그'], input[id*='tag']"),
            )
            if isinstance(tag_pt, dict):
                await cdp.click_point(tag_pt["x"], tag_pt["y"])
                for tg in tags[:15]:
                    await cdp.call("Input.insertText", {"text": tg})
                    await cdp.press_enter()
                    await asyncio.sleep(0.15)

        if is_private:
            priv_pt = await cdp.eval_in_ctx(
                editor_ctx_id,
                """(() => {
                    const labels = Array.from(document.querySelectorAll('label, span'));
                    const target = labels.find(el => (el.innerText || '').trim() === '비공개');
                    if (!target) return null;
                    const r = target.getBoundingClientRect();
                    let ox = 0, oy = 0;
                    if (window.frameElement) { const fr = window.frameElement.getBoundingClientRect(); ox = fr.left; oy = fr.top; }
                    return { x: ox + r.left + r.width / 2, y: oy + r.top + r.height / 2 };
                })()""",
            )
            if isinstance(priv_pt, dict):
                await cdp.click_point(priv_pt["x"], priv_pt["y"])
                await asyncio.sleep(0.3)

        confirm_pt = await cdp.eval_in_ctx(
            editor_ctx_id,
            """(() => {
                let target = document.querySelector("button[data-testid='seOnePublishBtn'], button[class*='confirm_btn']");
                if (!target) {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const cands = btns.filter(b => {
                        const t = (b.innerText || '').trim();
                        const r = b.getBoundingClientRect();
                        return t === '발행' && r.width > 0 && r.height > 0 && r.top > 120;
                    });
                    target = cands[cands.length - 1];
                }
                if (!target) return null;
                const r = target.getBoundingClientRect();
                let ox = 0, oy = 0;
                if (window.frameElement) { const fr = window.frameElement.getBoundingClientRect(); ox = fr.left; oy = fr.top; }
                return { x: ox + r.left + r.width / 2, y: oy + r.top + r.height / 2 };
            })()""",
        )
        if not isinstance(confirm_pt, dict):
            raise RuntimeError("발행 레이어 최종 '발행' 확인 버튼을 찾지 못했습니다 (임시저장은 완료됨).")
        await cdp.click_point(confirm_pt["x"], confirm_pt["y"])
        await asyncio.sleep(1.5)
        await cdp.drain_events(0.25)
        await cdp.handle_js_dialogs(accept=True)
        await _inspect_and_handle_dom_popups(cdp, editor_ctx_id, dismiss_known=True)

        final_url = cur_url
        pub_dl = time.time() + 20.0
        while time.time() < pub_dl:
            await cdp.drain_events(0.15)
            await cdp.handle_js_dialogs(accept=True)
            now_url = await cdp.eval_in_ctx(None, "window.location.href") or ""
            if now_url and "/postwrite" not in now_url:
                final_url = now_url
                break
            await asyncio.sleep(0.5)

        if "/postwrite" in (final_url or ""):
            await _inspect_and_handle_dom_popups(cdp, editor_ctx_id, dismiss_known=False)
            vis_btns = await cdp.eval_in_ctx(
                editor_ctx_id,
                """(() => Array.from(document.querySelectorAll('button')).map(b => {
                    const r = b.getBoundingClientRect();
                    return {
                        text: (b.innerText || '').trim().slice(0, 40),
                        cls: (b.className || '').slice(0, 60),
                        top: Math.round(r.top),
                        vis: r.width > 0 && r.height > 0,
                    };
                }).filter(x => x.vis && x.text && (
                    x.text.includes('발행') || x.text.includes('확인') || x.text.includes('취소') || x.text.includes('저장')
                )).slice(0, 15))()""",
            )
            return {
                "ok": False,
                "status": "DRAFT",
                "saved_draft": saved_draft,
                "auto_publish": True,
                "is_private": bool(is_private),
                "blog_id": blog_id,
                "title": parsed["title"],
                "tags": tags,
                "images_uploaded": uploaded_images_count,
                "post_url": final_url,
                "alerts_seen": cdp.alerts_seen,
                "popups_seen": cdp.popups_seen,
                "visible_buttons": vis_btns or [],
                "error": "최종 발행 후 게시물 페이지로 이동하지 않았습니다. 감지된 알림/팝업 메시지를 확인해 주세요.",
            }

        return {
            "ok": True,
            "status": "PRIVATE" if is_private else "LIVE",
            "saved_draft": saved_draft,
            "auto_publish": True,
            "is_private": bool(is_private),
            "blog_id": blog_id,
            "title": parsed["title"],
            "tags": tags,
            "images_uploaded": uploaded_images_count,
            "post_url": final_url,
            "alerts_seen": cdp.alerts_seen,
            "popups_seen": cdp.popups_seen,
            "message": "네이버 블로그 자동 발행 완료.",
        }


def post_markdown_to_naver(
    md_path: Path | str,
    blog_id: Optional[str] = None,
    tags: Optional[List[str]] = None,
    auto_publish: bool = False,
    is_private: bool = False,
    optimize_images: bool = True,
    max_image_width: int = 1600,
    dry_run: bool = False,
    cdp_port: Optional[int] = None,
) -> Dict[str, Any]:
    cfg = load_naver_config()
    bid = str(blog_id or cfg.get("blog_id") or "").strip()
    port = int(cdp_port or cfg.get("cdp_port") or DEFAULT_NAVER_CDP_PORT)
    tag_list = tags if tags is not None else (cfg.get("default_tags") or [])

    parsed = parse_markdown_for_naver(
        md_path,
        optimize_images=optimize_images,
        max_image_width=max_image_width,
    )

    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "blog_id": bid or "(미설정 — configure 필요)",
            "cdp_port": port,
            "mode": "publish" if auto_publish else "draft",
            "auto_publish": bool(auto_publish),
            "is_private": bool(is_private),
            "title": parsed["title"],
            "tags": tag_list,
            "blocks_count": len(parsed["blocks"]),
            "images": parsed["images"],
            "plan": [
                "1. 전용 Chrome/Edge CDP 세션 연결 및 blog.naver.com/{blog_id}/postwrite 진입",
                "2. 로그인/CAPTCHA 감지 시 우회 없이 즉시 사람 확인 인계(needs_human=true)",
                "3. 제목 및 본문 블록(소제목·문단·경량화 로컬 이미지 직접 첨부) 순차 입력",
                "4. '저장' 버튼 클릭으로 임시저장(DRAFT) 완료",
                "5. (--publish 옵션 활성 시) 발행 레이어 열기 → 태그 입력 → 최종 '발행' 클릭"
                if auto_publish
                else "5. (기본 모드) 임시저장 후 정지 — 브라우저에서 검토 후 수동 발행 또는 --publish 옵션 사용",
            ],
        }

    if not bid:
        raise ValueError("네이버 blog_id가 설정되지 않았습니다. `configure --blog-id <네이버ID>`를 먼저 실행하세요.")

    if not probe_cdp_ready(port, timeout_sec=0.5):
        launch_res = launch_naver_browser(
            blog_id=bid,
            open_login=False,
            cdp_port=port,
            browser_type=cfg.get("browser_type"),
            browser_exe=cfg.get("browser_exe") or None,
        )
        if not launch_res.get("ok"):
            return launch_res

    return asyncio.run(
        _naver_cdp_publish_async(
            parsed=parsed,
            blog_id=bid,
            tags=list(tag_list),
            auto_publish=bool(auto_publish),
            is_private=bool(is_private),
            cdp_port=port,
        )
    )
