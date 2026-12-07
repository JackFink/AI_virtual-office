"""
VINCO Executive Secretary (`SECRETARY` orgRank) Manager
- Supports multiple employees designated with `orgRank == "SECRETARY"` (no separate room required).
- Two configurable dispatch modes persisted in `config/cli/secretary_settings.json`:
  1. `plan_confirm` (DEFAULT): Secretary drafts a structured multi-team dispatch proposal card first
     and waits for user confirmation (`POST /ops/secretary/confirm` or verbal approval) before launching missions.
  2. `auto_dispatch`: Immediately dispatches the planned team mission(s) and reports back results upon completion.
- Preserves 100% of direct employee chat (`/ops/office-talk`) and manual team controls (`/chat`).
"""
from __future__ import annotations

import json
import os
import re
import secrets
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from typing import Any, Callable, Dict, List, Optional, Tuple

from backend.part_roles import (
    load_part_roles_config,
    resolve_canonical_part_role,
    save_part_roles_config,
)
from backend.relationship_manager import (
    _load_raw_chars,
    _load_teams_doc,
    _norm_id,
    _save_raw_chars,
    build_relationship_roster,
    set_employee_hand_raised,
)
from backend.team_manager import assign_member_to_team

ROOT_DIR = Path(__file__).resolve().parent.parent
SECRETARY_SETTINGS_PATH = ROOT_DIR / "config" / "cli" / "secretary_settings.json"
SECRETARY_PROPOSALS_PATH = ROOT_DIR / "config" / "runtime" / "secretary_proposals.json"
SECRETARY_REPORTS_PATH = ROOT_DIR / "config" / "runtime" / "secretary_reports.json"

_SEC_LOCK = threading.RLock()

VALID_DISPATCH_MODES = ("plan_confirm", "auto_dispatch")

DEFAULT_SECRETARY_SETTINGS: Dict[str, Any] = {
    "dispatch_mode": "plan_confirm",  # "plan_confirm" (기획안 확인 후 발주, 기본) | "auto_dispatch" (즉시 발주·결과보고)
    "primary_secretary_id": "",       # 비어 있으면 SECRETARY 직급 직원 중 첫 번째 자동 선택
    "voice_route_to_secretary": True, # 호출어 음성 인식을 전담 비서 창으로 우선 연결
    "auto_brief_completed": True,     # 팀 미션 결재 대기/완료 시 비서 요약 브리핑 활성화
}

_QUICK_APPROVE_RE = re.compile(
    r"^(응|네|예|좋아|오케이|ok|okay|승인|승인해|승인할게|발주|발주해|발주넣어|진행|진행해|진행시켜|그대로\s*진행|그대로\s*해|확인했어\s*진행해)[.!?\s]*$",
    re.IGNORECASE,
)
_QUICK_CANCEL_RE = re.compile(
    r"^(취소|취소해|보류|하지마|하지\s*마|멈춰\s*취소)[.!?\s]*$",
    re.IGNORECASE,
)
_STATUS_QUERY_RE = re.compile(
    r"(진행\s*상황|진행\s*현황|현재\s*상황|현황\s*알려|현황\s*보고|뭐\s*하고\s*있|손\s*든|결재\s*대기|보고\s*대기|브리핑해)",
    re.IGNORECASE,
)
_REPORT_REQUEST_RE = re.compile(
    r"(산출물\s*보고서|종합\s*보고서|결과\s*보고서|완료\s*보고서|보고서\s*보여|보고서\s*열어|보고서\s*작성|산출물\s*보여|파일\s*링크|결과물\s*파일|mission-\d{6})",
    re.IGNORECASE,
)


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _list_workspace_skills_summary() -> str:
    """Reads ROOT_DIR/.agents/skills/*/SKILL.md and summarizes skill name + description (140 chars) for planner_prompt."""
    skills_dir = ROOT_DIR / ".agents" / "skills"
    if not skills_dir.is_dir():
        return "- (설치된 워크스페이스 스킬 없음)"
    lines: List[str] = []
    for child in sorted(skills_dir.iterdir(), key=lambda p: p.name.lower()):
        if not child.is_dir():
            continue
        md_path = child / "SKILL.md"
        if not md_path.is_file():
            continue
        try:
            raw = md_path.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        skill_id = child.name.strip()
        desc_txt = ""
        fm_match = re.match(r"\A---\r?\n(.*?)\r?\n---", raw, flags=re.DOTALL)
        if fm_match:
            fm = fm_match.group(1)
            name_m = re.search(r"(?m)^name:\s*(.+)$", fm)
            if name_m:
                cand_name = name_m.group(1).strip().strip("\"'")
                if cand_name:
                    skill_id = cand_name
            desc_m = re.search(r"(?ms)^description:\s*(?:[>|][-+]?\s*\r?\n((?:[ \t]+.+\r?\n?)+)|(.+))$", fm)
            if desc_m:
                raw_desc = desc_m.group(1) or desc_m.group(2) or ""
                desc_txt = re.sub(r"\s+", " ", raw_desc).strip().strip("\"'")
        if not desc_txt:
            body = re.sub(r"\A---\r?\n.*?\r?\n---\r?\n*", "", raw, count=1, flags=re.DOTALL).strip()
            desc_txt = next((ln.lstrip("#*- ").strip() for ln in body.splitlines() if ln.strip()), "")
        lines.append(f"- `{skill_id}`: {desc_txt[:140]}")
    return "\n".join(lines) if lines else "- (설치된 워크스페이스 스킬 없음)"


