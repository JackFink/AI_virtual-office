"""
Google Blogger API v3 Client + Google Drive Image Uploader (Pure Python Stdlib)
- OAuth 2.0 PKCE authentication using config/cli/blogger_oauth_client.json (or gdrive_oauth_client.json fallback)
- Scopes: blogger + drive.file (+ openid email profile)
- Blogger API v3: blogs list, posts list/get/create(insert)/update/patch/publish/revert/delete
- Markdown -> Blogger HTML conversion with SHA-256 deduplicated Drive image upload
"""
from __future__ import annotations

import base64
import hashlib
import html as _html
import json
import mimetypes
import re
import secrets
import threading
import time
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import Request, urlopen

from backend.config_paths import (
    BLOGGER_OAUTH_CLIENT_FILE,
    BLOGGER_TOKEN_FILE,
    GDRIVE_OAUTH_CLIENT_FILE,
)
from backend.image_optimizer import optimize_image_for_blog

BLOGGER_API_BASE = "https://www.googleapis.com/blogger/v3"
DRIVE_API_BASE = "https://www.googleapis.com/drive/v3"
DRIVE_UPLOAD_BASE = "https://www.googleapis.com/upload/drive/v3"
OAUTH_AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
OAUTH_TOKEN_URL = "https://oauth2.googleapis.com/token"
USERINFO_URL = "https://www.googleapis.com/oauth2/v3/userinfo"
BLOGGER_SCOPES = (
    "openid email profile "
    "https://www.googleapis.com/auth/blogger "
    "https://www.googleapis.com/auth/drive.file"
)

_LOCK = threading.Lock()
_PENDING_OAUTH: Dict[str, Dict[str, Any]] = {}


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


