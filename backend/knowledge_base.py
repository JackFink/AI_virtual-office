"""
Obsidian-free 지식베이스(Knowledge Base) 백엔드 엔진
- knowledge/(vault/, notes/, architecture/ 등) + design-catalog/SKILL(DESIGN.md, themes/*.md)
  + design-catalog/archive_projects(*.md) + .agents/skills(*/SKILL.md) + deliverables(*.md) 통합 스캔
- 순수 Python YAML 프론트매터 파서, 인라인 #해시태그, 위키링크([[Target]]), 상대/교차 마크다운 링크 해석
- knowledge/ 디렉터리 내부 전용 노트 CRUD, 태그 편집, 원본 볼트 증분 동기화 및 AI 팀 프롬프트 컨텍스트 생성
"""
from __future__ import annotations

import json
import os
import posixpath
import re
import shutil
import threading
import zlib
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple
from urllib.parse import unquote

from backend.config_paths import (
    DELIVERABLES_DIR,
    DESIGN_CATALOG_DIR,
    KB_CONFIG_FILE,
    KNOWLEDGE_DIR,
    ROOT,
)

DEFAULT_SOURCE_VAULT = Path(r"D:\blusterbros\Downloads\my-paly-ground\vault")

_CFG_LOCK = threading.Lock()
_NOTE_LOCK = threading.Lock()

_IGNORE_DIRS: Set[str] = {
    ".git",
    ".obsidian",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    "review_shots",
    ".archive_projects",
}

_MAX_DELIVERABLES_DEPTH = 3
_MAX_DELIVERABLES_FILES = 120

_READONLY_VIRTUAL_PREFIXES: Tuple[str, ...] = (
    "catalog-skill/",
    "catalog-archive/",
    "agent-skill/",
    "deliverables/",
)

_INVALID_WIN_CHARS_RE = re.compile(r'[<>:"|?*\x00-\x1f]')
_FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)(?:\s+#+\s*)?$")
_MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\r\n]+)\)")
_WIKI_LINK_RE = re.compile(r"(?<!!)\[\[([^\[\]\r\n]+)\]\]")
_HASHTAG_RE = re.compile(r"(?:^|(?<=[\s(\[{,]))#([A-Za-z가-힣_][A-Za-z0-9가-힣_/-]*)")
_HEX_COLOR_RE = re.compile(r"^(?:[0-9A-Fa-f]{3}|[0-9A-Fa-f]{4}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})$")
_FM_KEY_RE = re.compile(r"^([A-Za-z0-9_.-]+)\s*:\s*(.*)$")

DEFAULT_KB_CONFIG: Dict[str, Any] = {
    "source_vault_dir": str(DEFAULT_SOURCE_VAULT),
    "pinned_note_id": "vault/INDEX.md",
    "auto_include_in_teams": ["team-design", "team-rnd"],
    "last_synced_at": "",
}

GROUP_META: Dict[str, Dict[str, str]] = {
    "vault": {"label": "볼트 허브", "color": "#F59E0B"},
    "hub": {"label": "볼트 허브", "color": "#F59E0B"},
    "design": {"label": "디자인", "color": "#2563EB"},
    "game": {"label": "게임", "color": "#10B981"},
    "music": {"label": "음악", "color": "#EC4899"},
    "stock": {"label": "주식", "color": "#0EA5E9"},
    "notes": {"label": "메모 · 노트", "color": "#8B5CF6"},
    "architecture": {"label": "아키텍처", "color": "#6366F1"},
    "theme": {"label": "디자인 테마", "color": "#F97316"},
    "archive": {"label": "아카이브", "color": "#64748B"},
    "skill": {"label": "에이전트 스킬", "color": "#14B8A6"},
    "deliverable": {"label": "산출물", "color": "#84CC16"},
}

_FALLBACK_GROUP_COLORS: Tuple[str, ...] = (
    "#3B82F6",
    "#10B981",
    "#F59E0B",
    "#8B5CF6",
    "#EC4899",
    "#06B6D4",
    "#F97316",
    "#6366F1",
)

_KO_PARTICLES_RE = re.compile(
    r"(?:에서|으로|까지|부터|처럼|보다|하고|이나|이며|에게|한테|께|은|는|이|가|을|를|의|에|로|와|과|및|도|만)$"
)


@dataclass
class _SourceEntry:
    id: str
    abs_path: Path
    group: str
    source_kind: str
    editable: bool
    virtual_aliases: Tuple[str, ...]


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _today_ymd() -> str:
    return datetime.now().strftime("%Y-%m-%d")


def _group_info(group: str) -> Dict[str, str]:
    key = (group or "notes").strip() or "notes"
    meta = GROUP_META.get(key)
    if meta:
        return {"label": meta["label"], "color": meta["color"]}
    idx = zlib.crc32(key.encode("utf-8")) % len(_FALLBACK_GROUP_COLORS)
    return {"label": key, "color": _FALLBACK_GROUP_COLORS[idx]}


def _normalize_str_list(raw: Any) -> List[str]:
    if isinstance(raw, str):
        items = [s.strip() for s in raw.split(",")]
    elif isinstance(raw, (list, tuple, set)):
        items = [str(s).strip() for s in raw]
    else:
        return []
    out: List[str] = []
    seen: Set[str] = set()
    for item in items:
        if item and item not in seen:
            seen.add(item)
            out.append(item)
    return out


def _normalize_tags(raw: Any) -> List[str]:
    out: List[str] = []
    seen: Set[str] = set()
    for item in _normalize_str_list(raw):
        clean = item.lstrip("#").strip()
        if clean and clean.lower() not in seen:
            seen.add(clean.lower())
            out.append(clean)
    return out


# =============================================================================
# 1. Config Management
# =============================================================================

def _coerce_config(raw: Dict[str, Any]) -> Dict[str, Any]:
    cfg = dict(DEFAULT_KB_CONFIG)
    for k in DEFAULT_KB_CONFIG:
        if k in raw and raw[k] is not None:
            cfg[k] = raw[k]
    cfg["source_vault_dir"] = (
        str(cfg.get("source_vault_dir") or str(DEFAULT_SOURCE_VAULT)).strip()
        or str(DEFAULT_SOURCE_VAULT)
    )
    cfg["pinned_note_id"] = str(cfg.get("pinned_note_id") if cfg.get("pinned_note_id") is not None else "").strip()
    if "auto_include_in_teams" in raw and isinstance(raw["auto_include_in_teams"], list):
        cfg["auto_include_in_teams"] = _normalize_str_list(raw["auto_include_in_teams"])
    elif not isinstance(cfg.get("auto_include_in_teams"), list):
        cfg["auto_include_in_teams"] = list(DEFAULT_KB_CONFIG["auto_include_in_teams"])
    else:
        cfg["auto_include_in_teams"] = _normalize_str_list(cfg["auto_include_in_teams"])
    cfg["last_synced_at"] = str(cfg.get("last_synced_at") or "").strip()
    return cfg


