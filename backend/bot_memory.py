"""
자율 AI 봇 프로필 · 장기 메모리 · 실행 이력 · 승인 게이트 영속 저장 모듈
- config/bots/bots.json               : 봇 프로필 마스터 목록
- config/bots/<bot_id>/memory.json    : 봇별 장기 메모리(핵심 사실·요약·선호)
- config/bots/<bot_id>/runs.jsonl     : 봇 실행 로그(JSONL)
- config/bots/<bot_id>/workspace/     : Docker/로컬 공유 워크스페이스
- config/bots/approvals.json          : 고위험/로그인/2FA/CAPTCHA 승인 대기 큐
- knowledge/notes/bot-<id>-memory.md  : 지식베이스 그래프 자동 연동 노트
"""
from __future__ import annotations

import json
import os
import re
import secrets
import threading
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from backend.config_paths import (
    BOTS_DIR,
    BOT_APPROVALS_FILE,
    BOT_PROFILES_DIR,
    KNOWLEDGE_DIR,
    ensure_config_directories,
)

_LOCK = threading.RLock()
BOTS_INDEX_FILE = BOTS_DIR / "bots.json"


def _now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def _safe_bot_id(raw_id: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "-", str(raw_id or "").strip().lower()).strip("-_")
    if not cleaned:
        cleaned = f"bot-{secrets.token_hex(3)}"
    if not cleaned.startswith("bot-"):
        cleaned = f"bot-{cleaned}"
    return cleaned[:48]


def _atomic_write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, path)


def _read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def get_bot_dir(bot_id: str) -> Path:
    bid = _safe_bot_id(bot_id)
    d = BOTS_DIR / bid
    d.mkdir(parents=True, exist_ok=True)
    (d / "workspace").mkdir(parents=True, exist_ok=True)
    (BOT_PROFILES_DIR / bid).mkdir(parents=True, exist_ok=True)
    return d


def _default_starter_bots() -> List[Dict[str, Any]]:
    now = _now_iso()
    return [
        {
            "id": "bot-research-scout",
            "name": "상시 리서치 · 모니터링 봇",
            "role": "웹 브라우징 · 정보 수집 · 지식베이스 정리",
            "system_prompt": (
                "당신은 24시간 스케줄 및 시연 루틴으로 동작하는 자율 AI 워크스테이션 봇입니다. "
                "로그인·2FA·CAPTCHA·외부 발송이 감지되면 우회하지 말고 즉시 사람 승인 게이트로 정지해 제어권을 넘기세요."
            ),
            "linked_employee_id": "31",
            "team_id": "team-core",
            "skills": ["browser-cdp", "routine-replay", "knowledge-memory"],
            "runtime_mode": "auto",
            "llm_provider": "inherit",
            "llm_model": "",
            "llm_base_url": "",
            "start_url": "http://127.0.0.1:8080/design-catalog.html",
            "routine_ids": [],
            "approval_policy": {
                "pause_on_login": True,
                "pause_on_captcha": True,
                "pause_on_external_send": True,
            },
            "status": "IDLE",
            "created_at": now,
            "updated_at": now,
        }
    ]


def _load_bots_index() -> List[Dict[str, Any]]:
    ensure_config_directories()
    with _LOCK:
        if not BOTS_INDEX_FILE.exists():
            starter = _default_starter_bots()
            _atomic_write_json(BOTS_INDEX_FILE, {"schema_version": 1, "bots": starter})
            for b in starter:
                get_bot_dir(b["id"])
                _sync_memory_markdown(b, get_bot_memory(b["id"]))
            return starter
        raw = _read_json(BOTS_INDEX_FILE, {"bots": []})
        bots = raw.get("bots") if isinstance(raw, dict) else raw
        if not isinstance(bots, list):
            return []
        return [dict(b) for b in bots if isinstance(b, dict) and b.get("id")]


def _save_bots_index(bots: List[Dict[str, Any]]) -> None:
    with _LOCK:
        _atomic_write_json(
            BOTS_INDEX_FILE,
            {"schema_version": 1, "updated_at": _now_iso(), "bots": bots},
        )