def _extract_client_block(raw: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    block = raw.get("installed") or raw.get("web") or raw
    if not isinstance(block, dict):
        return None
    cid = str(block.get("client_id") or "").strip()
    csec = str(block.get("client_secret") or "").strip()
    if not cid or "YOUR_GOOGLE_OAUTH_CLIENT_ID" in cid:
        return None
    return {
        "client_id": cid,
        "client_secret": csec,
        "auth_uri": str(block.get("auth_uri") or OAUTH_AUTH_URL),
        "token_uri": str(block.get("token_uri") or OAUTH_TOKEN_URL),
        "redirect_uris": list(block.get("redirect_uris") or []),
    }


def load_blogger_oauth_client() -> Optional[Dict[str, Any]]:
    for path in (BLOGGER_OAUTH_CLIENT_FILE, GDRIVE_OAUTH_CLIENT_FILE):
        raw = _read_json_safe(path)
        if raw:
            extracted = _extract_client_block(raw)
            if extracted:
                extracted["source_file"] = str(path)
                return extracted
    return None


def save_blogger_oauth_client_json(raw_json_str: str) -> Dict[str, Any]:
    try:
        parsed = json.loads(raw_json_str)
    except Exception as exc:
        raise ValueError(f"유효한 JSON 형식이 아닙니다: {exc}") from exc
    if not isinstance(parsed, dict):
        raise ValueError("Google OAuth client_secret JSON 객체가 필요합니다.")
    block = parsed.get("installed") or parsed.get("web") or parsed
    cid = str((block or {}).get("client_id") or "").strip()
    csec = str((block or {}).get("client_secret") or "").strip()
    if not cid or not csec:
        raise ValueError("JSON 안에 'client_id'와 'client_secret' 항목이 포함되어 있어야 합니다.")
    _write_json_atomic(BLOGGER_OAUTH_CLIENT_FILE, parsed)
    return {
        "ok": True,
        "client_id_preview": cid[:18] + "...",
        "saved_path": str(BLOGGER_OAUTH_CLIENT_FILE),
    }


def build_blogger_authorize_url(redirect_uri: str) -> str:
    client = load_blogger_oauth_client()
    if not client:
        raise ValueError(
            "Blogger OAuth 클라이언트 설정(config/cli/blogger_oauth_client.json)이 등록되지 않았습니다."
        )
    verifier_bytes = secrets.token_bytes(32)
    code_verifier = base64.urlsafe_b64encode(verifier_bytes).decode("ascii").rstrip("=")
    digest = hashlib.sha256(code_verifier.encode("ascii")).digest()
    code_challenge = base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")
    state = secrets.token_urlsafe(24)

    with _LOCK:
        now = time.time()
        for old_state in [k for k, v in _PENDING_OAUTH.items() if now - float(v.get("created_at") or 0) > 900]:
            _PENDING_OAUTH.pop(old_state, None)
        _PENDING_OAUTH[state] = {
            "code_verifier": code_verifier,
            "redirect_uri": redirect_uri,
            "created_at": now,
        }

    params = {
        "client_id": client["client_id"],
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": BLOGGER_SCOPES,
        "access_type": "offline",
        "include_granted_scopes": "true",
        "prompt": "consent",
        "state": state,
        "code_challenge": code_challenge,
        "code_challenge_method": "S256",
    }
    return f"{client['auth_uri']}?{urlencode(params)}"


def _fetch_oauth_userinfo(access_token: str) -> Tuple[Optional[str], Optional[str]]:
    req = Request(
        USERINFO_URL,
        headers={"Authorization": f"Bearer {access_token}", "Accept": "application/json"},
    )
    try:
        with urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("email"), data.get("name")
    except Exception:
        return None, None


def exchange_blogger_oauth_code(
    code: str,
    state: str,
    fallback_redirect_uri: str,
) -> Dict[str, Any]:
    client = load_blogger_oauth_client()
    if not client:
        raise ValueError("Blogger OAuth 클라이언트 설정(blogger_oauth_client.json)을 찾을 수 없습니다.")
    with _LOCK:
        pending = _PENDING_OAUTH.pop(state, None)
    if not pending:
        raise ValueError("OAuth 인증 세션(state)이 만료되었거나 유효하지 않습니다. 다시 시도해 주세요.")

    form_data = urlencode(
        {
            "client_id": client["client_id"],
            "client_secret": client["client_secret"],
            "code": code,
            "code_verifier": pending["code_verifier"],
            "grant_type": "authorization_code",
            "redirect_uri": pending.get("redirect_uri") or fallback_redirect_uri,
        }
    ).encode("utf-8")
    req = Request(
        client["token_uri"],
        data=form_data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urlopen(req, timeout=12) as resp:
            tok_data = json.loads(resp.read().decode("utf-8"))
    except HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        raise ValueError(f"토큰 교환 실패 ({exc.code}): {err_body[:300]}") from exc

    access_tok = str(tok_data.get("access_token") or "").strip()
    if not access_tok:
        raise ValueError("액세스 토큰을 발급받지 못했습니다.")

    email, display_name = _fetch_oauth_userinfo(access_tok)
    old_tok = _read_json_safe(BLOGGER_TOKEN_FILE) or {}

    saved_payload = {
        "access_token": access_tok,
        "refresh_token": tok_data.get("refresh_token") or old_tok.get("refresh_token"),
        "expires_at": time.time() + float(tok_data.get("expires_in", 3500)),
        "scope": tok_data.get("scope", BLOGGER_SCOPES),
        "email": email or old_tok.get("email"),
        "display_name": display_name or old_tok.get("display_name"),
        "default_blog_id": old_tok.get("default_blog_id", ""),
        "drive_folder_id": old_tok.get("drive_folder_id", ""),
        "updated_at": _utc_now_iso(),
    }
    _write_json_atomic(BLOGGER_TOKEN_FILE, saved_payload)
    return saved_payload


def run_local_loopback_oauth(
    port: int = 8765,
    open_browser: bool = True,
    timeout_s: float = 180.0,
) -> Dict[str, Any]:
    """Starts a temporary local HTTP callback server for CLI OAuth 2.0 PKCE login."""
    redirect_uri = f"http://127.0.0.1:{port}/callback"
    auth_url = build_blogger_authorize_url(redirect_uri)

    result_box: Dict[str, Any] = {}
    done_event = threading.Event()

    class _CallbackHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            if parsed.path != "/callback":
                self.send_response(404)
                self.end_headers()
                return
            qs = parse_qs(parsed.query)
            err = (qs.get("error") or [""])[0]
            code = (qs.get("code") or [""])[0]
            state = (qs.get("state") or [""])[0]
            if err or not code:
                result_box["error"] = err or "인증 코드가 전달되지 않았습니다."
                ok = False
                msg = f"Blogger 인증 실패: {result_box['error']}"
            else:
                try:
                    tok = exchange_blogger_oauth_code(code, state, redirect_uri)
                    result_box["token"] = tok
                    ok = True
                    msg = f"Blogger 인증이 완료되었습니다 ({tok.get('email') or '계정 연결됨'}). 이 창을 닫으셔도 됩니다."
                except Exception as exc:
                    result_box["error"] = str(exc)
                    ok = False
                    msg = f"토큰 발급 오류: {exc}"

            html_doc = (
                "<!doctype html><html lang='ko'><head><meta charset='utf-8'>"
                "<title>Blogger OAuth 인증</title></head>"
                "<body style='font-family:sans-serif;text-align:center;padding:48px;'>"
                f"<h2>{'연결 완료' if ok else '연결 실패'}</h2>"
                f"<p>{_html.escape(msg)}</p></body></html>"
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html_doc)))
            self.end_headers()
            self.wfile.write(html_doc)
            done_event.set()

        def log_message(self, fmt: str, *args: Any) -> None:
            return

    server = HTTPServer(("127.0.0.1", port), _CallbackHandler)
    server.timeout = 1.0

    def _serve() -> None:
        deadline = time.time() + timeout_s
        while not done_event.is_set() and time.time() < deadline:
            server.handle_request()
        server.server_close()

    thread = threading.Thread(target=_serve, daemon=True)
    thread.start()

    if open_browser:
        webbrowser.open(auth_url)

    print(f"[Blogger OAuth] 브라우저에서 로그인해 주세요. 열리지 않으면 아래 URL을 직접 여세요:\n{auth_url}")
    if not done_event.wait(timeout=timeout_s):
        raise TimeoutError(f"OAuth 인증 대기 시간이 초과되었습니다 ({int(timeout_s)}초).")
    if result_box.get("error"):
        raise ValueError(result_box["error"])
    return result_box["token"]


