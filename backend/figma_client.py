"""
Figma REST API v1 연동 모듈 (시안 구조 · 색상/타이포/간격 디자인 토큰 · 프레임 PNG 이미지 추출 및 프롬프트 주입)
- Personal Access Token(PAT) 기반으로 Figma 파일/노드 트리, 디자인 토큰, 프레임 렌더 이미지를 읽어 로컬 캐시에 저장
- 디자인팀(team-design) 및 개발팀(team-core) 파이프라인 실행 시 설계/구현 프롬프트에 자동 주입
"""
from __future__ import annotations

import json
import os
import re
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import parse_qs, urlparse

import requests

from backend.config_paths import FIGMA_CACHE_DIR, FIGMA_CONFIG_FILE

_CFG_LOCK = threading.Lock()
_FIGMA_API_BASE = "https://api.figma.com/v1"
_FIGMA_CACHE_TTL_SEC = 900.0  # 15분

DEFAULT_FIGMA_CONFIG: Dict[str, Any] = {
    "token": "",
    "default_file_url": "",
    "default_file_key": "",
    "default_node_id": "",
    "connected_user": None,
    "auto_inject_teams": ["team-design", "team-core"],
    "updated_at": "",
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _mask_token(tok: str) -> str:
    s = (tok or "").strip()
    if not s:
        return ""
    if len(s) <= 8:
        return "*" * len(s)
    return f"{s[:4]}****{s[-4:]}"


def extract_figma_file_key(raw: str) -> Tuple[str, str]:
    """Extracts (file_key, node_id) from a Figma file/design/proto URL or raw key."""
    s = (raw or "").strip()
    if not s:
        return "", ""
    if not s.startswith(("http://", "https://")):
        # 원시 키만 입력한 경우
        m_key = re.match(r"^([a-zA-Z0-9]{10,64})$", s)
        return (m_key.group(1), "") if m_key else ("", "")

    parsed = urlparse(s)
    m_path = re.search(r"/(?:file|design|proto|board)/([a-zA-Z0-9_-]{8,64})", parsed.path)
    file_key = m_path.group(1) if m_path else ""

    qs = parse_qs(parsed.query)
    raw_node = (qs.get("node-id", [""])[0] or qs.get("node_id", [""])[0] or "").strip()
    node_id = raw_node.replace("-", ":") if raw_node else ""
    return file_key, node_id


def load_figma_config() -> Dict[str, Any]:
    with _CFG_LOCK:
        cfg = dict(DEFAULT_FIGMA_CONFIG)
        if FIGMA_CONFIG_FILE.is_file():
            try:
                raw = json.loads(FIGMA_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    for k in DEFAULT_FIGMA_CONFIG:
                        if k in raw and raw[k] is not None:
                            cfg[k] = raw[k]
            except Exception:
                pass
        if not isinstance(cfg.get("auto_inject_teams"), list):
            cfg["auto_inject_teams"] = ["team-design", "team-core"]
        return cfg


def save_figma_config(updates: Dict[str, Any]) -> Dict[str, Any]:
    with _CFG_LOCK:
        cfg = dict(DEFAULT_FIGMA_CONFIG)
        if FIGMA_CONFIG_FILE.is_file():
            try:
                raw = json.loads(FIGMA_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    cfg.update({k: v for k, v in raw.items() if k in DEFAULT_FIGMA_CONFIG})
            except Exception:
                pass

        for k in ("default_file_url", "default_file_key", "default_node_id", "connected_user", "auto_inject_teams"):
            if k in updates and updates[k] is not None:
                cfg[k] = updates[k]

        if "token" in updates and updates["token"] is not None:
            raw_tok = str(updates["token"]).strip()
            if raw_tok:
                cfg["token"] = raw_tok
            elif updates.get("clear_token"):
                cfg["token"] = ""
                cfg["connected_user"] = None

        f_url = str(cfg.get("default_file_url") or "").strip()
        if f_url:
            fk, nid = extract_figma_file_key(f_url)
            if fk:
                cfg["default_file_key"] = fk
            if nid and not updates.get("default_node_id"):
                cfg["default_node_id"] = nid

        if not isinstance(cfg.get("auto_inject_teams"), list):
            cfg["auto_inject_teams"] = ["team-design", "team-core"]
        cfg["updated_at"] = _utc_now()

        FIGMA_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = FIGMA_CONFIG_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, FIGMA_CONFIG_FILE)
        return cfg


def sanitize_figma_config(cfg: Dict[str, Any]) -> Dict[str, Any]:
    tok = str(cfg.get("token") or "").strip()
    return {
        "has_token": bool(tok),
        "token_masked": _mask_token(tok),
        "default_file_url": str(cfg.get("default_file_url") or ""),
        "default_file_key": str(cfg.get("default_file_key") or ""),
        "default_node_id": str(cfg.get("default_node_id") or ""),
        "connected_user": cfg.get("connected_user"),
        "auto_inject_teams": list(cfg.get("auto_inject_teams") or ["team-design", "team-core"]),
        "updated_at": str(cfg.get("updated_at") or ""),
    }


def _figma_headers(token: str) -> Dict[str, str]:
    return {"X-Figma-Token": token.strip()}


def verify_figma_token(token: str) -> Dict[str, Any]:
    tok = (token or "").strip()
    if not tok:
        return {"ok": False, "error": "Figma Personal Access Token을 입력해 주세요."}
    try:
        res = requests.get(f"{_FIGMA_API_BASE}/me", headers=_figma_headers(tok), timeout=10)
        if res.status_code == 200:
            u = res.json() or {}
            return {
                "ok": True,
                "user": {
                    "id": str(u.get("id") or ""),
                    "handle": str(u.get("handle") or ""),
                    "email": str(u.get("email") or ""),
                    "img_url": str(u.get("img_url") or ""),
                },
            }
        return {"ok": False, "error": f"Figma 인증 실패 (HTTP {res.status_code}): {res.text[:180]}"}
    except Exception as exc:
        return {"ok": False, "error": f"Figma API 연결 오류: {exc}"}


def _rgba_to_hex(color_obj: Dict[str, Any], opacity_override: Optional[float] = None) -> str:
    if not isinstance(color_obj, dict):
        return ""
    r = max(0, min(255, round(float(color_obj.get("r", 0)) * 255)))
    g = max(0, min(255, round(float(color_obj.get("g", 0)) * 255)))
    b = max(0, min(255, round(float(color_obj.get("b", 0)) * 255)))
    a = float(color_obj.get("a", 1.0))
    if opacity_override is not None:
        a *= float(opacity_override)
    if a <= 0.01:
        return ""
    return f"#{r:02X}{g:02X}{b:02X}"


def _extract_bundle_from_figma_payload(
    raw_payload: Dict[str, Any],
    file_key: str,
    node_id: str = "",
    max_frames: int = 8,
) -> Dict[str, Any]:
    """Parses Figma REST /files or /files/nodes JSON into frames, color/typo/spacing tokens, components, and CSS vars."""
    file_name = str(raw_payload.get("name") or file_key)
    last_modified = str(raw_payload.get("lastModified") or "")

    roots: List[Dict[str, Any]] = []
    if isinstance(raw_payload.get("nodes"), dict):
        for n_wrap in raw_payload["nodes"].values():
            if isinstance(n_wrap, dict) and isinstance(n_wrap.get("document"), dict):
                roots.append(n_wrap["document"])
    elif isinstance(raw_payload.get("document"), dict):
        doc = raw_payload["document"]
        pages = doc.get("children") or []
        if isinstance(pages, list) and pages:
            roots.extend([p for p in pages[:6] if isinstance(p, dict)])
        else:
            roots.append(doc)

    frames: List[Dict[str, Any]] = []
    color_counts: Dict[str, int] = {}
    typo_map: Dict[Tuple[str, Any, Any], Dict[str, Any]] = {}
    spacing_vals: set = set()
    radius_vals: set = set()
    component_names: List[str] = []
    seen_comp: set = set()

    def _record_fills(node: Dict[str, Any]) -> str:
        bg_hex = ""
        bg_col = node.get("backgroundColor")
        if isinstance(bg_col, dict):
            hx = _rgba_to_hex(bg_col)
            if hx:
                color_counts[hx] = color_counts.get(hx, 0) + 1
                bg_hex = bg_hex or hx
        fills = node.get("fills")
        if isinstance(fills, list):
            for fl in fills:
                if not isinstance(fl, dict) or fl.get("visible") is False:
                    continue
                if fl.get("type") == "SOLID" and isinstance(fl.get("color"), dict):
                    hx = _rgba_to_hex(fl["color"], fl.get("opacity"))
                    if hx:
                        color_counts[hx] = color_counts.get(hx, 0) + 1
                        bg_hex = bg_hex or hx
        return bg_hex

    def _walk(node: Dict[str, Any], depth: int = 0) -> None:
        if not isinstance(node, dict) or depth > 12:
            return
        n_type = str(node.get("type") or "")
        n_id = str(node.get("id") or "")
        n_name = str(node.get("name") or "").strip()
        bg_hex = _record_fills(node)

        bbox = node.get("absoluteBoundingBox") or {}
        w = round(float(bbox.get("width", 0))) if isinstance(bbox, dict) and bbox.get("width") else 0
        h = round(float(bbox.get("height", 0))) if isinstance(bbox, dict) and bbox.get("height") else 0

        if n_type in ("FRAME", "COMPONENT", "COMPONENT_SET") and n_id and depth <= 2 and len(frames) < max_frames:
            frames.append(
                {
                    "id": n_id,
                    "name": n_name or n_id,
                    "type": n_type,
                    "width": w,
                    "height": h,
                    "bg_hex": bg_hex,
                    "image_url": "",
                }
            )

        if n_type in ("COMPONENT", "COMPONENT_SET") and n_name and n_name not in seen_comp and len(component_names) < 25:
            seen_comp.add(n_name)
            component_names.append(n_name)

        if n_type == "TEXT" and isinstance(node.get("style"), dict):
            st = node["style"]
            ff = str(st.get("fontFamily") or "").strip()
            fs = st.get("fontSize")
            fw = st.get("fontWeight")
            if ff and fs:
                tkey = (ff, fs, fw)
                if tkey not in typo_map and len(typo_map) < 15:
                    typo_map[tkey] = {
                        "fontFamily": ff,
                        "fontSize": fs,
                        "fontWeight": fw,
                        "lineHeightPx": st.get("lineHeightPx"),
                        "letterSpacing": st.get("letterSpacing"),
                        "sampleName": n_name[:40],
                    }

        for sp_k in ("itemSpacing", "paddingLeft", "paddingTop", "paddingRight", "paddingBottom"):
            v = node.get(sp_k)
            if isinstance(v, (int, float)) and 0 < v <= 200:
                spacing_vals.add(round(float(v), 1))

        cr = node.get("cornerRadius")
        if isinstance(cr, (int, float)) and 0 < cr <= 100:
            radius_vals.add(round(float(cr), 1))

        children = node.get("children")
        if isinstance(children, list):
            for ch in children[:120]:
                _walk(ch, depth + 1)

    for rt in roots:
        _walk(rt, 0)

    top_colors = [
        {"hex": hx, "count": cnt}
        for hx, cnt in sorted(color_counts.items(), key=lambda kv: kv[1], reverse=True)[:20]
    ]
    typo_tokens = list(typo_map.values())
    spacing_tokens = sorted(spacing_vals)[:12]
    radius_tokens = sorted(radius_vals)[:10]

    css_lines = [":root {"]
    for idx, c in enumerate(top_colors[:12], start=1):
        css_lines.append(f"  --figma-color-{idx}: {c['hex']};")
    for idx, sp in enumerate(spacing_tokens[:6], start=1):
        css_lines.append(f"  --figma-space-{idx}: {int(sp) if float(sp).is_integer() else sp}px;")
    for idx, rd in enumerate(radius_tokens[:4], start=1):
        css_lines.append(f"  --figma-radius-{idx}: {int(rd) if float(rd).is_integer() else rd}px;")
    css_lines.append("}")

    return {
        "file_key": file_key,
        "node_id": node_id,
        "file_name": file_name,
        "last_modified": last_modified,
        "fetched_at": _utc_now(),
        "frames": frames,
        "colors": top_colors,
        "typography": typo_tokens,
        "spacing_px": spacing_tokens,
        "radius_px": radius_tokens,
        "components": component_names,
        "css_tokens": "\n".join(css_lines),
    }


def _cache_file_path(file_key: str, node_id: str = "") -> Path:
    safe_fk = re.sub(r"[^a-zA-Z0-9_-]", "", file_key) or "unknown"
    safe_nid = re.sub(r"[^a-zA-Z0-9_-]", "_", node_id) if node_id else "root"
    return FIGMA_CACHE_DIR / f"{safe_fk}_{safe_nid}.json"


def load_cached_figma_bundle(file_key: str, node_id: str = "") -> Optional[Dict[str, Any]]:
    p = _cache_file_path(file_key, node_id)
    if not p.is_file():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def fetch_figma_design_bundle(
    file_url_or_key: str,
    node_id: str = "",
    token: str = "",
    include_images: bool = True,
    max_frames: int = 8,
    force_refresh: bool = False,
) -> Dict[str, Any]:
    fk, extracted_nid = extract_figma_file_key(file_url_or_key)
    eff_nid = (node_id or extracted_nid or "").strip()
    if not fk:
        return {"ok": False, "error": "유효한 Figma 파일 URL 또는 파일 키를 입력해 주세요."}

    cache_p = _cache_file_path(fk, eff_nid)
    if not force_refresh and cache_p.is_file():
        try:
            age_s = time.time() - cache_p.stat().st_mtime
            if age_s < _FIGMA_CACHE_TTL_SEC:
                cached = json.loads(cache_p.read_text(encoding="utf-8"))
                if isinstance(cached, dict) and cached.get("file_key"):
                    return {"ok": True, "cached": True, "bundle": cached}
        except Exception:
            pass

    cfg = load_figma_config()
    eff_tok = (token or cfg.get("token") or "").strip()
    if not eff_tok:
        cached_fallback = load_cached_figma_bundle(fk, eff_nid)
        if cached_fallback:
            return {"ok": True, "cached": True, "bundle": cached_fallback}
        return {"ok": False, "error": "Figma Personal Access Token이 설정되어 있지 않습니다."}

    try:
        headers = _figma_headers(eff_tok)
        if eff_nid:
            url = f"{_FIGMA_API_BASE}/files/{fk}/nodes"
            res = requests.get(url, params={"ids": eff_nid, "depth": 4}, headers=headers, timeout=20)
        else:
            url = f"{_FIGMA_API_BASE}/files/{fk}"
            res = requests.get(url, params={"depth": 3}, headers=headers, timeout=20)

        if res.status_code != 200:
            return {"ok": False, "error": f"Figma 파일 조회 실패 (HTTP {res.status_code}): {res.text[:200]}"}

        raw_payload = res.json() or {}
        bundle = _extract_bundle_from_figma_payload(raw_payload, fk, eff_nid, max_frames=max_frames)

        if include_images and bundle["frames"]:
            frame_ids = ",".join(f["id"] for f in bundle["frames"][:max_frames])
            try:
                img_res = requests.get(
                    f"{_FIGMA_API_BASE}/images/{fk}",
                    params={"ids": frame_ids, "format": "png", "scale": 1},
                    headers=headers,
                    timeout=20,
                )
                if img_res.status_code == 200:
                    img_map = (img_res.json() or {}).get("images") or {}
                    for fr in bundle["frames"]:
                        if fr["id"] in img_map and img_map[fr["id"]]:
                            fr["image_url"] = str(img_map[fr["id"]])
            except Exception:
                pass

        FIGMA_CACHE_DIR.mkdir(parents=True, exist_ok=True)
        cache_p.write_text(json.dumps(bundle, ensure_ascii=False, indent=2), encoding="utf-8")
        return {"ok": True, "cached": False, "bundle": bundle}
    except Exception as exc:
        return {"ok": False, "error": f"Figma 시안 추출 오류: {exc}"}


def build_figma_prompt_context(
    file_url_or_key: str,
    node_id: str = "",
    max_chars: int = 4500,
) -> str:
    """Formats cached/fetched Figma design tokens, frames, and image URLs into prompt instructions."""
    fk, nid = extract_figma_file_key(file_url_or_key)
    eff_nid = (node_id or nid or "").strip()
    if not fk:
        return ""

    res = fetch_figma_design_bundle(fk, node_id=eff_nid, include_images=True, force_refresh=False)
    if not res.get("ok"):
        return ""
    b = res.get("bundle") or {}

    lines: List[str] = [
        f"\n\n[🎨 연동된 Figma 시안 · 디자인 토큰 · 프레임 이미지 명세 — '{b.get('file_name', fk)}']:",
        f"- Figma File Key: `{fk}`" + (f" · Node: `{eff_nid}`" if eff_nid else "") + f" · 최종 수정: {b.get('last_modified', '')}",
    ]

    colors = b.get("colors") or []
    if colors:
        col_str = ", ".join(f"{c['hex']}({c['count']})" for c in colors[:12])
        lines.append(f"- 주요 색상 팔레트: {col_str}")

    typos = b.get("typography") or []
    if typos:
        typo_str = "; ".join(f"{t['fontFamily']} {t['fontSize']}px/{t.get('fontWeight') or 400}" for t in typos[:8])
        lines.append(f"- 타이포그래피: {typo_str}")

    sp = b.get("spacing_px") or []
    rd = b.get("radius_px") or []
    if sp or rd:
        lines.append(f"- 간격(px): {sp[:8]} · 라운드(px): {rd[:6]}")

    comps = b.get("components") or []
    if comps:
        lines.append(f"- 주요 컴포넌트: {', '.join(comps[:12])}")

    frames = b.get("frames") or []
    if frames:
        lines.append("- 시안 프레임 목록:")
        for fr in frames[:8]:
            sz = f"{fr.get('width', 0)}x{fr.get('height', 0)}" if fr.get("width") else "크기 미상"
            img_txt = f" | 이미지: {fr['image_url']}" if fr.get("image_url") else ""
            lines.append(f"  * `{fr['name']}` (`{fr['id']}`, {sz}{img_txt})")

    css_tokens = str(b.get("css_tokens") or "").strip()
    if css_tokens:
        lines.append(f"- 권장 CSS 토큰 변수:\n```css\n{css_tokens}\n```")

    out = "\n".join(lines)
    if len(out) > max_chars:
        out = out[: max_chars - 40].rstrip() + "\n...(Figma 명세 요약됨)"
    return out


def get_figma_status() -> Dict[str, Any]:
    cfg = load_figma_config()
    latest_bundle = None
    fk = str(cfg.get("default_file_key") or "").strip()
    nid = str(cfg.get("default_node_id") or "").strip()
    if fk:
        latest_bundle = load_cached_figma_bundle(fk, nid)
    if not latest_bundle and FIGMA_CACHE_DIR.is_dir():
        cached_files = sorted(FIGMA_CACHE_DIR.glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
        if cached_files:
            try:
                latest_bundle = json.loads(cached_files[0].read_text(encoding="utf-8"))
            except Exception:
                latest_bundle = None

    return {
        "ok": True,
        "config": sanitize_figma_config(cfg),
        "latest_bundle": latest_bundle,
    }