def list_bots() -> List[Dict[str, Any]]:
    bots = _load_bots_index()
    enriched: List[Dict[str, Any]] = []
    for b in bots:
        bid = b["id"]
        mem = get_bot_memory(bid)
        runs = get_bot_runs(bid, limit=5)
        enriched.append(
            {
                **b,
                "memory_fact_count": len(mem.get("facts") or []),
                "memory_summary": mem.get("summary") or "",
                "recent_runs": runs,
                "workspace_dir": str((get_bot_dir(bid) / "workspace").resolve()),
                "profile_dir": str((BOT_PROFILES_DIR / bid).resolve()),
            }
        )
    return enriched


def get_bot(bot_id: str) -> Optional[Dict[str, Any]]:
    bid = _safe_bot_id(bot_id)
    for b in _load_bots_index():
        if b.get("id") == bid:
            mem = get_bot_memory(bid)
            runs = get_bot_runs(bid, limit=25)
            return {
                **b,
                "memory": mem,
                "recent_runs": runs,
                "workspace_dir": str((get_bot_dir(bid) / "workspace").resolve()),
                "profile_dir": str((BOT_PROFILES_DIR / bid).resolve()),
            }
    return None


def upsert_bot(payload: Dict[str, Any]) -> Dict[str, Any]:
    """자율 봇 프로필을 생성하거나 수정합니다."""
    if not isinstance(payload, dict):
        raise ValueError("유효한 봇 설정 객체가 필요합니다.")
    with _LOCK:
        bots = _load_bots_index()
        raw_id = str(payload.get("id") or "").strip()
        bid = _safe_bot_id(raw_id) if raw_id else f"bot-{secrets.token_hex(3)}"
        existing_idx = next((i for i, b in enumerate(bots) if b.get("id") == bid), -1)
        prev = dict(bots[existing_idx]) if existing_idx >= 0 else {}
        now = _now_iso()

        name = str(payload.get("name") or prev.get("name") or f"자율 봇 {bid}").strip()[:80]
        role = str(payload.get("role") or prev.get("role") or "자율 브라우저 · 스케줄 실행").strip()[:160]
        sys_prompt = str(
            payload.get("system_prompt")
            or prev.get("system_prompt")
            or "로그인/2FA/CAPTCHA가 감지되면 우회하지 말고 사람 승인 게이트로 인계하세요."
        ).strip()[:4000]
        runtime_mode = str(payload.get("runtime_mode") or prev.get("runtime_mode") or "auto").strip().lower()
        if runtime_mode not in ("auto", "docker_novnc", "local_chrome_cdp"):
            runtime_mode = "auto"

        llm_provider = str(payload.get("llm_provider") or prev.get("llm_provider") or "inherit").strip().lower()
        if llm_provider not in ("inherit", "auto_local_first", "lmstudio", "ollama", "office_cli"):
            llm_provider = "inherit"
        llm_model = str(payload["llm_model"] if "llm_model" in payload else prev.get("llm_model") or "").strip()[:180]
        llm_base_url = str(payload["llm_base_url"] if "llm_base_url" in payload else prev.get("llm_base_url") or "").strip()[:300]

        skills_in = payload.get("skills") if "skills" in payload else prev.get("skills", [])
        if isinstance(skills_in, str):
            skills = [s.strip() for s in skills_in.split(",") if s.strip()]
        elif isinstance(skills_in, list):
            skills = [str(s).strip() for s in skills_in if str(s).strip()]
        else:
            skills = []

        rids_in = payload.get("routine_ids") if "routine_ids" in payload else prev.get("routine_ids", [])
        routine_ids = [str(r).strip() for r in (rids_in or []) if str(r).strip()]

        policy_in = payload.get("approval_policy")
        prev_policy = prev.get("approval_policy") if isinstance(prev.get("approval_policy"), dict) else {}
        policy = {
            "pause_on_login": bool(
                (policy_in or {}).get("pause_on_login", prev_policy.get("pause_on_login", True))
                if isinstance(policy_in, dict)
                else prev_policy.get("pause_on_login", True)
            ),
            "pause_on_captcha": bool(
                (policy_in or {}).get("pause_on_captcha", prev_policy.get("pause_on_captcha", True))
                if isinstance(policy_in, dict)
                else prev_policy.get("pause_on_captcha", True)
            ),
            "pause_on_external_send": bool(
                (policy_in or {}).get("pause_on_external_send", prev_policy.get("pause_on_external_send", True))
                if isinstance(policy_in, dict)
                else prev_policy.get("pause_on_external_send", True)
            ),
        }

        if "start_url" in payload:
            eff_start_url = str(payload.get("start_url") or "").strip()[:600]
        elif existing_idx >= 0:
            eff_start_url = str(prev.get("start_url") or "").strip()[:600]
        else:
            eff_start_url = "http://127.0.0.1:8080/design-catalog.html"

        record = {
            "id": bid,
            "name": name,
            "role": role,
            "system_prompt": sys_prompt,
            "linked_employee_id": str(payload.get("linked_employee_id") or prev.get("linked_employee_id") or "31").strip(),
            "team_id": str(payload.get("team_id") or prev.get("team_id") or "team-core").strip(),
            "skills": skills[:15],
            "runtime_mode": runtime_mode,
            "llm_provider": llm_provider,
            "llm_model": llm_model,
            "llm_base_url": llm_base_url,
            "start_url": eff_start_url,
            "routine_ids": routine_ids[:30],
            "approval_policy": policy,
            "status": str(payload.get("status") or prev.get("status") or "IDLE").strip().upper(),
            "created_at": prev.get("created_at") or now,
            "updated_at": now,
        }
        if existing_idx >= 0:
            bots[existing_idx] = record
        else:
            bots.insert(0, record)
        _save_bots_index(bots)
        get_bot_dir(bid)
        _sync_memory_markdown(record, get_bot_memory(bid))
        return get_bot(bid) or record