def get_valid_access_token(force_refresh: bool = False) -> str:
    with _LOCK:
        tok = _read_json_safe(BLOGGER_TOKEN_FILE)
        if not tok:
            raise ValueError("Blogger OAuth 토큰이 없습니다. 먼저 인증을 진행해 주세요.")

        access_tok = str(tok.get("access_token") or "").strip()
        expires_at = float(tok.get("expires_at") or 0.0)
        if not force_refresh and access_tok and time.time() < (expires_at - 60.0):
            return access_tok

        refresh_tok = str(tok.get("refresh_token") or "").strip()
        client = load_blogger_oauth_client()
        if not refresh_tok or not client:
            raise ValueError("토큰이 만료되었고 refresh_token 또는 OAuth 클라이언트 설정이 없습니다. 재인증해 주세요.")

        form_data = urlencode(
            {
                "client_id": client["client_id"],
                "client_secret": client["client_secret"],
                "refresh_token": refresh_tok,
                "grant_type": "refresh_token",
            }
        ).encode("utf-8")
        req = Request(
            client["token_uri"],
            data=form_data,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method="POST",
        )
        try:
            with urlopen(req, timeout=12) as resp:
                refreshed = json.loads(resp.read().decode("utf-8"))
        except HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="replace")
            raise ValueError(f"Blogger 토큰 갱신 실패 ({exc.code}): {err_body[:300]}") from exc

        new_access = str(refreshed.get("access_token") or "").strip()
        if not new_access:
            raise ValueError("갱신된 액세스 토큰을 받지 못했습니다.")

        tok["access_token"] = new_access
        tok["expires_at"] = time.time() + float(refreshed.get("expires_in", 3500))
        tok["updated_at"] = _utc_now_iso()
        _write_json_atomic(BLOGGER_TOKEN_FILE, tok)
        return new_access


def get_blogger_status() -> Dict[str, Any]:
    client = load_blogger_oauth_client()
    tok = _read_json_safe(BLOGGER_TOKEN_FILE) or {}
    scope_str = str(tok.get("scope") or "")
    has_access = bool(str(tok.get("access_token") or "").strip())
    has_refresh = bool(str(tok.get("refresh_token") or "").strip())
    connected = has_access or has_refresh
    return {
        "ok": True,
        "has_client": client is not None,
        "client_source": client.get("source_file") if client else "",
        "client_id_preview": (client["client_id"][:18] + "...") if client else "",
        "connected": connected,
        "email": tok.get("email") or "",
        "display_name": tok.get("display_name") or "",
        "default_blog_id": tok.get("default_blog_id") or "",
        "drive_folder_id": tok.get("drive_folder_id") or "",
        "has_blogger_scope": "auth/blogger" in scope_str if scope_str else connected,
        "has_drive_scope": ("auth/drive.file" in scope_str or "auth/drive" in scope_str) if scope_str else False,
        "token_expires_at": tok.get("expires_at") or 0,
        "updated_at": tok.get("updated_at") or "",
    }


def _update_token_meta(**updates: Any) -> Dict[str, Any]:
    with _LOCK:
        tok = _read_json_safe(BLOGGER_TOKEN_FILE)
        if not tok:
            raise ValueError("먼저 Blogger OAuth 인증을 완료해 주세요.")
        tok.update(updates)
        tok["updated_at"] = _utc_now_iso()
        _write_json_atomic(BLOGGER_TOKEN_FILE, tok)
        return tok