def load_secretary_settings() -> Dict[str, Any]:
    with _SEC_LOCK:
        merged = dict(DEFAULT_SECRETARY_SETTINGS)
        if SECRETARY_SETTINGS_PATH.exists():
            try:
                raw = json.loads(SECRETARY_SETTINGS_PATH.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    mode = str(raw.get("dispatch_mode") or "plan_confirm").strip().lower()
                    if mode in VALID_DISPATCH_MODES:
                        merged["dispatch_mode"] = mode
                    prim = str(raw.get("primary_secretary_id") or "").strip()
                    merged["primary_secretary_id"] = _norm_id(prim) if prim else ""
                    if "voice_route_to_secretary" in raw:
                        merged["voice_route_to_secretary"] = bool(raw["voice_route_to_secretary"])
                    if "auto_brief_completed" in raw:
                        merged["auto_brief_completed"] = bool(raw["auto_brief_completed"])
            except Exception:
                pass
        return merged


def save_secretary_settings(patch: Dict[str, Any]) -> Dict[str, Any]:
    with _SEC_LOCK:
        cur = load_secretary_settings()
        if "dispatch_mode" in patch and patch["dispatch_mode"] is not None:
            m = str(patch["dispatch_mode"]).strip().lower()
            if m in VALID_DISPATCH_MODES:
                cur["dispatch_mode"] = m
        if "primary_secretary_id" in patch:
            raw_p = str(patch.get("primary_secretary_id") or "").strip()
            cur["primary_secretary_id"] = _norm_id(raw_p) if raw_p else ""
        if "voice_route_to_secretary" in patch and patch["voice_route_to_secretary"] is not None:
            cur["voice_route_to_secretary"] = bool(patch["voice_route_to_secretary"])
        if "auto_brief_completed" in patch and patch["auto_brief_completed"] is not None:
            cur["auto_brief_completed"] = bool(patch["auto_brief_completed"])

        SECRETARY_SETTINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
        tmp = SECRETARY_SETTINGS_PATH.with_suffix(".tmp")
        tmp.write_text(json.dumps(cur, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, SECRETARY_SETTINGS_PATH)
        return cur


def _load_proposals() -> List[Dict[str, Any]]:
    with _SEC_LOCK:
        if SECRETARY_PROPOSALS_PATH.exists():
            try:
                raw = json.loads(SECRETARY_PROPOSALS_PATH.read_text(encoding="utf-8"))
                if isinstance(raw, list):
                    return [p for p in raw if isinstance(p, dict)]
            except Exception:
                pass
        return []


def _save_proposals(proposals: List[Dict[str, Any]]) -> None:
    with _SEC_LOCK:
        trimmed = proposals[:40]
        SECRETARY_PROPOSALS_PATH.parent.mkdir(parents=True, exist_ok=True)
        tmp = SECRETARY_PROPOSALS_PATH.with_suffix(".tmp")
        tmp.write_text(json.dumps(trimmed, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, SECRETARY_PROPOSALS_PATH)


def list_secretaries(raw_chars: Optional[Dict[str, Dict[str, Any]]] = None) -> List[Dict[str, Any]]:
    chars = raw_chars if raw_chars is not None else _load_raw_chars()
    roster = build_relationship_roster(chars)
    out: List[Dict[str, Any]] = []
    for cid in sorted(chars.keys()):
        c = chars[cid]
        rk = str(c.get("orgRank") or "").upper().strip()
        if rk == "SECRETARY":
            r_info = roster.get(cid) or {}
            out.append(
                {
                    "id": cid,
                    "name": str(c.get("name") or f"비서 #{cid}"),
                    "floor": str(c.get("floor") or "1F"),
                    "triadRole": str(c.get("triadRole") or "PART_STRUCTURE"),
                    "orgRank": "SECRETARY",
                    "cliProvider": str(c.get("cliProvider") or "antigravity_sdk"),
                    "cliModel": str(c.get("cliModel") or ""),
                    "voiceProfile": str(c.get("voiceProfile") or ""),
                    "teamIds": r_info.get("teamIds") or [],
                    "teamNames": r_info.get("teamNames") or [],
                }
            )
    return out


def resolve_active_secretary(
    requested_secretary_id: Optional[str] = None,
    raw_chars: Optional[Dict[str, Dict[str, Any]]] = None,
) -> Tuple[Dict[str, Any], bool]:
    """
    Returns `(secretary_char_dict, is_designated_secretary)`.
    Supports multiple secretaries; falls back to `primary_secretary_id`, first `SECRETARY`, or `#01` if none designated yet.
    """
    chars = raw_chars if raw_chars is not None else _load_raw_chars()
    secs = list_secretaries(chars)
    cfg = load_secretary_settings()

    req_id = _norm_id(requested_secretary_id) if requested_secretary_id else ""
    if req_id and req_id in chars:
        c = dict(chars[req_id])
        c["id"] = req_id
        return c, (str(c.get("orgRank") or "").upper().strip() == "SECRETARY")

    prim_id = cfg.get("primary_secretary_id") or ""
    if prim_id and any(s["id"] == prim_id for s in secs):
        c = dict(chars[prim_id])
        c["id"] = prim_id
        return c, True

    if secs:
        first_id = secs[0]["id"]
        c = dict(chars[first_id])
        c["id"] = first_id
        return c, True

    fallback_id = "01" if "01" in chars else (sorted(chars.keys())[0] if chars else "01")
    c = dict(chars.get(fallback_id) or {"id": fallback_id, "name": "전담 비서 AI", "triadRole": "LEAD", "orgRank": "SECRETARY"})
    c["id"] = fallback_id
    return c, False


def get_secretary_overview_payload(active_missions: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
    chars = _load_raw_chars()
    secs = list_secretaries(chars)
    cfg = load_secretary_settings()
    active_sec, is_designated = resolve_active_secretary(None, chars)
    proposals = _load_proposals()
    pending = [p for p in proposals if p.get("status") == "PENDING_CONFIRM"]

    awaiting_missions: List[Dict[str, Any]] = []
    running_missions: List[Dict[str, Any]] = []
    completed_missions: List[Dict[str, Any]] = []
    if isinstance(active_missions, list):
        for m in active_missions:
            st = str(m.get("status") or "").upper()
            item = {
                "mission_id": m.get("mission_id"),
                "goal": m.get("goal"),
                "team_id": m.get("team_id"),
                "team_name": m.get("team_name"),
                "status": st,
                "updated_at": m.get("updated_at") or "",
            }
            if st == "AWAITING_APPROVAL":
                awaiting_missions.append(item)
                completed_missions.append(item)
            elif st == "RUNNING":
                running_missions.append(item)
            elif st == "DONE":
                completed_missions.append(item)

    hand_raised_list = [
        {"id": cid, "name": c.get("name"), "note": c.get("handRaisedNote") or ""}
        for cid, c in sorted(chars.items())
        if c.get("handRaised")
    ]

    return {
        "ok": True,
        "settings": cfg,
        "secretaries": secs,
        "active_secretary": {
            "id": active_sec["id"],
            "name": active_sec.get("name") or f"#{active_sec['id']}",
            "is_designated": is_designated,
            "voiceProfile": active_sec.get("voiceProfile") or "",
        },
        "pending_proposals": pending[:10],
        "recent_proposals": proposals[:12],
        "awaiting_missions": awaiting_missions,
        "running_missions": running_missions,
        "completed_missions": completed_missions[:10],
        "hand_raised_employees": hand_raised_list,
    }


def _score_teams_heuristic(text: str, teams: List[Dict[str, Any]], active_team_id: str) -> List[Dict[str, Any]]:
    q = text.lower()
    q_compact = re.sub(r"\s+", "", q)

    keyword_hints: Dict[str, List[str]] = {
        "유투브": ["유투브", "유튜브", "플리", "플레이리스트", "뮤직", "음악", "노래", "선곡", "bgm", "썸네일", "채널"],
        "블로그": ["블로그", "네이버", "포스팅", "글쓰기", "원고", "sns", "홍보글", "콘텐츠", "마케팅", "키워드", "서이추"],
        "r&d": ["r&d", "연구", "신규", "프로토타입", "실험", "자동화", "스크립트", "봇", "크롤링", "아이디어", "신사업"],
        "코어": ["코어", "플랫폼", "백엔드", "프론트", "서버", "웹", "api", "코드", "버그", "기능", "아키텍처", "db", "배포", "ui"],
    }

    matched: List[Tuple[int, Dict[str, Any]]] = []
    for t in teams:
        tname = str(t.get("name") or "")
        tdesc = str(t.get("description") or "")
        t_low = tname.lower()
        t_comp = re.sub(r"\s+", "", t_low)
        score = 0
        if t_comp and t_comp in q_compact:
            score += 10
        for tok in re.split(r"[\s·/()]+", t_low):
            if len(tok) >= 2 and tok in q_compact:
                score += 4
        for category, kws in keyword_hints.items():
            if category in t_low or category in tdesc.lower():
                for kw in kws:
                    if kw in q_compact:
                        score += 3
        if score > 0:
            matched.append((score, t))

    matched.sort(key=lambda x: -x[0])
    if matched:
        top_score = matched[0][0]
        # Allow multi-team selection when multiple teams clearly match!
        chosen = [t for sc, t in matched if sc >= max(3, top_score // 2)]
        return chosen[:4]

    # Fallback to active team or first team
    act = next((t for t in teams if str(t.get("id")) == active_team_id), None)
    return [act or teams[0]] if teams else []


def _extract_json_block(raw_txt: str) -> Optional[Dict[str, Any]]:
    if not raw_txt:
        return None
    fenced = re.search(r"```(?:json)?\s*(\{[\s\S]*?\})\s*```", raw_txt, re.IGNORECASE)
    cand = fenced.group(1) if fenced else None
    if not cand:
        brace = re.search(r"(\{[\s\S]*\})", raw_txt)
        cand = brace.group(1) if brace else None
    if not cand:
        return None
    try:
        obj = json.loads(cand)
        return obj if isinstance(obj, dict) else None
    except Exception:
        return None


def _resolve_team_lead_info(team_obj: Dict[str, Any], roster: Dict[str, Dict[str, Any]]) -> Tuple[str, str]:
    mids = [_norm_id(m) for m in (team_obj.get("member_ids") or []) if _norm_id(m) in roster]
    for cid in mids:
        emp = roster[cid]
        if emp.get("orgRank") == "LEAD" or emp.get("triadRole") == "LEAD":
            return cid, emp.get("name") or f"#{cid}"
    if mids:
        cid = mids[0]
        return cid, roster[cid].get("name") or f"#{cid}"
    return "01", "총괄팀장 AI"


_RECRUIT_MAPLE_OUTFITS: List[Dict[str, int]] = [
    {"skin": 2000, "hair": 30000, "face": 20000, "overall": 1050018, "shoes": 1072000, "hat": 1002140},
    {"skin": 2000, "hair": 30030, "face": 20000, "overall": 1050003, "shoes": 1070005},
    {"skin": 2000, "hair": 30002, "face": 20003, "overall": 1050002, "shoes": 1070002, "hat": 1000002},
    {"skin": 2000, "hair": 30061, "face": 20000, "top": 1040119, "bottom": 1060076, "shoes": 1072000},
    {"skin": 2000, "hair": 30004, "face": 20001, "overall": 1050004, "shoes": 1070004, "hat": 1000004},
    {"skin": 2000, "hair": 30047, "face": 20002, "overall": 1050000, "shoes": 1070001},
]

_RESERVED_SECRETARY_PRESET_IDS = {"21", "22", "23"}


def _audit_teams_part_staffing(
    teams: List[Dict[str, Any]],
    chars: Dict[str, Dict[str, Any]],
) -> Dict[str, Dict[str, Any]]:
    """
    Audits every team's enabled parts (`part_roles.json`) against its assigned `member_ids` (`teams.json`),
    returning assigned member lists and flagging any enabled part with 0 assigned employees.
    """
    audit_by_tid: Dict[str, Dict[str, Any]] = {}
    for t in teams:
        tid = str(t.get("id") or "").strip()
        if not tid:
            continue
        pcfg = load_part_roles_config(team_id=tid)
        mids = [_norm_id(m) for m in (t.get("member_ids") or []) if _norm_id(m) in chars]
        enabled_parts = [p for p in (pcfg.get("parts") or []) if p.get("enabled", True)]
        parts_info: List[Dict[str, Any]] = []
        empty_parts: List[Dict[str, Any]] = []
        for p in enabled_parts:
            pid = str(p.get("id") or "").upper().strip()
            pname = str(p.get("name") or pid).strip()
            matched_ids: List[str] = []
            for m in mids:
                mc = chars.get(m) or {}
                if str(mc.get("orgRank") or "").upper() == "SECRETARY":
                    continue
                if resolve_canonical_part_role(str(mc.get("triadRole") or ""), pcfg) == pid:
                    matched_ids.append(m)
            item_info = {
                "part_id": pid,
                "part_name": pname,
                "stage_label": str(p.get("stage_label") or pname),
                "part_kind": str(p.get("part_kind") or "custom"),
                "instruction": str(p.get("instruction") or ""),
                "member_ids": matched_ids,
                "member_labels": [f"#{m} {(chars.get(m) or {}).get('name', m)}" for m in matched_ids],
            }
            parts_info.append(item_info)
            if not matched_ids:
                empty_parts.append(item_info)
        audit_by_tid[tid] = {
            "team_id": tid,
            "team_name": str(t.get("name") or tid),
            "floor": str(t.get("floor") or "1F"),
            "parts": parts_info,
            "empty_parts": empty_parts,
            "part_cfg": pcfg,
        }
    return audit_by_tid


def _allocate_next_specialist_id(chars: Dict[str, Dict[str, Any]], used_extra: set[str]) -> str:
    for n in range(24, 90):
        cand = f"{n:02d}"
        if cand not in chars and cand not in used_extra and cand not in _RESERVED_SECRETARY_PRESET_IDS:
            used_extra.add(cand)
            return cand
    cand_fb = f"{len(chars) + len(used_extra) + 5:02d}"
    used_extra.add(cand_fb)
    return cand_fb


def _allocate_office_seat(
    preferred_floor: str,
    chars: Dict[str, Dict[str, Any]],
    reserved_seats: set[Tuple[int, int]],
) -> Tuple[str, int]:
    occupied: set[Tuple[int, int]] = set(reserved_seats)
    for c in chars.values():
        if not isinstance(c, dict):
            continue
        f_raw = str(c.get("floor") or "1F").upper().replace("F", "").strip()
        f_num = int(f_raw) if f_raw.isdigit() else 1
        s_idx = int(c.get("seatIndex") or 0)
        occupied.add((f_num, s_idx))

    pref_raw = str(preferred_floor or "1F").upper().replace("F", "").strip()
    pref_num = max(1, min(10, int(pref_raw) if pref_raw.isdigit() else 1))
    floor_order = [pref_num] + [f for f in range(pref_num + 1, 11)] + [f for f in range(1, pref_num)]
    for f_num in floor_order:
        for s_idx in range(7):  # MAX_SEATS_PER_FLOOR = 7
            if (f_num, s_idx) not in occupied:
                reserved_seats.add((f_num, s_idx))
                return f"{f_num}F", s_idx
    reserved_seats.add((pref_num, 0))
    return f"{pref_num}F", 0


def _sanitize_custom_part_id(raw_pid: str, fallback_idx: int) -> str:
    cleaned = re.sub(r"[^A-Z0-9_]", "_", str(raw_pid or "").strip().upper())
    cleaned = re.sub(r"_+", "_", cleaned).strip("_")
    if not cleaned:
        return f"PART_SPECIAL_{fallback_idx}"
    if not cleaned.startswith("PART_"):
        cleaned = f"PART_{cleaned}"
    if cleaned == "LEAD":
        cleaned = f"PART_SPECIAL_{fallback_idx}"
    return cleaned[:32]


def _normalize_and_complete_staffing_plan(
    raw_staffing: Any,
    dispatches_built: List[Dict[str, Any]],
    audit_by_tid: Dict[str, Dict[str, Any]],
    chars: Dict[str, Dict[str, Any]],
    user_message: str,
) -> List[Dict[str, Any]]:
    """
    Validates LLM-proposed `staffing_plan` and guarantees:
      1) Every enabled part with 0 assigned employees on any dispatched team receives a dedicated assignee.
      2) When the user asks to assign missing domain tasks/owners (or specifies a specialized domain not yet covered
         by a dedicated custom part on the primary dispatched team), ensures a specialized part + assignee is planned.
    """
    selected_tids = [str(d["team_id"]) for d in dispatches_built if d.get("team_id")]
    if not selected_tids:
        return []

    used_ids: set[str] = set()
    reserved_seats: set[Tuple[int, int]] = set()
    normalized: List[Dict[str, Any]] = []
    covered_team_parts: set[Tuple[str, str]] = set()

    raw_list = raw_staffing if isinstance(raw_staffing, list) else []
    for idx, item in enumerate(raw_list, 1):
        if not isinstance(item, dict):
            continue
        tid = str(item.get("team_id") or "").strip()
        if tid not in audit_by_tid:
            tid = selected_tids[0]
        if tid not in selected_tids:
            continue
        t_audit = audit_by_tid[tid]
        existing_pids = {p["part_id"] for p in t_audit["parts"]}

        raw_pid = str(item.get("part_id") or "").strip().upper()
        if raw_pid in existing_pids:
            pid = raw_pid
            matched_p = next(p for p in t_audit["parts"] if p["part_id"] == pid)
            action_type = "fill_empty_part" if not matched_p["member_ids"] else "reinforce_part"
            pname = str(item.get("part_name") or matched_p["part_name"]).strip()
            stage_lbl = str(item.get("stage_label") or matched_p["stage_label"]).strip()
            p_kind = str(item.get("part_kind") or matched_p["part_kind"] or "custom").strip().lower()
            p_inst = str(item.get("part_instruction") or item.get("instruction") or matched_p["instruction"]).strip()
        else:
            pid = _sanitize_custom_part_id(raw_pid or str(item.get("part_name") or ""), idx)
            action_type = "create_part_and_recruit"
            pname = str(item.get("part_name") or "도메인 특화 설계 파트 담당").strip()
            if not pname.endswith("담당") and not pname.endswith("팀"):
                pname = f"{pname} 담당"
            stage_lbl = str(item.get("stage_label") or pname.replace(" 담당", "")).strip()[:36]
            p_kind = str(item.get("part_kind") or "structure").strip().lower()
            if p_kind not in ("research", "structure", "build", "custom"):
                p_kind = "custom"
            p_inst = str(
                item.get("part_instruction")
                or item.get("instruction")
                or f"프로젝트 핵심 도메인 요구사항에 맞춰 '{pname}' 전문 산출물과 검증 기준을 수립하여 후속 구현 파트에 전달합니다."
            ).strip()

        if (tid, pid) in covered_team_parts:
            continue
        covered_team_parts.add((tid, pid))

        emp_id = _allocate_next_specialist_id(chars, used_ids)
        floor_str, seat_idx = _allocate_office_seat(t_audit["floor"], chars, reserved_seats)
        ag_name = str(item.get("agent_name") or f"{stage_lbl} 전담 AI").strip()[:32]
        org_rank = str(item.get("org_rank") or "PART_LEAD").strip().upper()
        if org_rank not in ("PART_LEAD", "STAFF"):
            org_rank = "PART_LEAD"
        raw_skills = item.get("skills")
        skills = (
            [str(s).strip() for s in raw_skills if str(s).strip()][:5]
            if isinstance(raw_skills, list) and raw_skills
            else [stage_lbl, "도메인 요구사항 정의", "산출물 교차 검증"]
        )
        sys_prompt = str(
            item.get("system_prompt")
            or f"당신은 [{t_audit['team_name']}] 소속 '{ag_name}'({pname})입니다. 배정된 '{stage_lbl}' 업무를 전담하여 사실 검증 기반의 구체적인 분석·설계·검증 산출물을 작성합니다."
        ).strip()
        reason_txt = str(
            item.get("rationale")
            or (
                f"[{t_audit['team_name']}] 내 '{pname}' 담당자가 공석이어서 전담 인원을 신규 배치"
                if action_type == "fill_empty_part"
                else f"프로젝트 특화 업무('{pname}') 전담 수행을 위해 신규 파트 개설 및 전담 인원 배치"
            )
        ).strip()

        normalized.append(
            {
                "staffing_id": f"stf-{emp_id}-{pid.lower()[:12]}",
                "enabled": True,
                "applied": False,
                "action_type": action_type,
                "team_id": tid,
                "team_name": t_audit["team_name"],
                "part_id": pid,
                "part_name": pname,
                "stage_label": stage_lbl,
                "part_kind": p_kind,
                "part_instruction": p_inst,
                "agent_id": emp_id,
                "agent_name": ag_name,
                "org_rank": org_rank,
                "floor": floor_str,
                "seat_index": seat_idx,
                "skills": skills,
                "system_prompt": sys_prompt,
                "rationale": reason_txt,
            }
        )

    # Guarantee 1: Fill any remaining 0-assignee enabled parts on all selected teams
    for tid in selected_tids:
        t_audit = audit_by_tid.get(tid)
        if not t_audit:
            continue
        for ep in t_audit["empty_parts"]:
            pid = ep["part_id"]
            if (tid, pid) in covered_team_parts:
                continue
            covered_team_parts.add((tid, pid))
            emp_id = _allocate_next_specialist_id(chars, used_ids)
            floor_str, seat_idx = _allocate_office_seat(t_audit["floor"], chars, reserved_seats)
            clean_stage = ep["stage_label"] or ep["part_name"].replace(" 담당", "")
            ag_name = f"{clean_stage} 전담 AI"
            normalized.append(
                {
                    "staffing_id": f"stf-{emp_id}-{pid.lower()[:12]}",
                    "enabled": True,
                    "applied": False,
                    "action_type": "fill_empty_part",
                    "team_id": tid,
                    "team_name": t_audit["team_name"],
                    "part_id": pid,
                    "part_name": ep["part_name"],
                    "stage_label": clean_stage,
                    "part_kind": ep["part_kind"] or "custom",
                    "part_instruction": ep["instruction"],
                    "agent_id": emp_id,
                    "agent_name": ag_name,
                    "org_rank": "PART_LEAD",
                    "floor": floor_str,
                    "seat_index": seat_idx,
                    "skills": [clean_stage, "핵심 가설·시나리오 검증", "품질·엣지케이스 점검"],
                    "system_prompt": f"당신은 [{t_audit['team_name']}] 소속 '{ag_name}'({ep['part_name']})입니다. 공석이었던 '{clean_stage}' 파트를 전담하여 실무 검증과 설계를 완수합니다.",
                    "rationale": f"[{t_audit['team_name']}]의 '{ep['part_name']}' 파트에 배정된 담당자가 0명(공석)이어서 전담 직원을 자동 배치",
                }
            )

    # Guarantee 2: If user explicitly requested domain-specific task creation/staffing when missing and no new custom part was created yet
    q_low = user_message.lower()
    asks_auto_staffing = any(k in q_low for k in ("담당자", "담당업무", "직원을 배치", "직원 배치", "인원 배치", "충원"))
    has_custom_creation = any(x["action_type"] == "create_part_and_recruit" for x in normalized)
    if asks_auto_staffing and not has_custom_creation and selected_tids:
        prim_tid = selected_tids[0]
        t_audit = audit_by_tid[prim_tid]
        emp_id = _allocate_next_specialist_id(chars, used_ids)
        floor_str, seat_idx = _allocate_office_seat(t_audit["floor"], chars, reserved_seats)
        if any(k in q_low for k in ("야놀자", "여행", "숙박", "호텔", "펜션", "리조트", "예약", "ota")):
            pid = "PART_TRAVEL_OTA_SPEC"
            pname = "여행·숙박 도메인 & 예약UX 기획 담당"
            stage_lbl = "숙박 도메인·예약UX 설계"
            ag_name = "숙박·OTA 서비스 기획 AI"
            skills = ["야놀자 웹·앱 UX 벤치마킹", "숙박 검색·객실재고·특가 정책 설계", "예약·결제·취소환불 플로우 설계", "리뷰·지도 탐색 퍼널 최적화"]
            p_inst = (
                "야놀자 홈페이지·모바일 앱의 핵심 퍼널(지역/날짜/인원 검색, 숙소 카테고리·필터, 객실별 실시간 재고·쿠폰/특가 요금제, "
                "예약·간편결제·취소수수료 규정, 실사용 후기·평점 신뢰도 구조)을 분석하고 차별화된 여행·숙박 특화 서비스 기능 명세와 UX 플로우를 설계합니다."
            )
        else:
            pid = "PART_DOMAIN_ARCHITECT"
            pname = "도메인 특화 서비스 기획·설계 담당"
            stage_lbl = "도메인 특화 기획·설계"
            ag_name = "도메인 특화 기획 AI"
            skills = ["벤치마킹 분석", "도메인 정책·플로우 설계", "서비스 기능 명세 수립"]
            p_inst = "프로젝트 도메인에 특화된 벤치마킹 분석, 핵심 사용자 퍼널, 비즈니스 정책 및 상세 기능 명세를 수립하여 구현 파트에 전달합니다."

        if (prim_tid, pid) not in covered_team_parts:
            normalized.insert(
                0,
                {
                    "staffing_id": f"stf-{emp_id}-{pid.lower()[:12]}",
                    "enabled": True,
                    "applied": False,
                    "action_type": "create_part_and_recruit",
                    "team_id": prim_tid,
                    "team_name": t_audit["team_name"],
                    "part_id": pid,
                    "part_name": pname,
                    "stage_label": stage_lbl,
                    "part_kind": "structure",
                    "part_instruction": p_inst,
                    "agent_id": emp_id,
                    "agent_name": ag_name,
                    "org_rank": "PART_LEAD",
                    "floor": floor_str,
                    "seat_index": seat_idx,
                    "skills": skills,
                    "system_prompt": f"당신은 [{t_audit['team_name']}]에 신규 배치된 '{ag_name}'({pname})입니다. {p_inst}",
                    "rationale": f"프로젝트 핵심 도메인('{stage_lbl}') 전담자가 기존 편제에 없어 담당업무 파트를 신설하고 전문 인원을 배치",
                },
            )

    return normalized


def apply_proposal_staffing_plan(staffing_plan: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Executes enabled items in `staffing_plan`:
      1) Creates/enables missing custom task parts in `part_roles.json` (inserted right before `PART_BUILD`).
      2) Registers/updates the specialist AI employee in `character_configs.json` with Antigravity SDK ($0) model,
         domain skills, persona prompt, KMS v389 outfit, and Virtual Office floor & seat coordinates.
      3) Adds the employee to `teams.json` (`member_ids`) via `assign_member_to_team`.
    """
    applied_items: List[Dict[str, Any]] = []
    if not isinstance(staffing_plan, list) or not staffing_plan:
        return applied_items

    chars = _load_raw_chars()
    chars_dirty = False

    for idx, item in enumerate(staffing_plan):
        if not isinstance(item, dict) or not item.get("enabled", True):
            continue
        if item.get("applied"):
            applied_items.append(item)
            continue

        tid = str(item.get("team_id") or "").strip()
        pid = str(item.get("part_id") or "").strip().upper()
        if not tid or not pid:
            continue

        # 1) Ensure part exists & is enabled on `tid` in `part_roles.json`
        t_cfg = load_part_roles_config(team_id=tid)
        parts_list = list(t_cfg.get("parts") or [])
        existing_part = next((p for p in parts_list if str(p.get("id") or "").upper() == pid), None)
        if existing_part is None:
            p_kind = str(item.get("part_kind") or "structure").lower()
            def_cli = "researcher" if p_kind == "research" else ("sub_builder" if p_kind == "structure" else "builder")
            icon = "🏨" if "OTA" in pid or "TRAVEL" in pid else ("🧪" if "PROTO" in pid else "🧩")
            new_part_obj = {
                "id": pid,
                "name": str(item.get("part_name") or f"{pid} 담당"),
                "stage_label": str(item.get("stage_label") or item.get("part_name") or pid),
                "icon": icon,
                "part_kind": p_kind if p_kind in ("research", "structure", "build", "custom") else "custom",
                "is_lead": False,
                "enabled": True,
                "removable": True,
                "default_cli_role": def_cli,
                "legacy_aliases": [pid],
                "instruction": str(item.get("part_instruction") or ""),
            }
            build_idx = next(
                (i for i, p in enumerate(parts_list) if str(p.get("id") or "").upper() == "PART_BUILD"),
                len(parts_list),
            )
            parts_list.insert(build_idx, new_part_obj)
            t_cfg["parts"] = parts_list
            save_part_roles_config(t_cfg, team_id=tid)
        elif not existing_part.get("enabled", True):
            existing_part["enabled"] = True
            t_cfg["parts"] = parts_list
            save_part_roles_config(t_cfg, team_id=tid)

        # 2) Create / configure employee in `character_configs.json`
        emp_id = _norm_id(item.get("agent_id"))
        if not emp_id or emp_id in _RESERVED_SECRETARY_PRESET_IDS:
            emp_id = _allocate_next_specialist_id(chars, set())
            item["agent_id"] = emp_id

        org_rank = str(item.get("org_rank") or "PART_LEAD").upper()
        if org_rank not in ("PART_LEAD", "STAFF"):
            org_rank = "PART_LEAD"
        model_id = "gemini-4-argon-high" if org_rank == "PART_LEAD" else "gemini-3.8-flash-high"
        outfit = dict(_RECRUIT_MAPLE_OUTFITS[(int(emp_id) if emp_id.isdigit() else idx) % len(_RECRUIT_MAPLE_OUTFITS)])
        floor_str = str(item.get("floor") or "1F").upper()
        seat_idx = int(item.get("seat_index") or 0)

        chars[emp_id] = {
            **(chars.get(emp_id) or {}),
            "id": emp_id,
            "name": str(item.get("agent_name") or f"전담 AI #{emp_id}"),
            "triadRole": pid,
            "orgRank": org_rank,
            "staffOrder": 1,
            "cliProvider": "antigravity_sdk",
            "cliModel": model_id,
            "sandboxMode": "workspace-write",
            "timeoutSec": "auto",
            "floor": floor_str,
            "seatIndex": seat_idx,
            "teamId": tid,
            "teamName": str(item.get("team_name") or ""),
            "dept": f"{pid} · Antigravity SDK (구독·로컬 $0)",
            "skills": list(item.get("skills") or []),
            "systemPrompt": str(item.get("system_prompt") or ""),
            "allowDelegation": org_rank == "PART_LEAD",
            "presenceState": "active",
            "effortLevel": "high",
            "handRaised": False,
            "handRaisedNote": "",
            "mapleEquipped": (chars.get(emp_id) or {}).get("mapleEquipped") or outfit,
            "mapleAnim": "sit",
            "officeStance": "sit",
            "mapleAnimated": False,
            "mapleFlipped": (seat_idx % 2 == 0),
            "bossId": "",
            "updatedAt": _utc_now_iso(),
        }
        chars_dirty = True

        if chars_dirty:
            _save_raw_chars(chars)
            chars_dirty = False

        # 3) Bind employee into `teams.json` (`member_ids`)
        try:
            assign_member_to_team(emp_id, tid, mode="add", floor_override=floor_str)
            chars = _load_raw_chars()
            chars[emp_id]["seatIndex"] = seat_idx
            _save_raw_chars(chars)
        except Exception:
            pass

        item["applied"] = True
        applied_items.append(item)

    return applied_items


def _format_bytes_human(num_bytes: int) -> str:
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def _classify_file_role(path_obj: Path) -> Tuple[str, str]:
    ext = path_obj.suffix.lower()
    nm = path_obj.name.lower()
    if "통합보고서" in nm or "report" in nm and ext == ".md":
        return "📑", "통합 결과 보고서 (Markdown)"
    if ext in (".html", ".htm"):
        return "🌐", "실행형 웹 페이지 산출물 (HTML)"
    if ext == ".md":
        return "📄", "기획·설계 명세 문서 (Markdown)"
    if ext == ".json":
        return "🗂️", "구조화 데이터·스키마 (JSON)"
    if ext in (".py", ".js", ".ts", ".tsx", ".jsx"):
        return "💻", f"구현 소스 코드 ({ext.lstrip('.').upper()})"
    if ext == ".css":
        return "🎨", "스타일시트 (CSS)"
    if ext in (".csv", ".tsv"):
        return "📊", "표·데이터셋 (CSV)"
    if ext == ".pdf":
        return "📕", "문서 산출물 (PDF)"
    if ext in (".png", ".jpg", ".jpeg", ".svg", ".webp", ".gif"):
        return "🖼️", f"시각 이미지 에셋 ({ext.lstrip('.').upper()})"
    return "📎", f"산출물 파일 ({ext or 'FILE'})"


def _load_reports_cache() -> Dict[str, Dict[str, Any]]:
    with _SEC_LOCK:
        if SECRETARY_REPORTS_PATH.exists():
            try:
                raw = json.loads(SECRETARY_REPORTS_PATH.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    return raw
            except Exception:
                pass
        return {}


def _save_reports_cache(cache_obj: Dict[str, Dict[str, Any]]) -> None:
    with _SEC_LOCK:
        # Keep latest 40 mission reports
        keys = list(cache_obj.keys())[-40:]
        trimmed = {k: cache_obj[k] for k in keys}
        SECRETARY_REPORTS_PATH.parent.mkdir(parents=True, exist_ok=True)
        tmp = SECRETARY_REPORTS_PATH.with_suffix(".tmp")
        tmp.write_text(json.dumps(trimmed, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, SECRETARY_REPORTS_PATH)


def build_deliverable_links_for_mission(mission: Dict[str, Any]) -> Dict[str, Any]:
    """
    Scans verified on-disk deliverable files inside `mission['project_dir_abs']` and `mission['deliverable_abs']`,
    returning clickable viewer URLs (`/ops/deliverable-file?...`), raw download URLs, file sizes, and content excerpts.
    """
    mid = str(mission.get("mission_id") or "").strip()
    proj_abs_str = str(mission.get("project_dir_abs") or "").strip()
    deliv_abs_str = str(mission.get("deliverable_abs") or "").strip()

    proj_dir: Optional[Path] = None
    if proj_abs_str:
        cand = Path(proj_abs_str)
        if cand.exists() and cand.is_dir():
            proj_dir = cand.resolve()
    if proj_dir is None and mission.get("project_dir"):
        cand2 = (ROOT_DIR / str(mission["project_dir"])).resolve()
        if cand2.exists() and cand2.is_dir():
            proj_dir = cand2

    discovered_paths: List[Path] = []
    seen_resolved: set[str] = set()

    def _add_candidate(p: Path) -> None:
        try:
            rp = p.resolve()
            key = str(rp).lower()
            if rp.is_file() and key not in seen_resolved:
                seen_resolved.add(key)
                discovered_paths.append(rp)
        except Exception:
            pass

    # 1) Registered generated_files first (preserves primary deliverable order)
    for gf in mission.get("generated_files") or []:
        gf_str = str(gf or "").strip()
        if not gf_str:
            continue
        gp = Path(gf_str)
        if not gp.is_absolute():
            gp = ROOT_DIR / gf_str
        _add_candidate(gp)
        if proj_dir and not gp.exists():
            _add_candidate(proj_dir / Path(gf_str).name)

    # 2) Scan all files inside project_dir (up to 2 levels) so zero deliverables are missed
    if proj_dir and proj_dir.is_dir():
        for child in sorted(proj_dir.rglob("*")):
            if child.is_file() and not child.name.startswith("."):
                _add_candidate(child)

    # 3) Integrated markdown report (`deliverable_abs`)
    if deliv_abs_str:
        _add_candidate(Path(deliv_abs_str))

    files_out: List[Dict[str, Any]] = []
    for p in discovered_paths:
        try:
            sz = p.stat().st_size
        except Exception:
            sz = 0
        rel_name = p.name
        if proj_dir:
            try:
                rel_name = p.relative_to(proj_dir).as_posix()
            except Exception:
                rel_name = p.name
        icon, role_lbl = _classify_file_role(p)
        q_mid = quote(mid)
        q_file = quote(rel_name)
        view_url = f"/ops/deliverable-file?mission_id={q_mid}&file={q_file}"
        raw_url = f"/ops/deliverable-file?mission_id={q_mid}&file={q_file}&raw=1"

        excerpt = ""
        if p.suffix.lower() in (".md", ".html", ".htm", ".json", ".py", ".js", ".ts", ".css", ".txt", ".csv") and sz <= 2_000_000:
            try:
                raw_txt = p.read_text(encoding="utf-8", errors="replace").strip()
                if p.suffix.lower() in (".html", ".htm"):
                    title_m = re.search(r"<title[^>]*>(.*?)</title>", raw_txt, re.IGNORECASE | re.DOTALL)
                    h_tags = re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", raw_txt, re.IGNORECASE | re.DOTALL)
                    clean_h = [re.sub(r"<[^>]+>", "", h).strip() for h in h_tags if re.sub(r"<[^>]+>", "", h).strip()]
                    parts_ex = []
                    if title_m:
                        parts_ex.append(f"문서 제목: {re.sub(r'<[^>]+>', '', title_m.group(1)).strip()}")
                    if clean_h:
                        parts_ex.append("주요 섹션: " + " / ".join(clean_h[:8]))
                    excerpt = " · ".join(parts_ex) or re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw_txt))[:420]
                else:
                    excerpt = raw_txt[:650]
            except Exception:
                excerpt = ""

        files_out.append(
            {
                "name": p.name,
                "rel_path": rel_name,
                "icon": icon,
                "kind_label": role_lbl,
                "size_bytes": sz,
                "size_human": _format_bytes_human(sz),
                "view_url": view_url,
                "raw_url": raw_url,
                "excerpt": excerpt,
            }
        )

    return {
        "mission_id": mid,
        "project_dir_abs": str(proj_dir) if proj_dir else proj_abs_str,
        "project_folder_name": str(mission.get("project_folder_name") or (proj_dir.name if proj_dir else "")),
        "gdrive_project_url": str(mission.get("gdrive_project_url") or ""),
        "gdrive_report_url": str(mission.get("gdrive_report_url") or ""),
        "files": files_out,
    }


def _normalize_embedded_section_markdown(raw_md: str, has_deliverable_files: bool = True) -> str:
    """
    Preserves 100% of prose, analysis, lists, Markdown documents, and Markdown tables while:
      1) Demoting inner `#`/`##`/`###` headings to `####` so top-level report hierarchy (`## 1..7`) stays crisp.
      2) Folding massive raw source code dumps (>55 lines inside fenced blocks or `### FILE: *.html/*.js/*.json/*.css/*.py`)
         when clickable deliverable files exist, showing a preview + pointer to Section 3's clickable file links.
    """
    text_in = str(raw_md or "").replace("\r\n", "\n")
    if has_deliverable_files and "FILE:" in text_in:
        chunks = re.split(r"(?m)^(#{1,4}\s*FILE:\s*[^\n]+)\n", text_in)
        if len(chunks) > 1:
            rebuilt: List[str] = [chunks[0]]
            for idx in range(1, len(chunks), 2):
                hdr = chunks[idx].strip()
                body = chunks[idx + 1] if idx + 1 < len(chunks) else ""
                fname = re.sub(r"^#{1,4}\s*FILE:\s*", "", hdr).strip()
                ext = Path(fname).suffix.lower()
                body_lines = body.split("\n")
                if ext in (".html", ".htm", ".css", ".js", ".ts", ".tsx", ".jsx", ".json", ".py", ".svg") and len(body_lines) > 45:
                    preview_snippet = "\n".join(body_lines[:18])
                    rebuilt.append(
                        f"#### 📄 생성 소스 파일: `{fname}` (총 {len(body_lines)}줄)\n"
                        f"> 상단 **[3. 생성 산출물 파일 명세 및 바로가기 링크]**에서 `{fname}` 열람 버튼을 클릭하면 전체 실행 화면·원본을 새 탭에서 확인하실 수 있습니다.\n\n"
                        f"```{ext.lstrip('.')}\n{preview_snippet}\n/* ... 총 {len(body_lines)}줄 중 이하 생략 (상단 파일 링크에서 전체 열람 가능) ... */\n```\n"
                    )
                else:
                    rebuilt.append(f"#### 📄 문서 산출물 본문: `{fname}`\n{body}\n")
            text_in = "\n".join(rebuilt)

    lines = text_in.split("\n")
    out: List[str] = []
    in_fence = False
    fence_header = ""
    fence_buf: List[str] = []

    def _flush_fence() -> None:
        nonlocal fence_buf, fence_header
        if has_deliverable_files and len(fence_buf) > 55:
            out.append(fence_header)
            out.extend(fence_buf[:22])
            out.append(
                f"/* ... 총 {len(fence_buf)}줄 소스 코드 중 이하 생략 — 상단 [3. 생성 산출물 파일 명세 및 바로가기 링크] 클릭 시 전체 원본 열람·실행 ... */"
            )
            out.append("```")
        else:
            out.append(fence_header)
            out.extend(fence_buf)
            out.append("```")
        fence_buf = []
        fence_header = ""

    for ln in lines:
        stripped = ln.strip()
        if stripped.startswith("```"):
            if not in_fence:
                in_fence = True
                fence_header = ln
                fence_buf = []
            else:
                in_fence = False
                _flush_fence()
            continue
        if in_fence:
            fence_buf.append(ln)
            continue
        if re.match(r"^#{1,3}\s+", stripped):
            clean_title = re.sub(r"^#{1,3}\s+", "", stripped)
            out.append(f"#### {clean_title}")
        else:
            out.append(ln)

    if in_fence:
        _flush_fence()
    return "\n".join(out).strip()


def build_comprehensive_secretary_report(
    mission: Dict[str, Any],
    secretary_id: Optional[str] = None,
    invoke_llm_fn: Optional[Callable[[Dict[str, Any], str], Dict[str, Any]]] = None,
    force_rebuild: bool = False,
) -> Dict[str, Any]:
    """
    Builds a complete, un-truncated multi-section Deliverable Report (`완전판 종합 산출물 보고서`)
    authored by the Secretary (`#21 전담비서 서연` by default), plus verified clickable file links.
    """
    mid = str(mission.get("mission_id") or "").strip()
    chars = _load_raw_chars()
    sec_char, is_designated = resolve_active_secretary(secretary_id, chars)
    sec_id = sec_char["id"]
    sec_name = str(sec_char.get("name") or f"전담비서 #{sec_id}")

    links_bundle = build_deliverable_links_for_mission(mission)
    files_list = links_bundle["files"]
    status_up = str(mission.get("status") or "DONE").upper()
    updated_at = str(mission.get("updated_at") or _utc_now_iso())

    cache_sig = f"{mid}|{status_up}|{updated_at}|{len(files_list)}|{sec_id}"
    cache_map = _load_reports_cache()
    if not force_rebuild and mid in cache_map and cache_map[mid].get("cache_sig") == cache_sig:
        cached_doc = dict(cache_map[mid])
        cached_doc["deliverable_links"] = links_bundle
        return cached_doc

    goal = str(mission.get("goal") or "").strip()
    team_name = str(mission.get("team_name") or "전담 수행팀").strip()
    team_floor = str(mission.get("team_floor") or "1F").strip()
    lead_name = str(mission.get("lead_agent_name") or "총괄팀장 AI").strip()
    deliv_label = str(mission.get("deliverable_type_label") or mission.get("deliverable_mode") or "프로젝트 산출물").strip()
    repair_cnt = int(mission.get("repair_count") or 0)

    status_ko = {
        "AWAITING_APPROVAL": "최종 결재 대기 (검수 완료)",
        "DONE": "최종 승인 · 납품 완료",
        "RUNNING": "수행 진행 중",
        "STOPPED": "사용자 중지됨",
    }.get(status_up, status_up)

    # Extract full stage & part outputs from mission object or integrated markdown on disk
    stage_snap = mission.get("stage_outputs_snapshot") if isinstance(mission.get("stage_outputs_snapshot"), dict) else {}
    part_snap = mission.get("part_outputs_snapshot") if isinstance(mission.get("part_outputs_snapshot"), dict) else {}
    steps = mission.get("steps") if isinstance(mission.get("steps"), list) else []

    lead_plan_txt = str(stage_snap.get("LEAD_PLANNING") or "").strip()
    lead_report_txt = str(mission.get("consolidated_report") or stage_snap.get("LEAD_REPORT") or "").strip()
    part_review_txt = str(mission.get("review_preview") or stage_snap.get("PART_REVIEW") or "").strip()
    deliv_preview_txt = str(mission.get("deliverable_preview") or "").strip()

    # Reconstruct per-stage details from `steps` (keeping latest pass per stage & grouping staff contributors under Part Lead synthesis)
    latest_lead_by_stage: Dict[str, Tuple[str, str]] = {}
    staff_contributors_by_stage: Dict[str, List[str]] = {}
    fallback_steps_by_stage: Dict[str, Tuple[str, str]] = {}
    stage_order: List[str] = []

    for st in steps:
        if not isinstance(st, dict):
            continue
        stg = str(st.get("stage") or "").strip()
        ag_lbl = str(st.get("agent_label") or st.get("role") or stg).strip()
        ag_rank = str(st.get("org_rank") or "").upper()
        out_body = str(st.get("output") or st.get("summary") or "").strip()
        if not out_body:
            continue
        if stg == "LEAD_PLANNING":
            lead_plan_txt = lead_plan_txt or out_body
            continue
        if stg == "LEAD_REPORT":
            lead_report_txt = lead_report_txt or out_body
            continue
        if stg == "PART_REVIEW":
            part_review_txt = part_review_txt or out_body
            continue
        if stg not in stage_order:
            stage_order.append(stg)
        is_staff_step = ag_rank == "STAFF" or "사원" in ag_lbl or stg.endswith("_STAFF")
        base_stg = re.sub(r"_STAFF.*$", "", stg)
        if base_stg not in stage_order:
            stage_order.append(base_stg)
        if is_staff_step:
            lst = staff_contributors_by_stage.setdefault(base_stg, [])
            if ag_lbl and ag_lbl not in lst:
                lst.append(ag_lbl)
            fallback_steps_by_stage[base_stg] = (ag_lbl, out_body)
        else:
            latest_lead_by_stage[base_stg] = (ag_lbl, out_body)

    if part_snap:
        for pk, pv in part_snap.items():
            pv_str = str(pv or "").strip()
            if pv_str:
                if str(pk) not in stage_order:
                    stage_order.append(str(pk))
                prev_lbl, prev_txt = latest_lead_by_stage.get(str(pk), (str(pk), ""))
                if len(pv_str) >= len(prev_txt):
                    latest_lead_by_stage[str(pk)] = (prev_lbl or str(pk), pv_str)

    step_sections: List[Tuple[str, str, str]] = []
    for stg_key in stage_order:
        if stg_key.endswith("_STAFF"):
            continue
        chosen = latest_lead_by_stage.get(stg_key) or fallback_steps_by_stage.get(stg_key)
        if not chosen:
            continue
        ag_lbl, raw_out = chosen
        staff_names = staff_contributors_by_stage.get(stg_key) or []
        header_lbl = f"{ag_lbl} (협업 수행 사원: {', '.join(staff_names)})" if staff_names else ag_lbl
        step_sections.append((stg_key, header_lbl, raw_out))

    # Also read integrated report `.md` from disk if full body is stored there
    disk_full_report_md = ""
    deliv_abs_p = Path(str(mission.get("deliverable_abs") or "")) if mission.get("deliverable_abs") else None
    if deliv_abs_p and deliv_abs_p.is_file():
        try:
            disk_full_report_md = deliv_abs_p.read_text(encoding="utf-8", errors="replace").strip()
        except Exception:
            disk_full_report_md = ""

    # Optional LLM Executive Synthesis authored by Secretary Seoyeon for extra analytical clarity
    llm_exec_commentary = ""
    if invoke_llm_fn is not None:
        files_brief_for_prompt = "\n".join(
            f"- {f['name']} ({f['kind_label']}, {f['size_human']}): {f['excerpt'][:260]}"
            for f in files_list[:10]
        )
        sec_prompt = (
            f"당신은 대표님 직속 수석 전담비서 '{sec_name}'입니다.\n"
            f"아래 프로젝트 수행 결과와 생성된 실제 파일 내용을 바탕으로 대표님께 올릴 '전담 비서 종합 분석 및 핵심 성과 해설'을 마크다운으로 상세히 작성하세요.\n"
            f"절대 3줄 요약처럼 짧게 줄이지 말고, (1) 요구사항 대비 달성 완성도, (2) 핵심 산출물별 구현·수록 내용 분석, (3) 품질 검증 결과 및 실무 활용 포인트 3개 소주제로 나누어 구체적인 사실과 수치 근거를 들어 충실하게 작성하세요. 아부성 표현은 금지합니다.\n\n"
            f"[프로젝트 지시 원문]\n{goal}\n\n"
            f"[수행 팀 및 총괄]\n{team_name} ({team_floor}) / {lead_name}\n\n"
            f"[총괄 통합보고 요약]\n{lead_report_txt[:2200]}\n\n"
            f"[파트 상호검토 결과]\n{part_review_txt[:1200]}\n\n"
            f"[실제 생성된 산출물 파일 목록 및 발췌]\n{files_brief_for_prompt}\n"
        )
        try:
            llm_res = invoke_llm_fn(sec_char, sec_prompt)
            cand_ans = str((llm_res or {}).get("answer") or "").strip()
            if len(cand_ans) >= 120:
                llm_exec_commentary = cand_ans
        except Exception:
            llm_exec_commentary = ""

    # Build the complete, un-truncated multi-section Markdown report
    md_parts: List[str] = []
    md_parts.append(f"# 📑 전담 비서 종합 산출물 보고서")
    md_parts.append("")
    md_parts.append("| 항목 | 상세 내역 |")
    md_parts.append("| :--- | :--- |")
    md_parts.append(f"| **미션 ID** | `{mid}` |")
    md_parts.append(f"| **수행 전담팀** | {team_name} ({team_floor}) · 총괄: {lead_name} |")
    md_parts.append(f"| **보고 작성 비서** | #{sec_id} {sec_name} (`SECRETARY`) |")
    md_parts.append(f"| **산출물 유형** | {deliv_label} |")
    md_parts.append(f"| **현재 상태** | **{status_ko}** (자동 품질 보완 {repair_cnt}회) |")
    md_parts.append(f"| **검증된 산출물 파일** | 총 **{len(files_list)}개** 파일 (하단 링크에서 즉시 열람 가능) |")
    md_parts.append(f"| **저장 폴더 경로** | `{links_bundle['project_dir_abs'] or '-'}` |")
    md_parts.append("")

    md_parts.append("## 1. 발주 배경 및 요구사항 원문")
    md_parts.append(f"> {goal}")
    md_parts.append("")

    md_parts.append("## 2. 전담 비서 종합 분석 및 성과 브리핑")
    if llm_exec_commentary:
        md_parts.append(llm_exec_commentary)
    elif lead_report_txt:
        md_parts.append(lead_report_txt)
    else:
        md_parts.append(
            f"- **{team_name}**에서 대표님의 요구사항에 맞춰 기획·자료수집·구현 및 상호검토 전 과정을 완수하고 총 {len(files_list)}개의 산출물 파일을 생성했습니다."
        )
    md_parts.append("")

    md_parts.append("## 3. 생성 산출물 파일 명세 및 바로가기 링크")
    if files_list:
        md_parts.append("| 번호 | 파일명 | 산출물 역할 구분 | 크기 | 열람 · 다운로드 |")
        md_parts.append("| :---: | :--- | :--- | :---: | :---: |")
        for idx, f in enumerate(files_list, 1):
            md_parts.append(
                f"| {idx} | `{f['rel_path']}` | {f['icon']} {f['kind_label']} | {f['size_human']} | [열람 ↗]({f['view_url']}) · [원본]({f['raw_url']}) |"
            )
        md_parts.append("")
        md_parts.append("### 파일별 수록 내용 상세 분석")
        for f in files_list:
            if f["name"] == "README.md" and len(files_list) > 2:
                continue
            ex_clean = re.sub(r"\s+", " ", f["excerpt"]).strip()[:360] if f["excerpt"] else "바이너리/문서 산출물 파일"
            md_parts.append(f"- **{f['icon']} `{f['rel_path']}`** ({f['kind_label']}, {f['size_human']}): {ex_clean}")
    else:
        md_parts.append("- 디스크에서 확인된 개별 산출물 파일이 없습니다.")
    md_parts.append("")

    has_files_flag = bool(files_list)
    if lead_plan_txt:
        md_parts.append("## 4. 총괄 기획 및 설계 기준 (LEAD PLANNING)")
        md_parts.append(_normalize_embedded_section_markdown(lead_plan_txt, has_files_flag))
        md_parts.append("")

    if step_sections:
        md_parts.append("## 5. 파트별 세부 수행 결과 전문")
        for s_idx, (stg_code, ag_lbl, body_txt) in enumerate(step_sections, 1):
            md_parts.append(f"### 5.{s_idx} [{stg_code}] {ag_lbl}")
            md_parts.append(_normalize_embedded_section_markdown(body_txt, has_files_flag))
            md_parts.append("")
    elif disk_full_report_md and not lead_plan_txt:
        md_parts.append("## 5. 팀 통합 산출 보고서 원문")
        md_parts.append(_normalize_embedded_section_markdown(disk_full_report_md, has_files_flag))
        md_parts.append("")

    if part_review_txt:
        md_parts.append("## 6. 파트장 상호 교차검토 및 품질 검수 내역 (QA REVIEW)")
        md_parts.append(_normalize_embedded_section_markdown(part_review_txt, has_files_flag))
        md_parts.append("")

    if llm_exec_commentary and lead_report_txt:
        md_parts.append("## 7. 총괄팀장 최종 통합 보고 원문 (LEAD SYNTHESIS)")
        md_parts.append(_normalize_embedded_section_markdown(lead_report_txt, has_files_flag))
        md_parts.append("")

    if deliv_preview_txt and deliv_preview_txt != lead_report_txt and len(deliv_preview_txt) <= 6000:
        # Include structured text deliverable preview when it's Markdown/JSON (skip raw HTML dump since HTML opens live via link!)
        if not deliv_preview_txt.lstrip().lower().startswith("<!doctype") and not deliv_preview_txt.lstrip().lower().startswith("<html"):
            md_parts.append("## 부록. 대표 산출물 본문 전문")
            md_parts.append(deliv_preview_txt)
            md_parts.append("")

    full_md = "\n".join(md_parts).strip()
    if files_list:
        by_name_view = {f["name"].lower(): f["view_url"] for f in files_list}
        def _rewrite_local_md_link(m_obj: re.Match[str]) -> str:
            lbl, url_val = m_obj.group(1), m_obj.group(2)
            if url_val.startswith("/ops/deliverable-file"):
                return m_obj.group(0)
            tail_name = url_val.split("?")[0].replace("\\", "/").rstrip("/").split("/")[-1].lower()
            if tail_name in by_name_view and (
                url_val.startswith("file:") or "deliverables" in url_val.lower() or not url_val.startswith("http")
            ):
                return f"[{lbl}]({by_name_view[tail_name]})"
            return m_obj.group(0)
        full_md = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _rewrite_local_md_link, full_md)
    spoken_intro = (
        f"{team_name}에서 수행한 '{goal[:28]}' 프로젝트의 전담 비서 종합 산출물 보고서와 파일 {len(files_list)}건의 열람 링크를 대화창에 준비했습니다."
    )

    result_doc = {
        "ok": True,
        "kind": "deliverable_report",
        "cache_sig": cache_sig,
        "mission_id": mid,
        "mission_status": status_up,
        "team_name": team_name,
        "goal": goal,
        "secretary": {"id": sec_id, "name": sec_name, "is_designated": is_designated},
        "reply": spoken_intro,
        "report_markdown": full_md,
        "deliverable_links": links_bundle,
        "generated_at": _utc_now_iso(),
    }

    cache_map[mid] = result_doc
    _save_reports_cache(cache_map)
    return result_doc


def find_target_mission_for_report(query_text: str, missions: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    if not missions:
        return None
    q = str(query_text or "").strip()
    m_id_match = re.search(r"(mission-\d{6})", q, re.IGNORECASE)
    if m_id_match:
        target_id = m_id_match.group(1).lower()
        found = next((m for m in missions if str(m.get("mission_id") or "").lower() == target_id), None)
        if found:
            return found

    candidates = [
        m for m in missions
        if str(m.get("status") or "").upper() in ("AWAITING_APPROVAL", "DONE")
    ] or list(missions)

    # Keyword match against mission goal or team_name
    clean_tokens = [
        tok for tok in re.split(r"[\s,.!?·/()]+", q.lower())
        if len(tok) >= 2 and tok not in ("산출물", "보고서", "종합", "결과", "완료", "보여줘", "보여", "작성", "작성해줘", "파일", "링크", "열어줘", "전담", "비서", "최근")
    ]
    if clean_tokens:
        scored: List[Tuple[int, Dict[str, Any]]] = []
        for m in candidates:
            hay = f"{m.get('goal', '')} {m.get('team_name', '')} {m.get('project_folder_name', '')}".lower()
            sc = sum(3 for tok in clean_tokens if tok in hay)
            if sc > 0:
                scored.append((sc, m))
        if scored:
            scored.sort(key=lambda x: -x[0])
            return scored[0][1]

    # Prefer AWAITING_APPROVAL first, then latest DONE
    awaiting = next((m for m in candidates if str(m.get("status") or "").upper() == "AWAITING_APPROVAL"), None)
    return awaiting or candidates[0]


def create_or_handle_secretary_turn(
    message: str,
    secretary_id: Optional[str],
    invoke_llm_fn: Callable[[Dict[str, Any], str], Dict[str, Any]],
    launch_mission_fn: Callable[[str, str], Dict[str, Any]],
    active_missions: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Main entry point when the user talks to their Secretary (`전담 비서`):
      1. Quick verbal approval/cancellation if a `PENDING_CONFIRM` proposal exists.
      2. Real-time office status / pending approval briefing if the user asks for status.
      3. Structured Dispatch Proposal (`기획안`) generation across the user's configured teams:
         - In `plan_confirm` mode (default): saves `PENDING_CONFIRM` proposal and returns card for user approval.
         - In `auto_dispatch` mode: immediately launches missions on the target teams and reports start/status.
    """
    msg = str(message or "").strip()
    if not msg:
        return {"ok": False, "error": "전담 비서에게 전달할 내용을 입력해 주세요."}

    chars = _load_raw_chars()
    sec_char, is_designated = resolve_active_secretary(secretary_id, chars)
    sec_id = sec_char["id"]
    sec_name = str(sec_char.get("name") or f"비서 #{sec_id}")
    cfg = load_secretary_settings()
    proposals = _load_proposals()
    latest_pending = next((p for p in proposals if p.get("status") == "PENDING_CONFIRM"), None)

    # 1) Verbal quick-confirm or quick-cancel of the latest pending proposal
    if latest_pending and _QUICK_APPROVE_RE.match(msg):
        return confirm_secretary_proposal(
            proposal_id=latest_pending["proposal_id"],
            edited_dispatches=None,
            action="confirm",
            launch_mission_fn=launch_mission_fn,
            secretary_id=sec_id,
        )

    if latest_pending and _QUICK_CANCEL_RE.match(msg):
        return confirm_secretary_proposal(
            proposal_id=latest_pending["proposal_id"],
            edited_dispatches=None,
            action="cancel",
            launch_mission_fn=launch_mission_fn,
            secretary_id=sec_id,
        )

    # 1.5) Deliverable comprehensive report + file links request
    if _REPORT_REQUEST_RE.search(msg):
        target_m = find_target_mission_for_report(msg, active_missions)
        if not target_m:
            return {
                "ok": True,
                "kind": "chat",
                "secretary": {"id": sec_id, "name": sec_name, "is_designated": is_designated},
                "reply": "현재 보고서를 작성할 완료 또는 결재 대기 중인 프로젝트 기록이 없습니다.",
                "proposal": None,
                "settings": cfg,
            }
        rep_doc = build_comprehensive_secretary_report(
            mission=target_m,
            secretary_id=sec_id,
            invoke_llm_fn=invoke_llm_fn,
        )
        rep_doc["settings"] = cfg
        return rep_doc

    # 2) Real-time status briefing without wasting mission launches
    if _STATUS_QUERY_RE.search(msg) and len(msg) <= 42:
        running = [m for m in active_missions if str(m.get("status") or "").upper() == "RUNNING"]
        awaiting = [m for m in active_missions if str(m.get("status") or "").upper() == "AWAITING_APPROVAL"]
        hands = [f"#{cid} {c.get('name')}" for cid, c in sorted(chars.items()) if c.get("handRaised")]

        lines = [f"[{sec_name} 현황 브리핑]"]
        if running:
            lines.append(f"• 현재 가동 중인 팀 프로젝트 {len(running)}건: " + ", ".join(f"[{m.get('team_name')}] {str(m.get('goal') or '')[:28]}" for m in running[:4]))
        else:
            lines.append("• 현재 실행 중인 팀 파이프라인 미션은 없습니다.")
        if awaiting:
            lines.append(f"• 최종 결재 대기 보고서 {len(awaiting)}건: " + ", ".join(f"[{m.get('team_name')}] ({m.get('mission_id')})" for m in awaiting[:4]))
        if hands:
            lines.append(f"• 확인 대기(손들기) 직원 {len(hands)}명: " + ", ".join(hands[:6]))
        if latest_pending:
            lines.append(f"• 발주 확인 대기 중인 기획안 1건: '{latest_pending.get('title')}' — 승인하시면 즉시 발주합니다.")
        reply_txt = "\n".join(lines)
        return {
            "ok": True,
            "kind": "status_briefing",
            "secretary": {"id": sec_id, "name": sec_name, "is_designated": is_designated},
            "reply": reply_txt,
            "proposal": latest_pending,
            "settings": cfg,
        }

    # 3) Build multi-team Dispatch Proposal (`기획안`) + Staffing Gap Audit (`담당자 공백 점검 및 자동 배치안`)
    active_tid, teams = _load_teams_doc()
    roster = build_relationship_roster(chars)
    heuristic_teams = _score_teams_heuristic(msg, teams, active_tid)
    audit_by_tid = _audit_teams_part_staffing(teams, chars)

    teams_desc_lines = []
    for t in teams:
        tid_str = str(t.get("id") or "")
        lead_cid, lead_nm = _resolve_team_lead_info(t, roster)
        t_aud = audit_by_tid.get(tid_str) or {}
        part_summaries = []
        for p_inf in t_aud.get("parts") or []:
            if p_inf["member_ids"]:
                part_summaries.append(f"{p_inf['part_name']}({p_inf['part_id']}): {len(p_inf['member_ids'])}명 배정")
            else:
                part_summaries.append(f"⚠️ {p_inf['part_name']}({p_inf['part_id']}): 담당자 0명 [공백 — 배치 필요]")
        teams_desc_lines.append(
            f"- team_id=\"{tid_str}\" | 팀명=\"{t.get('name')}\" | 층={t.get('floor', '1F')} | 총괄=#{lead_cid} {lead_nm} | 설명={t.get('description', '')}\n"
            f"  · 파트별 인원 현황: {' / '.join(part_summaries) if part_summaries else '기본 파트 구성'}"
        )
    teams_context = "\n".join(teams_desc_lines)
    workspace_skills_ctx = _list_workspace_skills_summary()

    planner_prompt = (
        f"당신은 대표님 직속 전담 비서 '{sec_name}'입니다.\n"
        f"대표님의 제안/지시문을 분석해 (1) 가장 적합한 1개 이상의 수행 팀 선정 및 구체적 지시문 작성, "
        f"(2) 선정한 팀 내 담당자가 0명인 공백 파트 충원 및 이번 프로젝트에 필수적인 도메인 특화 담당업무(기존 파트에 없는 전문 업무) 신설·전담 직원 배치 계획(`staffing_plan`)을 JSON으로 작성하세요.\n\n"
        f"[등록된 팀 및 파트별 담당자 현황]\n{teams_context}\n\n"
        f"[설치된 워크스페이스 전문 스킬 목록 (.agents/skills)]\n{workspace_skills_ctx}\n\n"
        f"[스킬 연동 필수 규칙]\n"
        f"- 대표님 요청과 일치하는 설치 스킬(예: 블로그 포스팅/사기아웃 → `sagiout-blog-pipeline`)이 있으면 `staffing_plan`의 해당 직원 `skills` 배열에 **정확한 영문 스킬 ID(`sagiout-blog-pipeline` 등)를 반드시 포함**하세요.\n"
        f"- 해당 스킬에 고유한 문체·구조·금지 포맷 규칙이 정해져 있는 경우 임의로 \"SEO 보고서·요약 표·체크리스트\" 형식을 강제하지 말고 장착된 스킬 지침을 따르도록 `goal`과 `part_instruction`을 작성하세요.\n\n"
        f"[대표님 말씀]\n{msg}\n\n"
        f"반드시 아래 JSON 형식으로만 응답하세요 (코드블록 없이 순수 JSON 권장):\n"
        f"{{\n"
        f'  "kind": "proposal",\n'
        f'  "title": "기획안 핵심 제목 (28자 이내)",\n'
        f'  "secretary_reply": "대표님께 드리는 기획 요약·신규 배정 업무/직원 배치 내역 및 승인 요청 멘트 (2~4문장, 아부 금지, 사실 중심)",\n'
        f'  "dispatches": [\n'
        f"    {{\n"
        f'      "team_id": "위 목록의 정확한 team_id",\n'
        f'      "goal": "해당 팀 총괄팀장에게 전달할 구체적이고 실행 가능한 프로젝트 상세 지시문",\n'
        f'      "rationale": "이 팀에 배정한 이유 (1문장)"\n'
        f"    }}\n"
        f"  ],\n"
        f'  "staffing_plan": [\n'
        f"    {{\n"
        f'      "team_id": "배치할 대상 team_id",\n'
        f'      "part_id": "기존 공백 part_id 그대로 입력하거나 신규 파트면 PART_영문대문자_코드",\n'
        f'      "part_name": "담당업무 파트명 (예: 여행·숙박 도메인·예약설계 파트 담당)",\n'
        f'      "stage_label": "파이프라인 단계명 (16자 이내)",\n'
        f'      "part_kind": "research | structure | build | custom 중 택1",\n'
        f'      "part_instruction": "해당 파트 전담 직원이 수행할 구체적 업무 지침 (2~3문장)",\n'
        f'      "agent_name": "배치할 전담 AI 직원 이름 (예: 숙박·OTA 도메인 기획 AI)",\n'
        f'      "org_rank": "PART_LEAD",\n'
        f'      "skills": ["전문 스킬1", "전문 스킬2", "전문 스킬3"],\n'
        f'      "rationale": "담당업무 배정 및 직원 배치 사유 (1문장)"\n'
        f"    }}\n"
        f"  ]\n"
        f"}}\n"
        f"만약 단순 일상 대화나 발주가 전혀 필요 없는 일반 질문이면 \"kind\": \"chat\", \"secretary_reply\": \"답변 내용\", \"dispatches\": [], \"staffing_plan\": [] 로 응답하세요."
    )

    llm_obj: Optional[Dict[str, Any]] = None
    try:
        llm_res = invoke_llm_fn(sec_char, planner_prompt)
        llm_obj = _extract_json_block(str((llm_res or {}).get("answer") or ""))
    except Exception:
        llm_obj = None

    team_by_id = {str(t.get("id")): t for t in teams}
    if llm_obj and str(llm_obj.get("kind") or "").lower() == "chat" and not llm_obj.get("dispatches"):
        reply_chat = str(llm_obj.get("secretary_reply") or "확인했습니다.").strip()
        return {
            "ok": True,
            "kind": "chat",
            "secretary": {"id": sec_id, "name": sec_name, "is_designated": is_designated},
            "reply": reply_chat,
            "proposal": None,
            "settings": cfg,
        }

    dispatches_built: List[Dict[str, Any]] = []
    if llm_obj and isinstance(llm_obj.get("dispatches"), list):
        for item in llm_obj["dispatches"]:
            if not isinstance(item, dict):
                continue
            tid = str(item.get("team_id") or "").strip()
            t_obj = team_by_id.get(tid)
            if not t_obj:
                # Try matching by team_name substring
                t_nm_guess = str(item.get("team_name") or tid).strip()
                t_obj = next((t for t in teams if t_nm_guess and (t_nm_guess in str(t.get("name")) or str(t.get("name")) in t_nm_guess)), None)
            if not t_obj:
                continue
            if any(d["team_id"] == t_obj["id"] for d in dispatches_built):
                continue
            lead_cid, lead_nm = _resolve_team_lead_info(t_obj, roster)
            goal_txt = str(item.get("goal") or msg).strip() or msg
            rat_txt = str(item.get("rationale") or f"{t_obj.get('name')} 전담 영역에 부합하여 배정").strip()
            dispatches_built.append(
                {
                    "team_id": str(t_obj["id"]),
                    "team_name": str(t_obj.get("name") or t_obj["id"]),
                    "team_floor": str(t_obj.get("floor") or "1F"),
                    "team_color": str(t_obj.get("color") or "#0f6848"),
                    "lead_id": lead_cid,
                    "lead_name": lead_nm,
                    "goal": goal_txt,
                    "rationale": rat_txt,
                    "enabled": True,
                }
            )

    if not dispatches_built:
        for t_obj in heuristic_teams:
            lead_cid, lead_nm = _resolve_team_lead_info(t_obj, roster)
            dispatches_built.append(
                {
                    "team_id": str(t_obj["id"]),
                    "team_name": str(t_obj.get("name") or t_obj["id"]),
                    "team_floor": str(t_obj.get("floor") or "1F"),
                    "team_color": str(t_obj.get("color") or "#0f6848"),
                    "lead_id": lead_cid,
                    "lead_name": lead_nm,
                    "goal": msg,
                    "rationale": f"제안 내용과 [{t_obj.get('name')}] 전문 분야 매칭",
                    "enabled": True,
                }
            )

    staffing_plan = _normalize_and_complete_staffing_plan(
        raw_staffing=(llm_obj or {}).get("staffing_plan"),
        dispatches_built=dispatches_built,
        audit_by_tid=audit_by_tid,
        chars=chars,
        user_message=msg,
    )

    prop_id = f"prop-{int(time.time() * 1000) % 1000000:06d}-{secrets.randbelow(90) + 10}"
    title_txt = str((llm_obj or {}).get("title") or (msg[:24] + ("…" if len(msg) > 24 else ""))).strip()
    target_names_str = ", ".join(f"[{d['team_name']}]" for d in dispatches_built)
    staffing_brief = (
        f" 아울러 담당자가 없던 업무 {len(staffing_plan)}건("
        + ", ".join(f"#{s['agent_id']} {s['agent_name']} → {s['part_name']}" for s in staffing_plan[:4])
        + ")의 전담 인원 배치안도 함께 수립했습니다."
        if staffing_plan
        else ""
    )
    default_sec_reply = (
        f"제안하신 내용을 바탕으로 {target_names_str} 배정 기획안을 정리했습니다.{staffing_brief} "
        f"아래 배치 계획과 팀별 지시안을 확인하신 뒤 승인해 주시면 인원 배치와 발주를 즉시 실행하겠습니다."
    )
    raw_sec_reply = str((llm_obj or {}).get("secretary_reply") or "").strip()
    if raw_sec_reply and staffing_plan and "배치" not in raw_sec_reply and "충원" not in raw_sec_reply:
        sec_reply = f"{raw_sec_reply}\n{staffing_brief.strip()}"
    else:
        sec_reply = raw_sec_reply or default_sec_reply

    proposal_doc: Dict[str, Any] = {
        "proposal_id": prop_id,
        "title": title_txt,
        "user_request": msg,
        "secretary_id": sec_id,
        "secretary_name": sec_name,
        "secretary_reply": sec_reply,
        "dispatch_mode": cfg["dispatch_mode"],
        "status": "PENDING_CONFIRM",
        "dispatches": dispatches_built,
        "staffing_plan": staffing_plan,
        "staffing_applied": [],
        "launched_missions": [],
        "created_at": _utc_now_iso(),
        "updated_at": _utc_now_iso(),
    }

    proposals.insert(0, proposal_doc)
    _save_proposals(proposals)

    # Mode B (`auto_dispatch`): immediately launch without waiting for confirmation!
    if cfg["dispatch_mode"] == "auto_dispatch":
        auto_res = confirm_secretary_proposal(
            proposal_id=prop_id,
            edited_dispatches=dispatches_built,
            action="confirm",
            launch_mission_fn=launch_mission_fn,
            secretary_id=sec_id,
        )
        auto_res["auto_dispatched"] = True
        return auto_res

    # Mode A (`plan_confirm` — DEFAULT): present proposal card first & wait for user approval
    return {
        "ok": True,
        "kind": "proposal_ready",
        "auto_dispatched": False,
        "secretary": {"id": sec_id, "name": sec_name, "is_designated": is_designated},
        "reply": sec_reply,
        "proposal": proposal_doc,
        "settings": cfg,
    }


def confirm_secretary_proposal(
    proposal_id: str,
    edited_dispatches: Optional[List[Dict[str, Any]]],
    action: str,
    launch_mission_fn: Callable[[str, str], Dict[str, Any]],
    secretary_id: Optional[str] = None,
    edited_staffing: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    with _SEC_LOCK:
        proposals = _load_proposals()
        target = next((p for p in proposals if p.get("proposal_id") == proposal_id), None)
        if not target:
            return {"ok": False, "error": f"해당 기획안을 찾을 수 없습니다: {proposal_id}"}

        chars = _load_raw_chars()
        sec_char, is_designated = resolve_active_secretary(secretary_id or target.get("secretary_id"), chars)
        sec_id = sec_char["id"]
        sec_name = str(sec_char.get("name") or f"비서 #{sec_id}")

        act_norm = str(action or "confirm").strip().lower()
        if act_norm == "cancel":
            target["status"] = "CANCELLED"
            target["updated_at"] = _utc_now_iso()
            _save_proposals(proposals)
            return {
                "ok": True,
                "kind": "proposal_cancelled",
                "secretary": {"id": sec_id, "name": sec_name, "is_designated": is_designated},
                "reply": f"'{target.get('title')}' 기획안 발주를 보류·취소했습니다.",
                "proposal": target,
                "settings": load_secretary_settings(),
            }

        if target.get("status") == "DISPATCHED":
            return {
                "ok": True,
                "kind": "already_dispatched",
                "secretary": {"id": sec_id, "name": sec_name, "is_designated": is_designated},
                "reply": f"이미 발주가 완료된 기획안입니다 ({len(target.get('launched_missions') or [])}개 팀 가동).",
                "proposal": target,
                "settings": load_secretary_settings(),
            }

        final_dispatches = target.get("dispatches") or []
        if isinstance(edited_dispatches, list) and edited_dispatches:
            by_tid = {str(d.get("team_id")): d for d in final_dispatches if isinstance(d, dict)}
            merged_list: List[Dict[str, Any]] = []
            for ed in edited_dispatches:
                if not isinstance(ed, dict):
                    continue
                tid = str(ed.get("team_id") or "").strip()
                if not tid:
                    continue
                base = dict(by_tid.get(tid) or ed)
                if "goal" in ed and str(ed["goal"]).strip():
                    base["goal"] = str(ed["goal"]).strip()
                base["enabled"] = bool(ed.get("enabled", True))
                merged_list.append(base)
            if merged_list:
                final_dispatches = merged_list
                target["dispatches"] = final_dispatches

        active_items = [d for d in final_dispatches if d.get("enabled", True)]
        if not active_items:
            return {"ok": False, "error": "발주할 대상 팀을 최소 1개 이상 선택해 주세요."}

        active_team_set = {str(d.get("team_id") or "").strip() for d in active_items}
        staffing_plan = target.get("staffing_plan") if isinstance(target.get("staffing_plan"), list) else []
        if isinstance(edited_staffing, list) and staffing_plan:
            enabled_by_sid = {
                str(es.get("staffing_id") or ""): bool(es.get("enabled", True))
                for es in edited_staffing
                if isinstance(es, dict) and es.get("staffing_id")
            }
            for sp_item in staffing_plan:
                sid_k = str(sp_item.get("staffing_id") or "")
                if sid_k in enabled_by_sid:
                    sp_item["enabled"] = enabled_by_sid[sid_k]
        # Only apply staffing for teams that are actually enabled for dispatch
        scoped_staffing = [
            sp for sp in staffing_plan
            if isinstance(sp, dict) and sp.get("enabled", True) and str(sp.get("team_id") or "") in active_team_set
        ]
        applied_staffing = apply_proposal_staffing_plan(scoped_staffing) if scoped_staffing else []
        target["staffing_applied"] = applied_staffing
        _save_proposals(proposals)

    # Release _SEC_LOCK before invoking launch_mission_fn (which acquires _STATE_LOCK in server.py) to prevent AB-BA lock inversion
    launched: List[Dict[str, Any]] = []
    errors: List[Dict[str, Any]] = []
    office_exchanges: List[Dict[str, Any]] = []

    for d in active_items:
        tid = str(d.get("team_id") or "").strip()
        goal_str = str(d.get("goal") or target.get("user_request") or "").strip()
        res = launch_mission_fn(tid, goal_str)
        if res.get("ok") or res.get("status") == "started":
            launched.append(
                {
                    "team_id": tid,
                    "team_name": res.get("team_name") or d.get("team_name"),
                    "mission_id": res.get("mission_id"),
                    "goal": goal_str,
                    "lead_id": d.get("lead_id") or "01",
                    "lead_name": d.get("lead_name") or "총괄팀장",
                }
            )
            office_exchanges.append(
                {
                    "from_id": sec_id,
                    "from_name": sec_name,
                    "to_id": d.get("lead_id") or "01",
                    "to_name": d.get("lead_name") or "총괄팀장",
                    "kind": "delegate",
                    "reply": f"[{d.get('team_name')}] 프로젝트 착수 지시 수령 완료 ({res.get('mission_id')})",
                }
            )
        else:
            errors.append(
                {
                    "team_id": tid,
                    "team_name": d.get("team_name") or tid,
                    "error": res.get("error") or "발주 실패",
                }
            )

    with _SEC_LOCK:
        proposals = _load_proposals()
        target = next((p for p in proposals if p.get("proposal_id") == proposal_id), target)
        if launched:
            target["status"] = "DISPATCHED"
            target["staffing_applied"] = applied_staffing
            target["launched_missions"] = launched
            target["dispatch_errors"] = errors
            target["updated_at"] = _utc_now_iso()
            _save_proposals(proposals)
            set_employee_hand_raised(sec_id, False, "")

            staff_note = (
                f" 전담 인원 {len(applied_staffing)}명("
                + ", ".join(f"#{s['agent_id']} {s['agent_name']}[{s['floor']}]" for s in applied_staffing)
                + ")을 담당 파트와 좌석에 즉시 배치하고, "
                if applied_staffing
                else " "
            )
            team_summary = ", ".join(f"[{m['team_name']} → {m['mission_id']}]" for m in launched)
            err_note = f" (진행 중 중복 보류 {len(errors)}건: {errors[0]['error']})" if errors else ""
            reply_msg = f"승인 확인되어{staff_note}{team_summary} 발주를 완료했습니다.{err_note} 완료되는 대로 산출물 종합 보고서와 파일 링크를 준비해 보고드리겠습니다."
            return {
                "ok": True,
                "kind": "proposal_dispatched",
                "secretary": {"id": sec_id, "name": sec_name, "is_designated": is_designated},
                "reply": reply_msg,
                "proposal": target,
                "staffing_applied": applied_staffing,
                "launched_missions": launched,
                "errors": errors,
                "exchanges": office_exchanges,
                "settings": load_secretary_settings(),
            }

        err_msg = errors[0]["error"] if errors else "모든 대상 팀이 현재 다른 미션을 수행 중입니다."
        return {
            "ok": False,
            "error": err_msg,
            "errors": errors,
            "proposal": target,
        }