def set_bot_status(bot_id: str, status: str) -> None:
    bid = _safe_bot_id(bot_id)
    with _LOCK:
        bots = _load_bots_index()
        changed = False
        for b in bots:
            if b.get("id") == bid:
                b["status"] = str(status or "IDLE").strip().upper()
                b["updated_at"] = _now_iso()
                changed = True
                break
        if changed:
            _save_bots_index(bots)


def delete_bot(bot_id: str) -> bool:
    bid = _safe_bot_id(bot_id)
    with _LOCK:
        bots = _load_bots_index()
        filtered = [b for b in bots if b.get("id") != bid]
        if len(filtered) == len(bots):
            return False
        _save_bots_index(filtered)
        return True


def _memory_file(bot_id: str) -> Path:
    return get_bot_dir(bot_id) / "memory.json"


def get_bot_memory(bot_id: str) -> Dict[str, Any]:
    bid = _safe_bot_id(bot_id)
    mfile = _memory_file(bid)
    data = _read_json(
        mfile,
        {
            "bot_id": bid,
            "summary": "",
            "facts": [],
            "preferences": {},
            "last_url": "",
            "updated_at": _now_iso(),
        },
    )
    if not isinstance(data, dict):
        data = {"bot_id": bid, "summary": "", "facts": [], "preferences": {}, "last_url": "", "updated_at": _now_iso()}
    data.setdefault("bot_id", bid)
    data.setdefault("summary", "")
    data.setdefault("facts", [])
    data.setdefault("preferences", {})
    data.setdefault("last_url", "")
    return data


def _sync_memory_markdown(bot_profile: Dict[str, Any], mem: Dict[str, Any]) -> Optional[Path]:
    """지식베이스(knowledge/notes/)에 봇 장기 기억 마크다운 노트를 동기화합니다."""
    try:
        notes_dir = KNOWLEDGE_DIR / "notes"
        notes_dir.mkdir(parents=True, exist_ok=True)
        bid = str(bot_profile.get("id") or mem.get("bot_id") or "bot")
        bname = str(bot_profile.get("name") or bid)
        note_path = notes_dir / f"{bid}-memory.md"
        facts = mem.get("facts") or []
        fact_lines = [
            f"- [{f.get('at', '')}] ({f.get('source', 'bot')}) {f.get('text', '')}"
            for f in facts[-30:]
            if isinstance(f, dict) and f.get("text")
        ]
        if not fact_lines:
            fact_lines = ["- (아직 축적된 장기 메모리 항목이 없습니다)"]
        md = (
            "---\n"
            f"title: \"{bname} 장기 메모리 ({bid})\"\n"
            "tags:\n"
            "  - bot-memory\n"
            "  - autonomous-agent\n"
            f"  - {bid}\n"
            f"updated_at: \"{mem.get('updated_at', _now_iso())}\"\n"
            "---\n\n"
            f"# {bname} (`{bid}`) 장기 메모리\n\n"
            f"- **역할**: {bot_profile.get('role', '-')}\n"
            f"- **런타임 모드**: `{bot_profile.get('runtime_mode', 'auto')}`\n"
            f"- **최근 접속 URL**: {mem.get('last_url') or '-'}\n\n"
            "## 누적 요약\n\n"
            f"{mem.get('summary') or '작업 수행 결과와 학습 내용이 여기에 자동 누적됩니다.'}\n\n"
            "## 기억 항목 (최근 30건)\n\n"
            + "\n".join(fact_lines)
            + "\n"
        )
        note_path.write_text(md, encoding="utf-8")
        return note_path
    except Exception:
        return None