def set_default_blog_id(blog_id: str) -> Dict[str, Any]:
    cleaned = str(blog_id or "").strip()
    if not cleaned:
        raise ValueError("blog_id 값이 비어 있습니다.")
    tok = _update_token_meta(default_blog_id=cleaned)
    return {"ok": True, "default_blog_id": tok["default_blog_id"]}


def disconnect_blogger() -> Dict[str, Any]:
    with _LOCK:
        existed = BLOGGER_TOKEN_FILE.exists()
        if existed:
            BLOGGER_TOKEN_FILE.unlink()
    return {"ok": True, "disconnected": existed}


def _api_request(
    method: str,
    url: str,
    json_body: Optional[Dict[str, Any]] = None,
    raw_body: Optional[bytes] = None,
    headers: Optional[Dict[str, str]] = None,
    timeout: float = 20.0,
) -> Any:
    token = get_valid_access_token()
    req_headers: Dict[str, str] = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
    }
    data_bytes = raw_body
    if json_body is not None:
        data_bytes = json.dumps(json_body, ensure_ascii=False).encode("utf-8")
        req_headers["Content-Type"] = "application/json; charset=utf-8"
    if headers:
        req_headers.update(headers)

    def _do_call(tok_val: str) -> Any:
        hdrs = dict(req_headers)
        hdrs["Authorization"] = f"Bearer {tok_val}"
        req = Request(url, data=data_bytes, headers=hdrs, method=method.upper())
        with urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            if not raw:
                return {"ok": True, "status": resp.status}
            return json.loads(raw.decode("utf-8"))

    try:
        return _do_call(token)
    except HTTPError as exc:
        if exc.code == 401:
            try:
                refreshed = get_valid_access_token(force_refresh=True)
                return _do_call(refreshed)
            except Exception:
                pass
        err_body = exc.read().decode("utf-8", errors="replace")
        raise ValueError(f"Google API 오류 ({exc.code} {method} {url}): {err_body[:400]}") from exc
    except URLError as exc:
        raise ValueError(f"네트워크 오류 ({method} {url}): {exc.reason}") from exc


# ---------------------------------------------------------------------------
# Blogger API v3 CRUD & Publishing
# ---------------------------------------------------------------------------

def list_blogs() -> List[Dict[str, Any]]:
    res = _api_request("GET", f"{BLOGGER_API_BASE}/users/self/blogs")
    return list((res or {}).get("items") or [])


def _resolve_blog_id(blog_id: Optional[str]) -> str:
    explicit = str(blog_id or "").strip()
    if explicit:
        return explicit
    tok = _read_json_safe(BLOGGER_TOKEN_FILE) or {}
    saved = str(tok.get("default_blog_id") or "").strip()
    if saved:
        return saved
    blogs = list_blogs()
    if len(blogs) == 1 and blogs[0].get("id"):
        bid = str(blogs[0]["id"])
        set_default_blog_id(bid)
        return bid
    if not blogs:
        raise ValueError("연결된 계정에 Blogger 블로그가 없습니다.")
    raise ValueError(
        "기본 blog_id가 설정되지 않았습니다. `blogs` 명령으로 ID를 확인한 뒤 `--blog-id` 또는 `set-blog`로 지정하세요."
    )


def list_posts(
    blog_id: Optional[str] = None,
    status: str = "all",
    max_results: int = 20,
) -> List[Dict[str, Any]]:
    bid = _resolve_blog_id(blog_id)
    params: List[Tuple[str, Any]] = [("maxResults", max(1, min(int(max_results), 50)))]
    norm_status = (status or "all").lower().strip()
    if norm_status == "all":
        for st in ("live", "draft", "scheduled"):
            params.append(("status", st))
    elif norm_status in ("live", "draft", "scheduled"):
        params.append(("status", norm_status))
    url = f"{BLOGGER_API_BASE}/blogs/{urllib.parse.quote(bid)}/posts?{urlencode(params, doseq=True)}"
    res = _api_request("GET", url)
    return list((res or {}).get("items") or [])


def get_post(post_id: str, blog_id: Optional[str] = None) -> Dict[str, Any]:
    bid = _resolve_blog_id(blog_id)
    pid = str(post_id or "").strip()
    if not pid:
        raise ValueError("post_id가 필요합니다.")
    url = f"{BLOGGER_API_BASE}/blogs/{urllib.parse.quote(bid)}/posts/{urllib.parse.quote(pid)}"
    return _api_request("GET", url)