def load_kb_config() -> Dict[str, Any]:
    """지식베이스 설정(knowledge_base_config.json)을 안전하게 로드합니다."""
    with _CFG_LOCK:
        raw: Dict[str, Any] = {}
        if KB_CONFIG_FILE.is_file():
            try:
                loaded = json.loads(KB_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    raw = loaded
            except Exception:
                raw = {}
        return _coerce_config(raw)


def save_kb_config(updates: Dict[str, Any]) -> Dict[str, Any]:
    """지식베이스 설정을 원자적으로 갱신·저장합니다."""
    if not isinstance(updates, dict):
        updates = {}
    with _CFG_LOCK:
        merged: Dict[str, Any] = dict(DEFAULT_KB_CONFIG)
        if KB_CONFIG_FILE.is_file():
            try:
                loaded = json.loads(KB_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    for k in DEFAULT_KB_CONFIG:
                        if k in loaded and loaded[k] is not None:
                            merged[k] = loaded[k]
            except Exception:
                pass

        for k in DEFAULT_KB_CONFIG:
            if k in updates and updates[k] is not None:
                merged[k] = updates[k]

        cfg = _coerce_config(merged)
        KB_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = KB_CONFIG_FILE.with_name(f".{KB_CONFIG_FILE.name}.tmp")
        try:
            tmp.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
            os.replace(tmp, KB_CONFIG_FILE)
        finally:
            if tmp.exists():
                try:
                    tmp.unlink()
                except OSError:
                    pass
        return cfg


# =============================================================================
# 2. Pure-Python YAML Frontmatter & Markdown Parsing
# =============================================================================

def _unquote_yaml_scalar(val: str) -> str:
    v = val.strip()
    if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
        inner = v[1:-1]
        return (
            inner.replace('\\"', '"')
            .replace("\\\\", "\\")
            .replace("\\n", "\n")
            .replace("\\t", "\t")
        )
    if len(v) >= 2 and v[0] == "'" and v[-1] == "'":
        return v[1:-1].replace("''", "'")
    if " #" in v:
        v = v.split(" #", 1)[0].strip()
    return v


def _parse_inline_yaml_list(raw: str) -> List[str]:
    inner = raw.strip()[1:-1].strip()
    if not inner:
        return []
    items: List[str] = []
    buf: List[str] = []
    quote_char: Optional[str] = None
    escaped = False
    for ch in inner:
        if escaped:
            buf.append(ch)
            escaped = False
            continue
        if quote_char == '"' and ch == "\\":
            buf.append(ch)
            escaped = True
            continue
        if quote_char:
            buf.append(ch)
            if ch == quote_char:
                quote_char = None
            continue
        if ch in ('"', "'"):
            quote_char = ch
            buf.append(ch)
            continue
        if ch == ",":
            token = _unquote_yaml_scalar("".join(buf))
            if token:
                items.append(token)
            buf = []
            continue
        buf.append(ch)
    tail = _unquote_yaml_scalar("".join(buf))
    if tail:
        items.append(tail)
    return items


def _coerce_yaml_scalar(val: str) -> Any:
    raw = val.strip()
    if raw == "[]":
        return []
    if raw == "{}":
        return {}
    if raw.startswith("[") and raw.endswith("]"):
        return _parse_inline_yaml_list(raw)
    is_quoted = (len(raw) >= 2 and ((raw[0] == '"' and raw[-1] == '"') or (raw[0] == "'" and raw[-1] == "'")))
    unquoted = _unquote_yaml_scalar(raw)
    if not is_quoted:
        low = unquoted.lower()
        if low == "true":
            return True
        if low == "false":
            return False
        if low in ("null", "~"):
            return ""
    return unquoted


def _parse_yaml_frontmatter(text: str) -> Tuple[Dict[str, Any], str]:
    """외부 의존성 없이 YAML 프론트매터와 본문(body)을 분리 파싱합니다."""
    clean_text = (text or "").lstrip("\ufeff")
    lines = clean_text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, clean_text

    end_idx: Optional[int] = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() in ("---", "..."):
            end_idx = idx
            break
    if end_idx is None:
        return {}, clean_text

    fm_lines = lines[1:end_idx]
    fm: Dict[str, Any] = {}
    cur_list_key: Optional[str] = None
    block_key: Optional[str] = None
    block_mode: str = ""
    block_lines: List[str] = []

    def _flush_block() -> None:
        nonlocal block_key, block_mode, block_lines
        if block_key is not None:
            joined = "\n".join(block_lines) if block_mode == "|" else " ".join(s for s in block_lines if s)
            fm[block_key] = joined.strip()
        block_key = None
        block_mode = ""
        block_lines = []

    for raw_line in fm_lines:
        stripped = raw_line.strip()

        if block_key is not None:
            if not stripped:
                block_lines.append("")
                continue
            if raw_line.startswith((" ", "\t")):
                block_lines.append(stripped if block_mode == ">" else raw_line.lstrip(" \t"))
                continue
            _flush_block()

        if not stripped or stripped.startswith("#"):
            continue

        if cur_list_key and stripped.startswith("- "):
            item_val = _unquote_yaml_scalar(stripped[2:])
            if item_val:
                cur_val = fm.get(cur_list_key)
                if isinstance(cur_val, list):
                    cur_val.append(item_val)
                else:
                    fm[cur_list_key] = [item_val]
            continue

        if raw_line.startswith((" ", "\t")) and not _FM_KEY_RE.match(stripped):
            # Nested mapping/continuation inside frontmatter: skip safely without aborting
            continue

        m = _FM_KEY_RE.match(raw_line.lstrip() if cur_list_key is None else raw_line)
        if not m:
            # Horizontal rule masquerading as frontmatter (non-YAML line before closing ---)
            return {}, clean_text

        cur_list_key = None
        key = m.group(1).strip()
        val = m.group(2).strip()

        if not val or val.startswith("#"):
            fm[key] = []
            cur_list_key = key
        elif val in ("|", ">", "|-", ">-"):
            block_key = key
            block_mode = val[0]
            block_lines = []
        else:
            parsed_val = _coerce_yaml_scalar(val)
            if key in ("tags", "domains", "aliases") and isinstance(parsed_val, str):
                fm[key] = _normalize_str_list(parsed_val)
            else:
                fm[key] = parsed_val

    _flush_block()

    if "tags" in fm:
        fm["tags"] = _normalize_tags(fm["tags"])

    body = "\n".join(lines[end_idx + 1 :])
    # Trim single leading blank separator line(s) between frontmatter and body
    body = body.lstrip("\r\n")
    return fm, body


def _has_frontmatter(text: str) -> bool:
    clean = (text or "").lstrip("\ufeff")
    lines = clean.splitlines()
    if not lines or lines[0].strip() != "---":
        return False
    fm, _ = _parse_yaml_frontmatter(clean)
    if fm:
        return True
    # Also treat explicit empty frontmatter `---\n---` as frontmatter
    return len(lines) >= 2 and lines[1].strip() in ("---", "...")


def _yaml_quote_str(value: str) -> str:
    s = str(value or "").replace("\r", " ").replace("\n", " ").strip()
    if not s:
        return '""'
    if any(ch in s for ch in (":", "#", '"', "'", "[", "]", "{", "}", "&", "*", "!", "|", ">", "%", "@", "`")) or s.startswith(("-", " ")) or s.endswith(" "):
        escaped = s.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return s


def _build_frontmatter_block(
    title: str = "",
    tags: Optional[List[str]] = None,
    updated: str = "",
) -> str:
    lines = ["---"]
    clean_title = str(title or "").strip()
    if clean_title:
        lines.append(f"title: {_yaml_quote_str(clean_title)}")
    if updated:
        lines.append(f"updated: {updated}")
    norm_tags = _normalize_tags(tags or [])
    if norm_tags:
        lines.append("tags:")
        for t in norm_tags:
            lines.append(f"  - {_yaml_quote_str(t)}")
    lines.append("---")
    return "\n".join(lines)


def _iter_non_code_lines(text: str) -> Iterable[Tuple[int, str]]:
    """펜스드 코드 블록(``` 또는 ~~~) 바깥의 줄만 순회합니다."""
    fence_char: Optional[str] = None
    fence_len = 0
    for idx, line in enumerate((text or "").splitlines()):
        m = _FENCE_RE.match(line)
        if m:
            marker = m.group(1)
            rest = m.group(2).strip()
            ch = marker[0]
            mlen = len(marker)
            if fence_char is None:
                # Backtick info strings cannot contain unescaped backticks in CommonMark
                if ch == "`" and "`" in rest:
                    yield idx, line
                    continue
                fence_char = ch
                fence_len = mlen
                continue
            if ch == fence_char and mlen >= fence_len and not rest:
                fence_char = None
                fence_len = 0
                continue
        if fence_char is None:
            yield idx, line


def _strip_inline_code(line: str) -> str:
    """O(N) 선형 시간 인라인 코드 스팬(`...`, ``...``) 제거 (정규식 백트래킹 방지)."""
    if "`" not in line:
        return line
    out: List[str] = []
    n = len(line)
    i = 0
    while i < n:
        if line[i] != "`":
            j = line.find("`", i)
            if j == -1:
                out.append(line[i:])
                break
            out.append(line[i:j])
            i = j
            continue
        tick_start = i
        while i < n and line[i] == "`":
            i += 1
        tick_len = i - tick_start
        search_pos = i
        close_start = -1
        while search_pos < n:
            cand = line.find("`", search_pos)
            if cand == -1:
                break
            end = cand
            while end < n and line[end] == "`":
                end += 1
            if end - cand == tick_len:
                close_start = end
                break
            search_pos = end
        if close_start != -1:
            out.append(" ")
            i = close_start
        else:
            out.append(line[tick_start:i])
    return "".join(out)


def _extract_inline_tags(body: str) -> List[str]:
    tags: List[str] = []
    seen: Set[str] = set()
    for _, raw_line in _iter_non_code_lines(body):
        s = raw_line.strip()
        if not s or _HEADING_RE.match(s):
            continue
        cleaned = _strip_inline_code(raw_line)
        # Strip markdown link URLs `](...)` and HTML/angle tags `<...>` so `#anchor` / `<#hex>` won't match
        cleaned = re.sub(r"\]\([^)]+\)", "]()", cleaned)
        cleaned = re.sub(r"<[^>]+>", " ", cleaned)
        for m in _HASHTAG_RE.finditer(cleaned):
            tag = m.group(1).rstrip("/-_")
            if not tag or _HEX_COLOR_RE.match(tag):
                continue
            low = tag.lower()
            if low not in seen:
                seen.add(low)
                tags.append(tag)
    return tags


def _clean_heading_text(raw: str) -> str:
    s = raw.strip()
    s = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
    s = s.replace("`", "")
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def _extract_title(fm: Dict[str, Any], body: str, fallback: str) -> str:
    fm_title = fm.get("title")
    if isinstance(fm_title, str) and fm_title.strip():
        return fm_title.strip()
    for _, line in _iter_non_code_lines(body):
        m = _HEADING_RE.match(line.strip())
        if m and len(m.group(1)) == 1:
            cleaned = _clean_heading_text(m.group(2))
            if cleaned:
                return cleaned
    fm_name = fm.get("name")
    if isinstance(fm_name, str) and fm_name.strip():
        return fm_name.strip()
    return fallback


def _clean_markdown_inline(text: str) -> str:
    s = text.strip()
    s = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("`", "")
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"__(.+?)__", r"\1", s)
    s = re.sub(r"(?<!\w)\*(.+?)\*(?!\w)", r"\1", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def _truncate_nicely(text: str, max_len: int = 140) -> str:
    s = re.sub(r"\s+", " ", (text or "").strip())
    if len(s) <= max_len:
        return s
    cut = s[:max_len]
    last_space = cut.rfind(" ")
    if last_space >= int(max_len * 0.65):
        cut = cut[:last_space]
    return cut.rstrip(" ,.;:-·") + "…"


def _extract_summary(fm: Dict[str, Any], body: str, max_len: int = 140) -> str:
    for key in ("summary", "tagline", "description"):
        val = fm.get(key)
        if isinstance(val, str) and val.strip():
            return _truncate_nicely(_clean_markdown_inline(val), max_len=max_len)

    para_lines: List[str] = []
    list_fallback: List[str] = []
    in_html_comment = False

    for _, raw_line in _iter_non_code_lines(body):
        s = raw_line.strip()
        if in_html_comment:
            if "-->" in s:
                in_html_comment = False
            continue
        if s.startswith("<!--"):
            if "-->" not in s:
                in_html_comment = True
            continue
        if not s:
            if para_lines:
                break
            continue
        if (
            _HEADING_RE.match(s)
            or s.startswith("|")
            or re.match(r"^([-*_])\1{2,}\s*$", s)
            or re.match(r"^:?-+:?\|", s)
            or s.startswith("![")
        ):
            if para_lines:
                break
            continue

        is_list_or_quote = bool(re.match(r"^(?:[-*+]\s+|\d+\.\s+|>\s*)", s))
        if is_list_or_quote:
            if para_lines:
                break
            cleaned_item = _clean_markdown_inline(re.sub(r"^(?:[-*+]\s+|\d+\.\s+|>\s*)+", "", s))
            if cleaned_item and len(" ".join(list_fallback)) < max_len:
                list_fallback.append(cleaned_item)
            continue

        cleaned = _clean_markdown_inline(s)
        if cleaned:
            para_lines.append(cleaned)
            if len(" ".join(para_lines)) >= max_len:
                break

    chosen = " ".join(para_lines) if para_lines else " ".join(list_fallback)
    if not chosen:
        return ""
    return _truncate_nicely(chosen, max_len=max_len)


def _slugify_heading(text: str, seen_counts: Dict[str, int]) -> str:
    base = text.strip().lower()
    base = re.sub(r"[^\w가-힣\s-]", "", base)
    base = re.sub(r"[\s_]+", "-", base).strip("-")
    if not base:
        base = "section"
    cnt = seen_counts.get(base, 0)
    seen_counts[base] = cnt + 1
    return base if cnt == 0 else f"{base}-{cnt}"


def _extract_toc(body: str) -> List[Dict[str, Any]]:
    toc: List[Dict[str, Any]] = []
    seen_slugs: Dict[str, int] = {}
    for _, line in _iter_non_code_lines(body):
        m = _HEADING_RE.match(line.strip())
        if not m:
            continue
        level = len(m.group(1))
        text = _clean_heading_text(m.group(2))
        if not text:
            continue
        toc.append({
            "level": level,
            "text": text,
            "slug": _slugify_heading(text, seen_slugs),
        })
    return toc


def _extract_raw_links(body: str) -> Tuple[List[str], List[str]]:
    md_targets: List[str] = []
    wiki_targets: List[str] = []
    for _, raw_line in _iter_non_code_lines(body):
        cleaned = _strip_inline_code(raw_line)
        for m in _MD_LINK_RE.finditer(cleaned):
            raw_target = m.group(2).strip()
            if raw_target:
                md_targets.append(raw_target)
        for m in _WIKI_LINK_RE.finditer(cleaned):
            raw_wiki = m.group(1).strip()
            if raw_wiki:
                wiki_targets.append(raw_wiki)
    return md_targets, wiki_targets


# =============================================================================
# 3. Source Collection & Graph Scanning
# =============================================================================

def _collect_markdown_entries() -> List[_SourceEntry]:
    entries: List[_SourceEntry] = []

    # a) KNOWLEDGE_DIR (editable = True)
    if KNOWLEDGE_DIR.is_dir():
        kb_root = KNOWLEDGE_DIR.resolve()
        for cur, dirs, files in os.walk(kb_root):
            dirs[:] = sorted(
                d for d in dirs if d not in _IGNORE_DIRS and not d.startswith(".")
            )
            cur_path = Path(cur)
            for fn in sorted(files, key=str.lower):
                if not fn.lower().endswith(".md"):
                    continue
                full = (cur_path / fn).resolve()
                if not full.is_relative_to(kb_root):
                    continue
                rel_posix = full.relative_to(kb_root).as_posix()
                parts = PurePosixPath(rel_posix).parts
                if parts[0] == "vault":
                    source_kind = "vault"
                    group = parts[1] if len(parts) >= 3 else "vault"
                else:
                    source_kind = "notes"
                    group = parts[0] if len(parts) >= 2 else "notes"
                aliases = (rel_posix,)
                entries.append(
                    _SourceEntry(
                        id=rel_posix,
                        abs_path=full,
                        group=group,
                        source_kind=source_kind,
                        editable=True,
                        virtual_aliases=aliases,
                    )
                )

    # b) DESIGN_CATALOG_DIR / "SKILL" (DESIGN.md and themes/*.md)
    skill_root = DESIGN_CATALOG_DIR / "SKILL"
    if skill_root.is_dir():
        skill_resolved = skill_root.resolve()
        design_md = skill_resolved / "DESIGN.md"
        if design_md.is_file():
            entries.append(
                _SourceEntry(
                    id="catalog-skill/DESIGN.md",
                    abs_path=design_md,
                    group="theme",
                    source_kind="theme",
                    editable=True,
                    virtual_aliases=(
                        "catalog-skill/DESIGN.md",
                        "SKILL/DESIGN.md",
                        "DESIGN.md",
                    ),
                )
            )
        themes_dir = skill_resolved / "themes"
        if themes_dir.is_dir():
            for md_path in sorted(themes_dir.glob("*.md"), key=lambda p: p.name.lower()):
                if md_path.name.startswith("_"):
                    continue
                full = md_path.resolve()
                if not full.is_relative_to(skill_resolved):
                    continue
                rel_sub = full.relative_to(skill_resolved).as_posix()
                entries.append(
                    _SourceEntry(
                        id=f"catalog-skill/{rel_sub}",
                        abs_path=full,
                        group="theme",
                        source_kind="theme",
                        editable=True,
                        virtual_aliases=(
                            f"catalog-skill/{rel_sub}",
                            f"SKILL/{rel_sub}",
                            rel_sub,
                        ),
                    )
                )

    # c) DESIGN_CATALOG_DIR / "archive_projects" (*.md)
    archive_root = DESIGN_CATALOG_DIR / "archive_projects"
    if archive_root.is_dir():
        archive_resolved = archive_root.resolve()
        for cur, dirs, files in os.walk(archive_resolved):
            dirs[:] = sorted(
                d for d in dirs if d not in _IGNORE_DIRS and not d.startswith(".")
            )
            cur_path = Path(cur)
            for fn in sorted(files, key=str.lower):
                if not fn.lower().endswith(".md"):
                    continue
                full = (cur_path / fn).resolve()
                if not full.is_relative_to(archive_resolved):
                    continue
                rel_sub = full.relative_to(archive_resolved).as_posix()
                entries.append(
                    _SourceEntry(
                        id=f"catalog-archive/{rel_sub}",
                        abs_path=full,
                        group="archive",
                        source_kind="archive",
                        editable=True,
                        virtual_aliases=(
                            f"catalog-archive/{rel_sub}",
                            f"archive_projects/{rel_sub}",
                            f".archive_projects/{rel_sub}",
                            rel_sub,
                        ),
                    )
                )

    # d) ROOT / ".agents" / "skills" (*/SKILL.md)
    agent_skills_root = ROOT / ".agents" / "skills"
    if agent_skills_root.is_dir():
        ag_resolved = agent_skills_root.resolve()
        for md_path in sorted(ag_resolved.glob("*/SKILL.md"), key=lambda p: p.as_posix().lower()):
            if not md_path.is_file():
                continue
            full = md_path.resolve()
            if not full.is_relative_to(ag_resolved):
                continue
            rel_sub = full.relative_to(ag_resolved).as_posix()
            entries.append(
                _SourceEntry(
                    id=f"agent-skill/{rel_sub}",
                    abs_path=full,
                    group="skill",
                    source_kind="skill",
                    editable=True,
                    virtual_aliases=(
                        f"agent-skill/{rel_sub}",
                        f"SKILL/{rel_sub}",
                        rel_sub,
                    ),
                )
            )

    # e) DELIVERABLES_DIR (*.md, excluding node_modules/.venv/__pycache__, max depth 3, max 120 files)
    if DELIVERABLES_DIR.is_dir():
        deliv_resolved = DELIVERABLES_DIR.resolve()
        candidates: List[Tuple[float, str, Path]] = []
        for cur, dirs, files in os.walk(deliv_resolved):
            cur_path = Path(cur)
            rel_dir = cur_path.relative_to(deliv_resolved)
            depth = 0 if rel_dir == Path(".") else len(rel_dir.parts)
            if depth >= _MAX_DELIVERABLES_DEPTH:
                dirs[:] = []
            else:
                dirs[:] = sorted(
                    d for d in dirs if d not in _IGNORE_DIRS and not d.startswith(".")
                )
            for fn in sorted(files, key=str.lower):
                if not fn.lower().endswith(".md"):
                    continue
                full = (cur_path / fn).resolve()
                if not full.is_relative_to(deliv_resolved):
                    continue
                rel_sub = full.relative_to(deliv_resolved).as_posix()
                try:
                    mtime = full.stat().st_mtime
                except OSError:
                    mtime = 0.0
                candidates.append((mtime, rel_sub, full))

        if len(candidates) > _MAX_DELIVERABLES_FILES:
            candidates.sort(key=lambda item: (-item[0], item[1].lower()))
            candidates = candidates[:_MAX_DELIVERABLES_FILES]
        candidates.sort(key=lambda item: item[1].lower())

        for _, rel_sub, full in candidates:
            entries.append(
                _SourceEntry(
                    id=f"deliverables/{rel_sub}",
                    abs_path=full,
                    group="deliverable",
                    source_kind="deliverable",
                    editable=True,
                    virtual_aliases=(
                        f"deliverables/{rel_sub}",
                        rel_sub,
                    ),
                )
            )

    return entries


def _clean_md_target(raw_target: str) -> str:
    t = raw_target.strip()
    if t.startswith("<") and ">" in t:
        t = t[1 : t.index(">")].strip()
    else:
        # Strip optional markdown link title: `path.md "title"` or `path.md 'title'`
        title_m = re.match(r'^(\S+)\s+(?:"[^"]*"|\'[^\']*\')\s*$', t)
        if title_m:
            t = title_m.group(1)
    t = t.split("#", 1)[0].split("?", 1)[0].strip()
    t = unquote(t).replace("\\", "/")
    return t


def _build_link_indices(
    entries: List[_SourceEntry],
    node_map: Dict[str, Dict[str, Any]],
) -> Dict[str, Any]:
    by_id_lower: Dict[str, str] = {}
    by_abs_lower: Dict[str, str] = {}
    by_alias_lower: Dict[str, str] = {}
    name_candidates: Dict[str, List[str]] = {}
    stem_candidates: Dict[str, List[str]] = {}
    title_candidates: Dict[str, List[str]] = {}
    virtual_aliases_map: Dict[str, Tuple[str, ...]] = {}

    for entry in entries:
        nid = entry.id
        by_id_lower[nid.lower()] = nid
        by_abs_lower[str(entry.abs_path).lower()] = nid
        virtual_aliases_map[nid] = entry.virtual_aliases

        for alias in entry.virtual_aliases:
            ak = alias.lower()
            if ak not in by_alias_lower:
                by_alias_lower[ak] = nid

        p = PurePosixPath(nid)
        name_candidates.setdefault(p.name.lower(), []).append(nid)
        stem_candidates.setdefault(p.stem.lower(), []).append(nid)

        title = str(node_map[nid].get("title") or "").strip().lower()
        if title:
            title_candidates.setdefault(title, []).append(nid)

    return {
        "by_id_lower": by_id_lower,
        "by_abs_lower": by_abs_lower,
        "by_alias_lower": by_alias_lower,
        "unique_name": {k: v[0] for k, v in name_candidates.items() if len(v) == 1},
        "unique_stem": {k: v[0] for k, v in stem_candidates.items() if len(v) == 1},
        "unique_title": {k: v[0] for k, v in title_candidates.items() if len(v) == 1},
        "virtual_aliases": virtual_aliases_map,
    }


def _resolve_md_link_target(
    src_entry: _SourceEntry,
    raw_target: str,
    indices: Dict[str, Any],
) -> Optional[str]:
    clean = _clean_md_target(raw_target)
    if not clean:
        return None
    low = clean.lower()
    if low.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:")):
        return None
    if "." in PurePosixPath(clean).name and not low.endswith(".md"):
        return None

    # 1) Relative on disk
    try:
        disk_resolved = str((src_entry.abs_path.parent / clean).resolve()).lower()
        hit = indices["by_abs_lower"].get(disk_resolved)
        if hit:
            return hit
    except OSError:
        pass

    # 2) Virtual-root relative resolution (handles ../../SKILL/... <-> ../../vault/... cross-root links)
    candidates = [clean] if low.endswith(".md") else [clean, f"{clean}.md"]
    for alias in indices["virtual_aliases"].get(src_entry.id, (src_entry.id,)):
        vparent = posixpath.dirname(alias)
        for cand in candidates:
            joined = posixpath.normpath(posixpath.join(vparent, cand) if vparent else cand)
            stripped = re.sub(r"^(?:\.\./|\./)+", "", joined)
            for key in (joined.lower(), stripped.lower()):
                hit = indices["by_id_lower"].get(key) or indices["by_alias_lower"].get(key)
                if hit:
                    return hit

    # 3) Global root / stripped prefix lookup
    stripped_global = re.sub(r"^(?:\.\./|\./|/+)+", "", clean)
    for cand in (stripped_global, f"{stripped_global}.md" if not stripped_global.lower().endswith(".md") else stripped_global):
        hit = indices["by_id_lower"].get(cand.lower()) or indices["by_alias_lower"].get(cand.lower())
        if hit:
            return hit

    # 4) Unique filename / stem fallback
    p = PurePosixPath(stripped_global)
    if p.name:
        hit = indices["unique_name"].get(p.name.lower())
        if hit:
            return hit
        hit = indices["unique_stem"].get(p.stem.lower())
        if hit:
            return hit
    return None


def _resolve_wiki_link_target(
    src_entry: _SourceEntry,
    raw_wiki: str,
    indices: Dict[str, Any],
) -> Optional[str]:
    target_part = raw_wiki.split("|", 1)[0].strip()
    doc_part = target_part.split("#", 1)[0].strip().replace("\\", "/")
    if not doc_part:
        return None
    if doc_part.lower().startswith(("http://", "https://")):
        return None

    has_ext = "." in PurePosixPath(doc_part).name
    if has_ext and not doc_part.lower().endswith(".md"):
        return None

    cand_paths = [doc_part] if doc_part.lower().endswith(".md") else [f"{doc_part}.md", doc_part]

    # 1) Relative to source dir on disk & virtual path
    for cand in cand_paths:
        try:
            disk_resolved = str((src_entry.abs_path.parent / cand).resolve()).lower()
            hit = indices["by_abs_lower"].get(disk_resolved)
            if hit:
                return hit
        except OSError:
            pass
        for alias in indices["virtual_aliases"].get(src_entry.id, (src_entry.id,)):
            vparent = posixpath.dirname(alias)
            joined = posixpath.normpath(posixpath.join(vparent, cand) if vparent else cand)
            stripped = re.sub(r"^(?:\.\./|\./)+", "", joined)
            for key in (joined.lower(), stripped.lower()):
                hit = indices["by_id_lower"].get(key) or indices["by_alias_lower"].get(key)
                if hit:
                    return hit

    # 2) Global path / alias
    stripped_doc = re.sub(r"^(?:\.\./|\./|/+)+", "", doc_part)
    for cand in (stripped_doc, f"{stripped_doc}.md" if not stripped_doc.lower().endswith(".md") else stripped_doc):
        hit = indices["by_id_lower"].get(cand.lower()) or indices["by_alias_lower"].get(cand.lower())
        if hit:
            return hit

    # 3) Unique stem / unique title
    stem_key = PurePosixPath(stripped_doc).stem.lower()
    hit = indices["unique_stem"].get(stem_key)
    if hit:
        return hit
    return indices["unique_title"].get(doc_part.lower())


def _extract_cross_references(
    src_entry: _SourceEntry,
    raw_text: str,
    theme_id_to_node: Dict[str, str],
    indices: Dict[str, Any],
) -> List[str]:
    targets: List[str] = []
    design_id = indices["by_id_lower"].get("catalog-skill/design.md")
    lead_skill_id = indices["by_id_lower"].get("agent-skill/design-lead-playbook/skill.md")
    review_skill_id = indices["by_id_lower"].get("agent-skill/ai-design-review/skill.md")

    if src_entry.source_kind == "theme":
        if design_id and src_entry.id != design_id and "design.md" in raw_text.lower():
            targets.append(design_id)
        return targets

    if src_entry.source_kind == "archive":
        combined_low = f"{src_entry.id}\n{raw_text}".lower()
        if design_id and "design.md" in combined_low:
            targets.append(design_id)
        if lead_skill_id and "design-lead-playbook" in combined_low:
            targets.append(lead_skill_id)
        if review_skill_id and "ai-design-review" in combined_low:
            targets.append(review_skill_id)
        for tid, tnode_id in theme_id_to_node.items():
            if re.search(rf"(?<![a-z0-9_-]){re.escape(tid)}(?![a-z0-9_-])", combined_low):
                targets.append(tnode_id)
    return targets


def _matches_scope(node: Dict[str, Any], scope: str) -> bool:
    s = (scope or "all").strip().lower()
    if not s or s == "all":
        return True
    if s == "vault":
        return node["source_kind"] in ("vault", "notes")
    if s in ("notes", "theme", "archive", "skill", "deliverable"):
        return node["source_kind"] == s
    return str(node.get("group") or "").lower() == s


def _build_full_graph(cfg: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    eff_cfg = cfg if cfg is not None else load_kb_config()
    pinned_id = str(eff_cfg.get("pinned_note_id") or "").strip()

    entries = _collect_markdown_entries()
    entry_map: Dict[str, _SourceEntry] = {}
    node_map: Dict[str, Dict[str, Any]] = {}
    raw_texts: Dict[str, str] = {}
    bodies: Dict[str, str] = {}
    theme_id_to_node: Dict[str, str] = {}

    for entry in entries:
        try:
            raw_text = entry.abs_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        try:
            st = entry.abs_path.stat()
            mtime = round(st.st_mtime, 3)
            size_bytes = int(st.st_size)
            mtime_iso = datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        except OSError:
            mtime = 0.0
            size_bytes = len(raw_text.encode("utf-8", errors="ignore"))
            mtime_iso = ""

        fm, body = _parse_yaml_frontmatter(raw_text)
        inline_tags = _extract_inline_tags(body)
        fm_tags = fm.get("tags") if isinstance(fm.get("tags"), list) else []
        merged_tags = _normalize_tags(list(fm_tags) + inline_tags)

        stem = entry.abs_path.stem
        title = _extract_title(fm, body, stem)
        summary = _extract_summary(fm, body, max_len=140)
        ginfo = _group_info(entry.group)

        if entry.source_kind == "theme" and entry.id.startswith("catalog-skill/themes/"):
            tid = str(fm.get("id") or stem).strip().lower()
            if tid:
                theme_id_to_node[tid] = entry.id

        created = str(fm.get("created") or fm.get("date") or "").strip()
        updated = str(fm.get("updated") or "").strip()
        word_count = len(re.findall(r"\S+", body))
        line_count = len(raw_text.splitlines())

        entry_map[entry.id] = entry
        raw_texts[entry.id] = raw_text
        bodies[entry.id] = body
        is_deletable = entry.source_kind in ("vault", "notes") and entry.id.lower() != "vault/index.md"
        node_map[entry.id] = {
            "id": entry.id,
            "path": entry.id,
            "name": entry.abs_path.name,
            "stem": stem,
            "title": title,
            "group": entry.group,
            "group_label": ginfo["label"],
            "color": ginfo["color"],
            "source_kind": entry.source_kind,
            "editable": entry.editable,
            "deletable": is_deletable,
            "tags": merged_tags,
            "frontmatter": fm,
            "summary": summary,
            "created": created,
            "updated": updated,
            "word_count": word_count,
            "line_count": line_count,
            "size_bytes": size_bytes,
            "mtime": mtime,
            "mtime_iso": mtime_iso,
            "in_degree": 0,
            "out_degree": 0,
            "degree": 0,
            "pinned": entry.id == pinned_id,
        }

    active_entries = [e for e in entries if e.id in node_map]
    indices = _build_link_indices(active_entries, node_map)

    edges: List[Dict[str, str]] = []
    seen_triples: Set[Tuple[str, str, str]] = set()
    direct_pairs: Set[Tuple[str, str]] = set()

    def _add_edge(src: str, dst: str, kind: str) -> None:
        if not dst or src == dst or dst not in node_map:
            return
        triple = (src, dst, kind)
        if triple in seen_triples:
            return
        seen_triples.add(triple)
        edges.append({"source": src, "target": dst, "kind": kind})
        if kind in ("link", "wiki"):
            direct_pairs.add((src, dst))

    for entry in active_entries:
        md_targets, wiki_targets = _extract_raw_links(bodies[entry.id])
        for raw_t in md_targets:
            dst = _resolve_md_link_target(entry, raw_t, indices)
            if dst:
                _add_edge(entry.id, dst, "link")
        for raw_w in wiki_targets:
            dst = _resolve_wiki_link_target(entry, raw_w, indices)
            if dst:
                _add_edge(entry.id, dst, "wiki")

    for entry in active_entries:
        ref_targets = _extract_cross_references(entry, raw_texts[entry.id], theme_id_to_node, indices)
        for dst in ref_targets:
            if (entry.id, dst) not in direct_pairs:
                _add_edge(entry.id, dst, "ref")

    return {
        "config": eff_cfg,
        "entries": entry_map,
        "nodes": node_map,
        "edges": edges,
        "raw_texts": raw_texts,
        "bodies": bodies,
    }


def scan_knowledge_graph(scope: str = "all") -> Dict[str, Any]:
    """지정된 범위(all/vault/theme/skill/deliverable 등)의 마크다운 지식 그래프를 스캔합니다."""
    full = _build_full_graph()
    all_nodes_map: Dict[str, Dict[str, Any]] = full["nodes"]
    all_edges: List[Dict[str, str]] = full["edges"]

    scope_norm = (scope or "all").strip().lower() or "all"
    scope_counts: Dict[str, int] = {
        "all": len(all_nodes_map),
        "vault": 0,
        "theme": 0,
        "archive": 0,
        "skill": 0,
        "deliverable": 0,
    }
    for n in all_nodes_map.values():
        sk = n["source_kind"]
        if sk in ("vault", "notes"):
            scope_counts["vault"] += 1
        elif sk in scope_counts:
            scope_counts[sk] += 1

    filtered_map: Dict[str, Dict[str, Any]] = {
        nid: dict(node)
        for nid, node in all_nodes_map.items()
        if _matches_scope(node, scope_norm)
    }

    filtered_edges: List[Dict[str, str]] = [
        dict(e)
        for e in all_edges
        if e["source"] in filtered_map and e["target"] in filtered_map
    ]

    for e in filtered_edges:
        filtered_map[e["source"]]["out_degree"] += 1
        filtered_map[e["target"]]["in_degree"] += 1
    for node in filtered_map.values():
        node["degree"] = node["in_degree"] + node["out_degree"]

    nodes_list = sorted(filtered_map.values(), key=lambda n: (-n["degree"], n["id"].lower()))

    group_counts: Counter[str] = Counter()
    tag_counter: Counter[str] = Counter()
    for node in nodes_list:
        group_counts[node["group"]] += 1
        for tag in node["tags"]:
            tag_counter[tag] += 1

    groups_payload: Dict[str, Dict[str, Any]] = {}
    group_colors: Dict[str, str] = {}
    for gkey, gcnt in sorted(group_counts.items(), key=lambda kv: (-kv[1], kv[0])):
        ginfo = _group_info(gkey)
        groups_payload[gkey] = {
            "label": ginfo["label"],
            "color": ginfo["color"],
            "count": gcnt,
        }
        group_colors[gkey] = ginfo["color"]

    sorted_tags = sorted(tag_counter.items(), key=lambda kv: (-kv[1], kv[0].lower()))
    tags_list = [{"tag": t, "count": c} for t, c in sorted_tags]
    tag_counts_dict = {t: c for t, c in sorted_tags}

    return {
        "ok": True,
        "scope": scope_norm,
        "config": full["config"],
        "nodes": nodes_list,
        "edges": filtered_edges,
        "groups": groups_payload,
        "group_colors": group_colors,
        "tags": tags_list,
        "tag_counts": tag_counts_dict,
        "scope_counts": scope_counts,
        "stats": {
            "node_count": len(nodes_list),
            "edge_count": len(filtered_edges),
            "tag_count": len(tags_list),
            "editable_count": sum(1 for n in nodes_list if n["editable"]),
        },
    }


# =============================================================================
# 4. Single Note Reader
# =============================================================================

def _resolve_fallback_note_path(note_id: str) -> Optional[_SourceEntry]:
    """스캔 상한(예: deliverables 120개 초과) 등에 포함되지 않은 허용 루트 내 .md 경로를 안전하게 해석합니다."""
    norm = (note_id or "").strip().replace("\\", "/").lstrip("/")
    if not norm or "\x00" in norm:
        return None
    parts = PurePosixPath(norm).parts
    if any(part in ("..", "") for part in parts):
        return None

    candidates: List[Tuple[Path, str, str, str, bool]] = []
    if norm.startswith("catalog-skill/"):
        sub = norm[len("catalog-skill/") :]
        candidates.append((DESIGN_CATALOG_DIR / "SKILL" / sub, norm, "theme", "theme", True))
    elif norm.startswith("catalog-archive/"):
        sub = norm[len("catalog-archive/") :]
        candidates.append((DESIGN_CATALOG_DIR / "archive_projects" / sub, norm, "archive", "archive", True))
    elif norm.startswith("agent-skill/"):
        sub = norm[len("agent-skill/") :]
        candidates.append((ROOT / ".agents" / "skills" / sub, norm, "skill", "skill", True))
    elif norm.startswith("deliverables/"):
        sub = norm[len("deliverables/") :]
        candidates.append((DELIVERABLES_DIR / sub, norm, "deliverable", "deliverable", True))
    else:
        group = parts[1] if (parts[0] == "vault" and len(parts) >= 3) else (parts[0] if len(parts) >= 2 else "notes")
        sk = "vault" if parts[0] == "vault" else "notes"
        candidates.append((KNOWLEDGE_DIR / norm, norm, group, sk, True))

    root_map = {
        "theme": (DESIGN_CATALOG_DIR / "SKILL").resolve(),
        "archive": (DESIGN_CATALOG_DIR / "archive_projects").resolve(),
        "skill": (ROOT / ".agents" / "skills").resolve(),
        "deliverable": DELIVERABLES_DIR.resolve(),
        "vault": KNOWLEDGE_DIR.resolve(),
        "notes": KNOWLEDGE_DIR.resolve(),
    }

    for target_path, canonical_id, group, sk, editable in candidates:
        allowed_root = root_map[sk]
        if not allowed_root.is_dir():
            continue
        try:
            resolved = target_path.resolve()
        except OSError:
            continue
        if not resolved.is_relative_to(allowed_root):
            continue
        if resolved.is_file() and resolved.suffix.lower() == ".md":
            return _SourceEntry(
                id=canonical_id,
                abs_path=resolved,
                group=group,
                source_kind=sk,
                editable=editable,
                virtual_aliases=(canonical_id,),
            )
    return None


def _compact_link_item(node: Dict[str, Any], kind: str) -> Dict[str, Any]:
    return {
        "id": node["id"],
        "title": node["title"],
        "group": node["group"],
        "group_label": node["group_label"],
        "color": node["color"],
        "source_kind": node["source_kind"],
        "kind": kind,
    }


def _compute_related_notes(
    target_node: Dict[str, Any],
    all_nodes: Dict[str, Dict[str, Any]],
    excluded_ids: Set[str],
    limit: int = 6,
) -> List[Dict[str, Any]]:
    target_tags = {t.lower(): t for t in target_node.get("tags") or []}
    target_group = target_node.get("group")
    target_kind = target_node.get("source_kind")

    scored: List[Tuple[float, Dict[str, Any], List[str]]] = []
    for nid, cand in all_nodes.items():
        if nid in excluded_ids:
            continue
        cand_tags_low = {t.lower() for t in (cand.get("tags") or [])}
        shared_low = sorted(t for t in target_tags if t in cand_tags_low)
        shared_display = [target_tags[t] for t in shared_low]

        score = len(shared_display) * 3.0
        if cand.get("group") == target_group:
            score += 2.0
        if cand.get("source_kind") == target_kind:
            score += 0.5
        if score <= 0.5 and not shared_display and cand.get("group") != target_group:
            continue

        # Slight tie-break boost for better-connected notes
        score += min(float(cand.get("degree") or 0), 10.0) * 0.05
        scored.append((score, cand, shared_display))

    scored.sort(key=lambda item: (-item[0], item[1]["id"].lower()))
    out: List[Dict[str, Any]] = []
    for score, cand, shared in scored[:limit]:
        out.append(
            {
                "id": cand["id"],
                "title": cand["title"],
                "group": cand["group"],
                "group_label": cand["group_label"],
                "color": cand["color"],
                "source_kind": cand["source_kind"],
                "summary": cand["summary"],
                "tags": cand["tags"],
                "shared_tags": shared,
                "score": round(score, 2),
            }
        )
    return out


def get_kb_note(note_id: str) -> Optional[Dict[str, Any]]:
    """단일 노트의 본문·프론트매터·목차(TOC)·발신/역방향 링크·연관 노트를 반환합니다."""
    raw_id = unquote(str(note_id or "")).strip().replace("\\", "/").lstrip("/")
    if not raw_id or "\x00" in raw_id:
        return None
    parts = PurePosixPath(raw_id).parts
    if any(p in ("..", "") for p in parts):
        return None

    full = _build_full_graph()
    all_nodes: Dict[str, Dict[str, Any]] = full["nodes"]
    all_edges: List[Dict[str, str]] = full["edges"]
    entries: Dict[str, _SourceEntry] = full["entries"]
    raw_texts: Dict[str, str] = full["raw_texts"]
    bodies: Dict[str, str] = full["bodies"]

    # Populate global degrees for related tie-breaking
    for e in all_edges:
        if e["source"] in all_nodes and e["target"] in all_nodes:
            all_nodes[e["source"]]["out_degree"] += 1
            all_nodes[e["target"]]["in_degree"] += 1
    for n in all_nodes.values():
        n["degree"] = n["in_degree"] + n["out_degree"]

    canonical_id: Optional[str] = raw_id if raw_id in all_nodes else None
    if canonical_id is None:
        low_map = {nid.lower(): nid for nid in all_nodes}
        canonical_id = low_map.get(raw_id.lower())

    if canonical_id is None:
        fb_entry = _resolve_fallback_note_path(raw_id)
        if fb_entry is None:
            return None
        try:
            raw_md = fb_entry.abs_path.read_text(encoding="utf-8", errors="replace")
            st = fb_entry.abs_path.stat()
            mtime = round(st.st_mtime, 3)
        except OSError:
            return None
        fm, body = _parse_yaml_frontmatter(raw_md)
        fm_tags = fm.get("tags") if isinstance(fm.get("tags"), list) else []
        merged_tags = _normalize_tags(list(fm_tags) + _extract_inline_tags(body))
        title = _extract_title(fm, body, fb_entry.abs_path.stem)
        ginfo = _group_info(fb_entry.group)
        node_info = {
            "id": fb_entry.id,
            "title": title,
            "group": fb_entry.group,
            "group_label": ginfo["label"],
            "color": ginfo["color"],
            "source_kind": fb_entry.source_kind,
            "editable": fb_entry.editable,
            "tags": merged_tags,
            "frontmatter": fm,
            "summary": _extract_summary(fm, body),
            "word_count": len(re.findall(r"\S+", body)),
            "mtime": mtime,
        }
        related = _compute_related_notes(node_info, all_nodes, {fb_entry.id}, limit=6)
        return {
            "ok": True,
            "id": fb_entry.id,
            "title": title,
            "group": fb_entry.group,
            "group_label": ginfo["label"],
            "color": ginfo["color"],
            "source_kind": fb_entry.source_kind,
            "editable": fb_entry.editable,
            "deletable": fb_entry.source_kind in ("vault", "notes") and fb_entry.id.lower() != "vault/index.md",
            "abs_path": str(fb_entry.abs_path),
            "frontmatter": fm,
            "tags": merged_tags,
            "summary": node_info["summary"],
            "content": body,
            "raw_markdown": raw_md,
            "word_count": node_info["word_count"],
            "mtime": mtime,
            "toc": _extract_toc(body),
            "outlinks": [],
            "backlinks": [],
            "related": related,
        }

    node = all_nodes[canonical_id]
    entry = entries[canonical_id]
    raw_md = raw_texts[canonical_id]
    body = bodies[canonical_id]

    outlinks: List[Dict[str, Any]] = []
    seen_out: Set[str] = set()
    backlinks: List[Dict[str, Any]] = []
    seen_back: Set[str] = set()

    for edge in all_edges:
        src, dst, kind = edge["source"], edge["target"], edge["kind"]
        if src == canonical_id and dst in all_nodes and dst not in seen_out:
            seen_out.add(dst)
            outlinks.append(_compact_link_item(all_nodes[dst], kind))
        elif dst == canonical_id and src in all_nodes and src not in seen_back:
            seen_back.add(src)
            backlinks.append(_compact_link_item(all_nodes[src], kind))

    outlinks.sort(key=lambda x: x["id"].lower())
    backlinks.sort(key=lambda x: x["id"].lower())

    excluded = {canonical_id} | seen_out | seen_back
    related = _compute_related_notes(node, all_nodes, excluded, limit=6)

    return {
        "ok": True,
        "id": canonical_id,
        "title": node["title"],
        "group": node["group"],
        "group_label": node["group_label"],
        "color": node["color"],
        "source_kind": node["source_kind"],
        "editable": node["editable"],
        "deletable": bool(node.get("deletable", False)),
        "abs_path": str(entry.abs_path),
        "frontmatter": node["frontmatter"],
        "tags": node["tags"],
        "summary": node["summary"],
        "content": body,
        "raw_markdown": raw_md,
        "word_count": node["word_count"],
        "mtime": node["mtime"],
        "toc": _extract_toc(body),
        "outlinks": outlinks,
        "backlinks": backlinks,
        "related": related,
    }


# =============================================================================
# 5. Editable Note CRUD & Vault Sync (KNOWLEDGE_DIR Only)
# =============================================================================

def _resolve_editable_note_path(
    rel_path: str,
    default_notes_dir: bool = True,
    allow_external_existing: bool = True,
) -> Tuple[Optional[Path], str, Optional[str]]:
    raw = unquote(str(rel_path or "")).strip()
    if not raw or "\x00" in raw:
        return None, "", "노트 경로가 비어 있거나 올바르지 않습니다."
    if raw.startswith("\\\\") or re.match(r"^[A-Za-z]:", raw):
        return None, "", "절대 경로나 드라이브 문자는 허용되지 않습니다."

    norm = raw.replace("\\", "/")
    while norm.startswith("./"):
        norm = norm[2:]
    norm = norm.lstrip("/")
    if not norm or norm.endswith("/"):
        return None, "", "올바른 마크다운 파일 경로를 입력하세요."

    parts = PurePosixPath(norm).parts
    if not parts or any(p in ("..", ".", "") for p in parts):
        return None, "", "허용되지 않은 경로 탐색(..)이 포함되어 있습니다."
    if any(_INVALID_WIN_CHARS_RE.search(p) for p in parts):
        return None, "", "파일 경로에 사용할 수 없는 문자가 포함되어 있습니다."

    if not norm.lower().endswith(".md"):
        norm = f"{norm}.md"

    low_norm = norm.lower()
    if low_norm.startswith(_READONLY_VIRTUAL_PREFIXES):
        if not allow_external_existing:
            return None, "", "외부 레퍼런스 문서는 삭제할 수 없습니다 (knowledge/ 내부 노트만 이동 가능)."
        external_roots = (
            ("catalog-skill/", (DESIGN_CATALOG_DIR / "SKILL").resolve()),
            ("catalog-archive/", (DESIGN_CATALOG_DIR / "archive_projects").resolve()),
            ("agent-skill/", (ROOT / ".agents" / "skills").resolve()),
            ("deliverables/", DELIVERABLES_DIR.resolve()),
        )
        for prefix, allowed_root in external_roots:
            if low_norm.startswith(prefix):
                sub = norm[len(prefix) :]
                if not sub or not allowed_root.is_dir():
                    return None, "", "대상 레퍼런스 디렉터리를 찾을 수 없습니다."
                try:
                    target = (allowed_root / sub).resolve()
                except OSError:
                    return None, "", "문서 경로를 해석할 수 없습니다."
                if not target.is_relative_to(allowed_root) or target == allowed_root:
                    return None, "", "허용된 레퍼런스 폴더 바깥 경로에는 접근할 수 없습니다."
                if target.suffix.lower() != ".md" or not target.is_file():
                    return None, "", "기존에 존재하는 마크다운(.md) 레퍼런스 파일만 수정할 수 있습니다."
                canonical_id = f"{prefix}{target.relative_to(allowed_root).as_posix()}"
                return target, canonical_id, None

    if "/" not in norm and default_notes_dir:
        norm = f"notes/{norm}"

    kb_root = KNOWLEDGE_DIR.resolve()
    try:
        target = (kb_root / norm).resolve()
    except OSError:
        return None, "", "노트 경로를 해석할 수 없습니다."

    if not target.is_relative_to(kb_root) or target == kb_root:
        return None, "", "knowledge 폴더 바깥 경로에는 접근할 수 없습니다."
    if target.suffix.lower() != ".md":
        return None, "", "마크다운(.md) 파일만 저장할 수 있습니다."

    canonical_id = target.relative_to(kb_root).as_posix()
    return target, canonical_id, None


def _atomic_write_utf8(target: Path, content: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(f".{target.name}.tmp")
    try:
        tmp.write_text(content, encoding="utf-8")
        os.replace(tmp, target)
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def save_kb_note(
    rel_path: str,
    raw_markdown: str,
    title: str = "",
    tags: Optional[List[str]] = None,
    mode: str = "",
) -> Dict[str, Any]:
    """워크스페이스 지식베이스 마크다운 문서를 생성(knowledge/ 전용)하거나 수정 저장합니다."""
    target, canonical_id, err = _resolve_editable_note_path(
        rel_path,
        default_notes_dir=True,
        allow_external_existing=True,
    )
    if err or target is None:
        return {"ok": False, "error": err or "잘못된 노트 경로입니다."}

    content = "" if raw_markdown is None else str(raw_markdown)
    clean_title = str(title or "").strip()
    norm_tags = _normalize_tags(tags) if tags is not None else []
    is_create = str(mode or "").strip().lower() == "create" or not target.is_file()

    if is_create and not _has_frontmatter(content) and (clean_title or norm_tags):
        fm_block = _build_frontmatter_block(
            title=clean_title,
            tags=norm_tags,
            updated=_today_ymd(),
        )
        body_clean = content.lstrip("\r\n")
        content = f"{fm_block}\n\n{body_clean}" if body_clean else f"{fm_block}\n"

    with _NOTE_LOCK:
        try:
            _atomic_write_utf8(target, content)
        except OSError as exc:
            return {"ok": False, "error": f"노트 저장 실패: {exc}"}

    note = get_kb_note(canonical_id)
    return {
        "ok": True,
        "id": canonical_id,
        "note": note,
    }


def _update_frontmatter_tags(raw_text: str, tag: str, action: str) -> Tuple[str, bool, List[str]]:
    """기존 YAML 프론트매터의 tags만 안전하게 추가/제거하며 본문 마크다운을 보존합니다."""
    clean_text = (raw_text or "").lstrip("\ufeff")
    clean_tag = str(tag or "").strip().lstrip("#").strip()
    if not clean_tag:
        fm, _ = _parse_yaml_frontmatter(clean_text)
        return clean_text, False, _normalize_tags(fm.get("tags") or [])

    lines = clean_text.splitlines()
    has_trailing_nl = clean_text.endswith("\n")

    if not _has_frontmatter(clean_text):
        if action == "remove":
            return clean_text, False, []
        fm_block = _build_frontmatter_block(tags=[clean_tag])
        body_clean = clean_text.lstrip("\r\n")
        updated_text = f"{fm_block}\n\n{body_clean}" if body_clean else f"{fm_block}\n"
        return updated_text, True, [clean_tag]

    end_idx = 0
    for idx in range(1, len(lines)):
        if lines[idx].strip() in ("---", "..."):
            end_idx = idx
            break

    fm, _ = _parse_yaml_frontmatter(clean_text)
    existing_tags = _normalize_tags(fm.get("tags") or [])
    existing_low = [t.lower() for t in existing_tags]

    changed = False
    if action == "add":
        if clean_tag.lower() not in existing_low:
            new_tags = existing_tags + [clean_tag]
            changed = True
        else:
            new_tags = existing_tags
    else:
        if clean_tag.lower() in existing_low:
            new_tags = [t for t in existing_tags if t.lower() != clean_tag.lower()]
            changed = True
        else:
            new_tags = existing_tags

    if not changed:
        return clean_text, False, new_tags

    fm_inner = lines[1:end_idx]
    body_lines = lines[end_idx + 1 :]

    new_fm_inner: List[str] = []
    i = 0
    replaced_tags = False
    while i < len(fm_inner):
        line = fm_inner[i]
        m = _FM_KEY_RE.match(line)
        if m and m.group(1).strip() == "tags":
            replaced_tags = True
            val = m.group(2).strip()
            if new_tags:
                new_fm_inner.append("tags:")
                for t in new_tags:
                    new_fm_inner.append(f"  - {_yaml_quote_str(t)}")
            else:
                new_fm_inner.append("tags: []")
            i += 1
            if not val or val.startswith("#"):
                while i < len(fm_inner):
                    nxt = fm_inner[i].strip()
                    if not nxt or nxt.startswith("- ") or nxt.startswith("#"):
                        if nxt.startswith("- "):
                            i += 1
                            continue
                        if not nxt:
                            i += 1
                            continue
                    break
            continue
        new_fm_inner.append(line)
        i += 1

    if not replaced_tags and new_tags:
        new_fm_inner.append("tags:")
        for t in new_tags:
            new_fm_inner.append(f"  - {_yaml_quote_str(t)}")

    out_lines = ["---", *new_fm_inner, lines[end_idx], *body_lines]
    out_text = "\n".join(out_lines)
    if has_trailing_nl or not out_text.endswith("\n"):
        out_text += "\n"
    return out_text, True, new_tags


def add_kb_note_tag(rel_path: str, tag: str, action: str = "add") -> Dict[str, Any]:
    """knowledge/ 내 편집 가능한 노트의 프론트매터 태그를 추가하거나 제거합니다."""
    act = (action or "add").strip().lower()
    if act not in ("add", "remove"):
        return {"ok": False, "error": "지원하지 않는 태그 작업입니다 (add 또는 remove만 가능)."}

    clean_tag = str(tag or "").strip().lstrip("#").strip()
    if not clean_tag:
        return {"ok": False, "error": "태그 이름을 입력하세요."}

    # Support resolving plain root note filename if it exists directly under KNOWLEDGE_DIR
    raw_norm = str(rel_path or "").strip().replace("\\", "/").lstrip("/")
    default_notes = True
    if raw_norm and "/" not in raw_norm:
        cand_name = raw_norm if raw_norm.lower().endswith(".md") else f"{raw_norm}.md"
        if (KNOWLEDGE_DIR / cand_name).is_file():
            default_notes = False

    target, canonical_id, err = _resolve_editable_note_path(
        rel_path,
        default_notes_dir=default_notes,
        allow_external_existing=True,
    )
    if err or target is None:
        return {"ok": False, "error": err or "잘못된 노트 경로입니다."}
    if not target.is_file():
        return {"ok": False, "error": f"노트를 찾을 수 없습니다: {canonical_id}"}

    with _NOTE_LOCK:
        try:
            raw_text = target.read_text(encoding="utf-8", errors="replace")
            updated_text, changed, _ = _update_frontmatter_tags(raw_text, clean_tag, act)
            if changed:
                _atomic_write_utf8(target, updated_text)
        except OSError as exc:
            return {"ok": False, "error": f"태그 저장 실패: {exc}"}

    note = get_kb_note(canonical_id)
    tags_out = note["tags"] if note else []
    return {
        "ok": True,
        "id": canonical_id,
        "action": act,
        "changed": changed,
        "tags": tags_out,
        "note": note,
    }


def delete_kb_note(rel_path: str) -> Dict[str, Any]:
    """knowledge/ 내부 노트를 영구 삭제 대신 knowledge/.trash/ 폴더로 안전하게 이동합니다."""
    raw_norm = str(rel_path or "").strip().replace("\\", "/").lstrip("/")
    default_notes = True
    if raw_norm and "/" not in raw_norm:
        cand_name = raw_norm if raw_norm.lower().endswith(".md") else f"{raw_norm}.md"
        if (KNOWLEDGE_DIR / cand_name).is_file():
            default_notes = False

    target, canonical_id, err = _resolve_editable_note_path(
        rel_path,
        default_notes_dir=default_notes,
        allow_external_existing=False,
    )
    if err or target is None:
        return {"ok": False, "error": err or "삭제할 수 없는 노트 경로입니다."}
    if canonical_id.lower() == "vault/index.md":
        return {"ok": False, "error": "루트 인덱스 문서(vault/INDEX.md)는 삭제할 수 없습니다."}
    if not target.is_file():
        return {"ok": False, "error": f"노트를 찾을 수 없습니다: {canonical_id}"}

    trash_dir = (KNOWLEDGE_DIR / ".trash").resolve()
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_flat = canonical_id.replace("/", "__")
    trash_dest = (trash_dir / f"{stamp}_{safe_flat}").resolve()
    if not trash_dest.is_relative_to(trash_dir):
        return {"ok": False, "error": "휴지통 경로가 올바르지 않습니다."}

    with _NOTE_LOCK:
        try:
            trash_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(target), str(trash_dest))
        except OSError as exc:
            return {"ok": False, "error": f"노트 휴지통 이동 실패: {exc}"}

    return {
        "ok": True,
        "id": canonical_id,
        "trashed_to": trash_dest.relative_to(KNOWLEDGE_DIR.resolve()).as_posix(),
        "message": f"{canonical_id} 문서를 knowledge/.trash/ 로 이동했습니다.",
    }


def sync_vault_from_source(source_dir: str = "") -> Dict[str, Any]:
    """원본 볼트(.md 파일들)를 knowledge/vault/로 디렉터리 구조를 유지한 채 동기화합니다(사용자 notes/ 보존)."""
    cfg = load_kb_config()
    eff_src_str = str(source_dir or "").strip() or str(cfg.get("source_vault_dir") or str(DEFAULT_SOURCE_VAULT))
    src_path = Path(eff_src_str)
    if not src_path.is_dir():
        return {"ok": False, "error": f"원본 볼트 경로를 찾을 수 없습니다: {src_path}"}

    src_resolved = src_path.resolve()
    dest_root = (KNOWLEDGE_DIR / "vault").resolve()
    dest_root.mkdir(parents=True, exist_ok=True)

    copied = 0
    updated = 0
    unchanged = 0

    with _NOTE_LOCK:
        for cur, dirs, files in os.walk(src_resolved):
            dirs[:] = sorted(
                d for d in dirs if d not in _IGNORE_DIRS and not d.startswith(".")
            )
            cur_path = Path(cur)
            for fn in sorted(files, key=str.lower):
                if not fn.lower().endswith(".md"):
                    continue
                src_file = (cur_path / fn).resolve()
                if not src_file.is_relative_to(src_resolved):
                    continue
                rel_file = src_file.relative_to(src_resolved)
                dst_file = (dest_root / rel_file).resolve()
                if not dst_file.is_relative_to(dest_root):
                    continue
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                if not dst_file.is_file():
                    shutil.copy2(src_file, dst_file)
                    copied += 1
                else:
                    try:
                        same = (
                            src_file.read_bytes() == dst_file.read_bytes()
                        )
                    except OSError:
                        same = False
                    if same:
                        unchanged += 1
                    else:
                        shutil.copy2(src_file, dst_file)
                        updated += 1

    updates: Dict[str, Any] = {"last_synced_at": _utc_now_iso()}
    if str(source_dir or "").strip():
        updates["source_vault_dir"] = str(src_resolved)
    saved_cfg = save_kb_config(updates)

    total = copied + updated + unchanged
    return {
        "ok": True,
        "source_dir": str(src_resolved),
        "dest_dir": str(dest_root),
        "copied": copied,
        "updated": updated,
        "unchanged": unchanged,
        "total": total,
        "last_synced_at": saved_cfg["last_synced_at"],
        "message": f"볼트 동기화 완료: 신규 {copied} · 갱신 {updated} · 동일 {unchanged} (총 {total}개)",
    }


# =============================================================================
# 6. AI Team Prompt Context Helper
# =============================================================================

def _tokenize_query(query: str) -> List[str]:
    raw_tokens = re.findall(r"[A-Za-z0-9가-힣_-]+", str(query or "").lower())
    out: List[str] = []
    seen: Set[str] = set()
    for tok in raw_tokens:
        tok = tok.strip("-_")
        if len(tok) < 2:
            continue
        variants = [tok]
        if re.search(r"[가-힣]", tok) and len(tok) >= 3:
            stripped = _KO_PARTICLES_RE.sub("", tok)
            if len(stripped) >= 2 and stripped != tok:
                variants.append(stripped)
        for v in variants:
            if v not in seen:
                seen.add(v)
                out.append(v)
    return out


def _compact_excerpt_for_prompt(body: str, max_len: int = 240) -> str:
    lines: List[str] = []
    for _, raw_line in _iter_non_code_lines(body):
        s = raw_line.strip()
        if not s or _HEADING_RE.match(s) or re.match(r"^([-*_])\1{2,}\s*$", s):
            continue
        cleaned = _clean_markdown_inline(re.sub(r"^(?:[-*+]\s+|\d+\.\s+|>\s*)+", "", s))
        if cleaned:
            lines.append(cleaned)
        if len(" ".join(lines)) >= max_len:
            break
    return _truncate_nicely(" ".join(lines), max_len=max_len)


def query_kb_prompt_context(
    query: str,
    max_chars: int = 2200,
    team_id: str = "",
) -> str:
    """질의(한/영 토큰)에 가장 부합하는 지식베이스 노트를 랭킹해 AI 팀 프롬프트용 요약 컨텍스트를 생성합니다."""
    if max_chars <= 0:
        return ""

    cfg = load_kb_config()
    if team_id:
        allowed_teams = set(cfg.get("auto_include_in_teams") or [])
        if team_id not in allowed_teams:
            return ""

    tokens = _tokenize_query(query)
    if not tokens:
        return ""

    full = _build_full_graph(cfg=cfg)
    nodes: Dict[str, Dict[str, Any]] = full["nodes"]
    edges: List[Dict[str, str]] = full["edges"]
    bodies: Dict[str, str] = full["bodies"]
    if not nodes:
        return ""

    for e in edges:
        if e["source"] in nodes and e["target"] in nodes:
            nodes[e["source"]]["out_degree"] += 1
            nodes[e["target"]]["in_degree"] += 1
    for n in nodes.values():
        n["degree"] = n["in_degree"] + n["out_degree"]

    pinned_id = str(cfg.get("pinned_note_id") or "").strip()
    ranked: List[Tuple[float, Dict[str, Any]]] = []

    for nid, node in nodes.items():
        title_low = str(node.get("title") or "").lower()
        tags_low = " ".join(node.get("tags") or []).lower()
        summary_low = str(node.get("summary") or "").lower()
        id_low = nid.lower()
        body_head_low = bodies.get(nid, "")[:1600].lower()

        score = 0.0
        matched_tokens = 0
        for tok in tokens:
            hit = False
            if tok in title_low:
                score += 7.0 if re.search(rf"(?<![a-z0-9가-힣]){re.escape(tok)}(?![a-z0-9가-힣])", title_low) else 5.5
                hit = True
            if tok in tags_low:
                score += 5.0
                hit = True
            if tok in id_low:
                score += 4.0
                hit = True
            if tok in summary_low:
                score += 3.0
                hit = True
            if tok in body_head_low:
                score += 1.5
                hit = True
            if hit:
                matched_tokens += 1

        if matched_tokens == 0:
            continue

        score += matched_tokens * 4.0
        score += min(float(node.get("degree") or 0), 12.0) * 0.25
        if nid == pinned_id:
            score += 1.5
        ranked.append((score, node))

    if not ranked:
        return ""

    ranked.sort(key=lambda item: (-item[0], -item[1]["degree"], item[1]["id"].lower()))

    header = "[📚 지식베이스(KB) 관련 참고 문서 요약]:"
    sections: List[str] = [header]
    cur_len = len(header)

    for _, node in ranked[:6]:
        nid = node["id"]
        tags_str = ", ".join((node.get("tags") or [])[:4]) or "-"
        summary = str(node.get("summary") or "").strip()
        excerpt = _compact_excerpt_for_prompt(bodies.get(nid, ""), max_len=240)

        entry_lines = [f"- **{node['title']}** (`{nid}`, group=`{node['group']}`, tags=`{tags_str}`)"]
        if summary:
            entry_lines.append(f"  요약: {summary}")
        if excerpt and excerpt != summary:
            entry_lines.append(f"  발췌: {excerpt}")
        block = "\n".join(entry_lines)

        sep_len = 1 if sections else 0
        if cur_len + sep_len + len(block) <= max_chars:
            sections.append(block)
            cur_len += sep_len + len(block)
        else:
            remaining = max_chars - cur_len - sep_len
            if remaining >= 80 and len(sections) == 1:
                sections.append(_truncate_nicely(block, max_len=remaining))
            break

    if len(sections) <= 1:
        return ""
    result = "\n".join(sections)
    if len(result) > max_chars:
        result = result[: max_chars - 1].rstrip() + "…"
    return result