def append_bot_memory(
    bot_id: str,
    fact: str = "",
    summary: Optional[str] = None,
    source: str = "manual",
    last_url: Optional[str] = None,
) -> Dict[str, Any]:
    bid = _safe_bot_id(bot_id)
    with _LOCK:
        mem = get_bot_memory(bid)
        clean_fact = str(fact or "").strip()
        if clean_fact:
            facts = list(mem.get("facts") or [])
            facts.append(
                {
                    "id": f"mem-{int(time.time()*1000)%1000000}",
                    "text": clean_fact[:1200],
                    "source": str(source or "manual")[:40],
                    "at": _now_iso(),
                }
            )
            mem["facts"] = facts[-100:]
        if summary is not None:
            mem["summary"] = str(summary).strip()[:3000]
        if last_url:
            mem["last_url"] = str(last_url).strip()[:600]
        mem["updated_at"] = _now_iso()
        _atomic_write_json(_memory_file(bid), mem)
        profile = next((b for b in _load_bots_index() if b.get("id") == bid), {"id": bid, "name": bid})
        note_path = _sync_memory_markdown(profile, mem)
        return {**mem, "knowledge_note": str(note_path) if note_path else ""}


def clear_bot_memory(bot_id: str) -> Dict[str, Any]:
    bid = _safe_bot_id(bot_id)
    with _LOCK:
        mem = {
            "bot_id": bid,
            "summary": "",
            "facts": [],
            "preferences": {},
            "last_url": "",
            "updated_at": _now_iso(),
        }
        _atomic_write_json(_memory_file(bid), mem)
        profile = next((b for b in _load_bots_index() if b.get("id") == bid), {"id": bid, "name": bid})
        _sync_memory_markdown(profile, mem)
        return mem


def append_bot_run(bot_id: str, entry: Dict[str, Any]) -> Dict[str, Any]:
    bid = _safe_bot_id(bot_id)
    runs_path = get_bot_dir(bid) / "runs.jsonl"
    rec = {
        "run_id": str(entry.get("run_id") or f"run-{int(time.time()*1000)%1000000}"),
        "trigger": str(entry.get("trigger") or "manual"),
        "status": str(entry.get("status") or "DONE"),
        "summary": str(entry.get("summary") or "")[:1200],
        "target_url": str(entry.get("target_url") or "")[:400],
        "routine_id": str(entry.get("routine_id") or ""),
        "approval_id": str(entry.get("approval_id") or ""),
        "llm_engine": str(entry.get("llm_engine") or "")[:120],
        "llm_seconds": float(entry.get("llm_seconds") or 0.0),
        "started_at": str(entry.get("started_at") or _now_iso()),
        "finished_at": str(entry.get("finished_at") or _now_iso()),
    }
    with _LOCK:
        with runs_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def get_bot_runs(bot_id: str, limit: int = 30) -> List[Dict[str, Any]]:
    bid = _safe_bot_id(bot_id)
    runs_path = get_bot_dir(bid) / "runs.jsonl"
    if not runs_path.exists():
        return []
    rows: List[Dict[str, Any]] = []
    try:
        for line in runs_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                if isinstance(obj, dict):
                    rows.append(obj)
            except Exception:
                continue
    except Exception:
        return []
    return list(reversed(rows[-max(1, min(limit, 200)):]))