def create_post(
    title: str,
    content_html: str,
    labels: Optional[List[str]] = None,
    is_draft: bool = True,
    blog_id: Optional[str] = None,
) -> Dict[str, Any]:
    bid = _resolve_blog_id(blog_id)
    q = urlencode({"isDraft": "true" if is_draft else "false"})
    url = f"{BLOGGER_API_BASE}/blogs/{urllib.parse.quote(bid)}/posts?{q}"
    body: Dict[str, Any] = {
        "kind": "blogger#post",
        "title": title,
        "content": content_html,
    }
    if labels:
        body["labels"] = [str(lb).strip() for lb in labels if str(lb).strip()]
    return _api_request("POST", url, json_body=body)


def update_post(
    post_id: str,
    title: str,
    content_html: str,
    labels: Optional[List[str]] = None,
    blog_id: Optional[str] = None,
) -> Dict[str, Any]:
    bid = _resolve_blog_id(blog_id)
    pid = str(post_id or "").strip()
    if not pid:
        raise ValueError("수정할 post_id가 필요합니다.")
    url = f"{BLOGGER_API_BASE}/blogs/{urllib.parse.quote(bid)}/posts/{urllib.parse.quote(pid)}"
    body: Dict[str, Any] = {
        "kind": "blogger#post",
        "title": title,
        "content": content_html,
    }
    if labels is not None:
        body["labels"] = [str(lb).strip() for lb in labels if str(lb).strip()]
    return _api_request("PUT", url, json_body=body)


def patch_post(
    post_id: str,
    title: Optional[str] = None,
    content_html: Optional[str] = None,
    labels: Optional[List[str]] = None,
    blog_id: Optional[str] = None,
) -> Dict[str, Any]:
    bid = _resolve_blog_id(blog_id)
    pid = str(post_id or "").strip()
    if not pid:
        raise ValueError("부분 수정할 post_id가 필요합니다.")
    body: Dict[str, Any] = {}
    if title is not None:
        body["title"] = title
    if content_html is not None:
        body["content"] = content_html
    if labels is not None:
        body["labels"] = [str(lb).strip() for lb in labels if str(lb).strip()]
    if not body:
        raise ValueError("patch할 필드가 없습니다.")
    url = f"{BLOGGER_API_BASE}/blogs/{urllib.parse.quote(bid)}/posts/{urllib.parse.quote(pid)}"
    return _api_request("PATCH", url, json_body=body)


def publish_post(
    post_id: str,
    publish_date: Optional[str] = None,
    blog_id: Optional[str] = None,
) -> Dict[str, Any]:
    bid = _resolve_blog_id(blog_id)
    pid = str(post_id or "").strip()
    if not pid:
        raise ValueError("발행할 post_id가 필요합니다.")
    q = f"?{urlencode({'publishDate': publish_date})}" if publish_date else ""
    url = f"{BLOGGER_API_BASE}/blogs/{urllib.parse.quote(bid)}/posts/{urllib.parse.quote(pid)}/publish{q}"
    return _api_request("POST", url, raw_body=b"")


def revert_post(post_id: str, blog_id: Optional[str] = None) -> Dict[str, Any]:
    bid = _resolve_blog_id(blog_id)
    pid = str(post_id or "").strip()
    if not pid:
        raise ValueError("초안으로 되돌릴 post_id가 필요합니다.")
    url = f"{BLOGGER_API_BASE}/blogs/{urllib.parse.quote(bid)}/posts/{urllib.parse.quote(pid)}/revert"
    return _api_request("POST", url, raw_body=b"")


def delete_post(
    post_id: str,
    use_trash: bool = True,
    blog_id: Optional[str] = None,
) -> Dict[str, Any]:
    bid = _resolve_blog_id(blog_id)
    pid = str(post_id or "").strip()
    if not pid:
        raise ValueError("삭제할 post_id가 필요합니다.")
    q = urlencode({"useTrash": "true" if use_trash else "false"})
    url = f"{BLOGGER_API_BASE}/blogs/{urllib.parse.quote(bid)}/posts/{urllib.parse.quote(pid)}?{q}"
    return _api_request("DELETE", url)


# ---------------------------------------------------------------------------
# Google Drive Image Upload (drive.file scope)
# ---------------------------------------------------------------------------