def build_bot_prompt_context(bot_id: str) -> str:
    bot = get_bot(bot_id)
    if not bot:
        return ""
    mem = bot.get("memory") or {}
    facts = [f.get("text", "") for f in (mem.get("facts") or [])[-8:] if isinstance(f, dict) and f.get("text")]
    parts = [
        f"[자율 봇 프로필] {bot.get('name')} ({bot.get('id')}) — {bot.get('role')}",
        f"지시사항: {bot.get('system_prompt', '')}",
    ]
    if mem.get("summary"):
        parts.append(f"장기 기억 요약: {mem['summary']}")
    if facts:
        parts.append("최근 학습 메모리:\n" + "\n".join(f"- {x}" for x in facts))
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# 승인 게이트 큐 (로그인 · 2FA · CAPTCHA · 외부 발송)
# ---------------------------------------------------------------------------

def _load_approvals() -> List[Dict[str, Any]]:
    ensure_config_directories()
    raw = _read_json(BOT_APPROVALS_FILE, {"approvals": []})
    items = raw.get("approvals") if isinstance(raw, dict) else raw
    return [dict(x) for x in (items or []) if isinstance(x, dict)]


def _save_approvals(items: List[Dict[str, Any]]) -> None:
    _atomic_write_json(
        BOT_APPROVALS_FILE,
        {"schema_version": 1, "updated_at": _now_iso(), "approvals": items[:200]},
    )


def list_approvals(status: str = "all", bot_id: Optional[str] = None) -> List[Dict[str, Any]]:
    items = _load_approvals()
    st = str(status or "all").strip().upper()
    out = []
    for item in items:
        if st != "ALL" and str(item.get("status") or "").upper() != st:
            continue
        if bot_id and str(item.get("bot_id") or "") != _safe_bot_id(bot_id):
            continue
        out.append(item)
    return out


def create_approval_request(
    bot_id: str,
    reason: str,
    gate_type: str = "human_gate",
    action_desc: str = "",
    target_url: str = "",
    run_id: str = "",
    screenshot_b64: str = "",
    resume_payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    bid = _safe_bot_id(bot_id)
    apr_id = f"apr-{secrets.token_hex(3)}"
    item = {
        "id": apr_id,
        "bot_id": bid,
        "status": "PENDING",
        "gate_type": str(gate_type or "human_gate"),
        "reason": str(reason or "사람의 직접 제어 또는 승인이 필요합니다.")[:600],
        "action_desc": str(action_desc or "")[:400],
        "target_url": str(target_url or "")[:600],
        "run_id": str(run_id or ""),
        "screenshot_b64": str(screenshot_b64 or "")[:1200000],
        "resume_payload": resume_payload if isinstance(resume_payload, dict) else {},
        "created_at": _now_iso(),
        "resolved_at": "",
        "resolved_by": "",
        "feedback": "",
    }
    with _LOCK:
        items = _load_approvals()
        items.insert(0, item)
        _save_approvals(items)
        set_bot_status(bid, "AWAITING_APPROVAL")
    return item


def resolve_approval_request(
    approval_id: str,
    decision: str = "approve",
    feedback: str = "",
    resolved_by: str = "web",
) -> Optional[Dict[str, Any]]:
    aid = str(approval_id or "").strip()
    dec = "APPROVED" if str(decision or "approve").lower() in ("approve", "approved", "resume", "ok", "yes") else "REJECTED"
    with _LOCK:
        items = _load_approvals()
        target = next((x for x in items if x.get("id") == aid), None)
        if not target:
            return None
        target["status"] = dec
        target["resolved_at"] = _now_iso()
        target["resolved_by"] = str(resolved_by or "web")[:40]
        target["feedback"] = str(feedback or "")[:400]
        _save_approvals(items)
        bid = str(target.get("bot_id") or "")
        if bid:
            still_pending = any(
                x.get("bot_id") == bid and x.get("status") == "PENDING"
                for x in items
            )
            if not still_pending:
                set_bot_status(bid, "IDLE")
            append_bot_memory(
                bid,
                fact=f"승인 게이트 {aid} {dec} ({resolved_by}): {target.get('reason', '')}",
                source="approval_gate",
                last_url=target.get("target_url") or None,
            )
        return dict(target)