def ensure_drive_image_folder(folder_name: str = "Blogger_Uploads") -> str:
    tok = _read_json_safe(BLOGGER_TOKEN_FILE) or {}
    saved_fid = str(tok.get("drive_folder_id") or "").strip()
    if saved_fid:
        try:
            meta = _api_request("GET", f"{DRIVE_API_BASE}/files/{urllib.parse.quote(saved_fid)}?fields=id,trashed")
            if meta and not meta.get("trashed"):
                return saved_fid
        except Exception:
            pass

    q_str = (
        f"name = '{folder_name}' and "
        "mimeType = 'application/vnd.google-apps.folder' and trashed = false"
    )
    search_url = f"{DRIVE_API_BASE}/files?{urlencode({'q': q_str, 'fields': 'files(id,name)', 'pageSize': 5})}"
    found = _api_request("GET", search_url)
    files = list((found or {}).get("files") or [])
    if files:
        fid = str(files[0]["id"])
        _update_token_meta(drive_folder_id=fid)
        return fid

    created = _api_request(
        "POST",
        f"{DRIVE_API_BASE}/files?fields=id,name",
        json_body={
            "name": folder_name,
            "mimeType": "application/vnd.google-apps.folder",
        },
    )
    fid = str(created["id"])
    _update_token_meta(drive_folder_id=fid)
    return fid


def upload_image_to_drive(image_path: Path, folder_id: Optional[str] = None) -> Dict[str, Any]:
    img_path = Path(image_path)
    if not img_path.is_file():
        raise FileNotFoundError(f"업로드할 이미지 파일이 없습니다: {img_path}")

    parent_id = folder_id or ensure_drive_image_folder()
    mime_type, _ = mimetypes.guess_type(str(img_path))
    if not mime_type or not mime_type.startswith("image/"):
        mime_type = "image/jpeg" if img_path.suffix.lower() in (".jpg", ".jpeg") else "image/png"

    metadata: Dict[str, Any] = {"name": img_path.name}
    if parent_id:
        metadata["parents"] = [parent_id]

    boundary = f"----BloggerUpload{secrets.token_hex(12)}"
    img_bytes = img_path.read_bytes()
    part_meta = (
        f"--{boundary}\r\n"
        "Content-Type: application/json; charset=UTF-8\r\n\r\n"
        f"{json.dumps(metadata, ensure_ascii=False)}\r\n"
    ).encode("utf-8")
    part_file_hdr = (
        f"--{boundary}\r\n"
        f"Content-Type: {mime_type}\r\n\r\n"
    ).encode("utf-8")
    part_end = f"\r\n--{boundary}--\r\n".encode("utf-8")
    multipart_body = part_meta + part_file_hdr + img_bytes + part_end

    upload_url = f"{DRIVE_UPLOAD_BASE}/files?uploadType=multipart&fields=id,name,webViewLink,webContentLink"
    uploaded = _api_request(
        "POST",
        upload_url,
        raw_body=multipart_body,
        headers={
            "Content-Type": f"multipart/related; boundary={boundary}",
            "Content-Length": str(len(multipart_body)),
        },
        timeout=60.0,
    )
    file_id = str(uploaded["id"])

    _api_request(
        "POST",
        f"{DRIVE_API_BASE}/files/{urllib.parse.quote(file_id)}/permissions",
        json_body={"role": "reader", "type": "anyone"},
    )
    return {
        "file_id": file_id,
        "name": img_path.name,
        "url": f"https://lh3.googleusercontent.com/d/{file_id}",
    }


# ---------------------------------------------------------------------------
# Markdown -> Blogger HTML & State Cache
# ---------------------------------------------------------------------------

def _format_inline(text: str) -> str:
    escaped = _html.escape(text, quote=False)
    code_tokens: List[str] = []

    def _stash_code(m: re.Match[str]) -> str:
        idx = len(code_tokens)
        code_tokens.append(
            f"<code style=\"background:#f1f5f9;padding:2px 6px;border-radius:4px;font-size:0.92em;\">{m.group(1)}</code>"
        )
        return f"\x00CODE{idx}\x00"

    escaped = re.sub(r"`([^`]+)`", _stash_code, escaped)

    def _replace_link(m: re.Match[str]) -> str:
        label = m.group(1)
        href = m.group(2).strip()
        if not re.match(r"^(?:https?://|mailto:|/)", href, re.IGNORECASE):
            return label
        safe_href = _html.escape(href, quote=True)
        return f"<a href=\"{safe_href}\" target=\"_blank\" rel=\"noopener noreferrer\">{label}</a>"

    escaped = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _replace_link, escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", escaped)

    for idx, code_html in enumerate(code_tokens):
        escaped = escaped.replace(f"\x00CODE{idx}\x00", code_html)
    return escaped


def markdown_to_blogger_html(
    md_text: str,
    base_dir: Optional[Path] = None,
    image_uploader: Optional[Callable[[Path], str]] = None,
    fallback_title: str = "제목 없음",
) -> Dict[str, Any]:
    lines = md_text.splitlines()
    title = ""
    title_consumed = False
    html_parts: List[str] = []
    images_info: List[Dict[str, str]] = []

    in_code = False
    code_lines: List[str] = []
    para_lines: List[str] = []
    list_items: List[str] = []
    list_tag: Optional[str] = None

    def _flush_para() -> None:
        if not para_lines:
            return
        joined = "<br />\n".join(_format_inline(ln) for ln in para_lines)
        html_parts.append(f"<p style=\"margin:0 0 14px;line-height:1.85;\">{joined}</p>")
        para_lines.clear()

    def _flush_list() -> None:
        nonlocal list_tag
        if not list_items or not list_tag:
            list_items.clear()
            list_tag = None
            return
        inner = "".join(f"<li>{_format_inline(it)}</li>" for it in list_items)
        html_parts.append(f"<{list_tag} style=\"margin:0 0 16px;padding-left:22px;line-height:1.8;\">{inner}</{list_tag}>")
        list_items.clear()
        list_tag = None

    for raw_line in lines:
        stripped = raw_line.strip()

        if stripped.startswith("```"):
            _flush_para()
            _flush_list()
            if not in_code:
                in_code = True
                code_lines.clear()
            else:
                code_body = _html.escape("\n".join(code_lines))
                html_parts.append(
                    f"<pre style=\"background:#0f172a;color:#e2e8f0;padding:14px;border-radius:8px;overflow:auto;\"><code>{code_body}</code></pre>"
                )
                in_code = False
                code_lines.clear()
            continue

        if in_code:
            code_lines.append(raw_line)
            continue

        if not stripped:
            _flush_para()
            _flush_list()
            continue

        h1_m = re.match(r"^#\s+(.+)$", stripped)
        if h1_m:
            _flush_para()
            _flush_list()
            if not title_consumed:
                title = h1_m.group(1).strip()
                title_consumed = True
            else:
                html_parts.append(f"<h2>{_format_inline(h1_m.group(1).strip())}</h2>")
            continue

        h2_m = re.match(r"^##\s+(.+)$", stripped)
        if h2_m:
            _flush_para()
            _flush_list()
            html_parts.append(
                f"<h2 style=\"margin:28px 0 12px;font-size:1.35em;font-weight:700;\">{_format_inline(h2_m.group(1).strip())}</h2>"
            )
            continue

        h3_m = re.match(r"^###\s+(.+)$", stripped)
        if h3_m:
            _flush_para()
            _flush_list()
            html_parts.append(
                f"<h3 style=\"margin:22px 0 10px;font-size:1.15em;font-weight:700;\">{_format_inline(h3_m.group(1).strip())}</h3>"
            )
            continue

        img_m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if img_m:
            _flush_para()
            _flush_list()
            alt_txt = img_m.group(1).strip()
            src_raw = img_m.group(2).strip()
            resolved_src = src_raw
            if not re.match(r"^https?://", src_raw, re.IGNORECASE) and base_dir is not None:
                cand_path = (base_dir / src_raw).resolve()
                if image_uploader is not None and cand_path.is_file():
                    resolved_src = image_uploader(cand_path)
            images_info.append({"alt": alt_txt, "original_src": src_raw, "resolved_src": resolved_src})
            safe_src = _html.escape(resolved_src, quote=True)
            safe_alt = _html.escape(alt_txt, quote=True)
            html_parts.append(
                f"<figure style=\"margin:18px 0;text-align:center;\">"
                f"<img src=\"{safe_src}\" alt=\"{safe_alt}\" style=\"max-width:100%;height:auto;border-radius:8px;\" />"
                f"</figure>"
            )
            continue

        if re.match(r"^(?:-{3,}|\*{3,}|_{3,})$", stripped):
            _flush_para()
            _flush_list()
            html_parts.append("<hr style=\"border:none;border-top:1px solid #cbd5e1;margin:22px 0;\" />")
            continue

        if stripped.startswith(">"):
            _flush_para()
            _flush_list()
            quote_txt = stripped.lstrip(">").strip()
            html_parts.append(
                f"<blockquote style=\"border-left:4px solid #64748b;padding:8px 14px;margin:14px 0;color:#475569;background:#f8fafc;\">{_format_inline(quote_txt)}</blockquote>"
            )
            continue

        ul_m = re.match(r"^[-*+]\s+(.+)$", stripped)
        if ul_m:
            _flush_para()
            if list_tag != "ul":
                _flush_list()
                list_tag = "ul"
            list_items.append(ul_m.group(1).strip())
            continue

        ol_m = re.match(r"^\d+[.)]\s+(.+)$", stripped)
        if ol_m:
            _flush_para()
            if list_tag != "ol":
                _flush_list()
                list_tag = "ol"
            list_items.append(ol_m.group(1).strip())
            continue

        _flush_list()
        para_lines.append(stripped)

    _flush_para()
    _flush_list()
    if in_code and code_lines:
        html_parts.append(f"<pre><code>{_html.escape(chr(10).join(code_lines))}</code></pre>")

    return {
        "title": title or fallback_title,
        "html": "\n".join(html_parts),
        "images": images_info,
    }


def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def publish_markdown_file(
    md_path: Path | str,
    blog_id: Optional[str] = None,
    post_id: Optional[str] = None,
    labels: Optional[List[str]] = None,
    is_draft: bool = True,
    upload_images: bool = True,
    mode: str = "create",
    optimize_images: bool = True,
    max_image_width: int = 1600,
) -> Dict[str, Any]:
    path = Path(md_path).resolve()
    if not path.is_file():
        raise FileNotFoundError(f"마크다운 파일을 찾을 수 없습니다: {path}")

    state_file = path.parent / ".blogger_state.json"
    all_state = _read_json_safe(state_file) or {}
    file_key = path.name
    entry = dict(all_state.get(file_key) or {}) if isinstance(all_state.get(file_key), dict) else {}
    img_cache: Dict[str, Dict[str, Any]] = dict(entry.get("uploaded_images") or {})

    bid = _resolve_blog_id(blog_id or entry.get("blog_id"))
    folder_id_box: Dict[str, str] = {}

    def _upload_with_dedup(local_img: Path) -> str:
        rel_key = local_img.name
        try:
            rel_key = local_img.relative_to(path.parent).as_posix()
        except ValueError:
            rel_key = str(local_img)
        digest = _file_sha256(local_img)
        cached = img_cache.get(rel_key)
        if cached and cached.get("sha256") == digest and cached.get("url"):
            return str(cached["url"])
        if "id" not in folder_id_box:
            folder_id_box["id"] = ensure_drive_image_folder()

        upload_target = local_img
        if optimize_images:
            opt_res = optimize_image_for_blog(
                local_img,
                max_width=max_image_width,
                cache_dir=path.parent / ".optimized_cache",
            )
            upload_target = Path(opt_res["path"])

        up_res = upload_image_to_drive(upload_target, folder_id=folder_id_box["id"])
        img_cache[rel_key] = {
            "sha256": digest,
            "file_id": up_res["file_id"],
            "url": up_res["url"],
            "uploaded_bytes": upload_target.stat().st_size,
        }
        return str(up_res["url"])

    md_text = path.read_text(encoding="utf-8")
    rendered = markdown_to_blogger_html(
        md_text,
        base_dir=path.parent,
        image_uploader=_upload_with_dedup if upload_images else None,
        fallback_title=path.stem,
    )

    norm_mode = (mode or "create").lower().strip()
    if norm_mode == "update":
        target_pid = str(post_id or entry.get("post_id") or "").strip()
        if not target_pid:
            raise ValueError("수정할 post_id가 없습니다. `--post-id`를 지정하거나 먼저 create로 글을 올리세요.")
        api_res = update_post(
            post_id=target_pid,
            title=rendered["title"],
            content_html=rendered["html"],
            labels=labels,
            blog_id=bid,
        )
    else:
        api_res = create_post(
            title=rendered["title"],
            content_html=rendered["html"],
            labels=labels,
            is_draft=is_draft,
            blog_id=bid,
        )

    saved_entry = {
        "blog_id": bid,
        "post_id": str(api_res.get("id") or ""),
        "title": api_res.get("title") or rendered["title"],
        "url": api_res.get("url") or "",
        "status": api_res.get("status") or ("DRAFT" if is_draft else "LIVE"),
        "uploaded_images": img_cache,
        "updated_at": _utc_now_iso(),
    }
    all_state[file_key] = saved_entry
    _write_json_atomic(state_file, all_state)

    return {
        "ok": True,
        "mode": norm_mode,
        "post": api_res,
        "state_file": str(state_file),
        "images_count": len(rendered["images"]),
        "uploaded_images": img_cache,
    }
