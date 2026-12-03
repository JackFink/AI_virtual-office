"""
작업 시연 녹화기 & AI 재실행기 ("Show a Bot How It's Done")
- 사용자의 실제 브라우저 클릭/입력/이동을 경량 CDP 이벤트 리스너로 캡처
- 비밀번호/토큰성 필드(`<input type="password">` 등)는 원문을 절대 저장하지 않고 `{{SECRET:label}}` 마스킹
- 저장 포맷: config/bots/routines/<routine_id>.json + <routine_id>.md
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

from backend import bot_memory, browser_agent
from backend.config_paths import BOT_ROUTINES_DIR, ensure_config_directories

_REC_LOCK = threading.RLock()
_ACTIVE_RECORDINGS: Dict[str, Dict[str, Any]] = {}

_SENSITIVE_KEY_RE = re.compile(r"(pass|pwd|secret|token|pin|otp|cvv|api[-_]?key)", re.IGNORECASE)

RECORDER_INJECT_JS = r"""(() => {
    if (window.__vincoRecorderInstalled) return true;
    window.__vincoRecorderInstalled = true;
    window.__vincoRecorderEvents = window.__vincoRecorderEvents || [];

    function isSecretField(el) {
        if (!el) return false;
        const tp = (el.getAttribute('type') || '').toLowerCase();
        if (tp === 'password') return true;
        const hint = [
            el.name || '',
            el.id || '',
            el.getAttribute('autocomplete') || '',
            el.getAttribute('aria-label') || '',
            el.getAttribute('placeholder') || ''
        ].join(' ').toLowerCase();
        return /(pass|pwd|secret|token|pin|otp|cvv|api_key|apikey)/.test(hint);
    }

    function buildSelector(el) {
        if (!el || el.nodeType !== 1) return '';
        if (el.id) return '#' + CSS.escape(el.id);
        const testId = el.getAttribute('data-testid');
        if (testId) return '[data-testid="' + testId.replace(/"/g, '\\"') + '"]';
        const name = el.getAttribute('name');
        if (name) return el.tagName.toLowerCase() + '[name="' + name.replace(/"/g, '\\"') + '"]';
        const parts = [];
        let cur = el;
        while (cur && cur.nodeType === 1 && parts.length < 5) {
            let seg = cur.tagName.toLowerCase();
            if (cur.id) {
                parts.unshift('#' + CSS.escape(cur.id));
                break;
            }
            const parent = cur.parentElement;
            if (parent) {
                const sameTag = Array.from(parent.children).filter(c => c.tagName === cur.tagName);
                if (sameTag.length > 1) {
                    seg += ':nth-of-type(' + (sameTag.indexOf(cur) + 1) + ')';
                }
            }
            parts.unshift(seg);
            cur = parent;
        }
        return parts.join(' > ');
    }

    function labelFor(el) {
        if (!el) return '';
        return (
            el.getAttribute('aria-label') ||
            el.getAttribute('placeholder') ||
            el.getAttribute('name') ||
            el.id ||
            (el.innerText || '').trim().slice(0, 48) ||
            el.tagName.toLowerCase()
        );
    }

    document.addEventListener('click', (ev) => {
        const t = ev.target && ev.target.closest ? ev.target.closest('a,button,input,textarea,select,[role="button"],[role="link"]') || ev.target : ev.target;
        if (!t || t.nodeType !== 1) return;
        const tag = (t.tagName || '').toLowerCase();
        if (tag === 'input' || tag === 'textarea' || tag === 'select') return;
        window.__vincoRecorderEvents.push({
            action: 'click',
            selector: buildSelector(t),
            label: labelFor(t),
            value: '',
            is_secret: false,
            url: location.href,
            ts: Date.now()
        });
    }, true);

    function recordFieldValue(ev) {
        const t = ev.target;
        if (!t || !['INPUT', 'TEXTAREA', 'SELECT'].includes(t.tagName)) return;
        const lbl = labelFor(t).replace(/[^a-zA-Z0-9가-힣_-]+/g, '_').replace(/^_+|_+$/g, '') || 'secret';
        const secret = isSecretField(t);
        const val = secret ? ('{{SECRET:' + lbl + '}}') : String(t.value || '');
        window.__vincoRecorderEvents.push({
            action: t.tagName === 'SELECT' ? 'select' : 'type',
            selector: buildSelector(t),
            label: labelFor(t),
            value: val,
            is_secret: secret,
            url: location.href,
            ts: Date.now()
        });
    }
    document.addEventListener('change', recordFieldValue, true);

    document.addEventListener('keydown', (ev) => {
        if (ev.key === 'Enter' && ev.target && ev.target.tagName === 'INPUT') {
            recordFieldValue({ target: ev.target });
            window.__vincoRecorderEvents.push({
                action: 'press',
                selector: buildSelector(ev.target),
                label: 'Enter',
                value: 'Enter',
                is_secret: false,
                url: location.href,
                ts: Date.now()
            });
        }
    }, true);

    return true;
})()"""


def _now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def sanitize_recorded_step(step: Dict[str, Any]) -> Dict[str, Any]:
    """비밀번호/토큰성 필드 입력값을 절대 평문 보관하지 않고 {{SECRET:label}}로 마스킹합니다."""
    clean = dict(step)
    action = str(clean.get("action") or "").lower()
    hint = f"{clean.get('selector', '')} {clean.get('label', '')}"
    val = str(clean.get("value") or "")
    is_sec = bool(clean.get("is_secret")) or (action in ("type", "input", "fill") and bool(_SENSITIVE_KEY_RE.search(hint)))
    if is_sec and not (val.startswith("{{SECRET:") and val.endswith("}}")):
        safe_lbl = re.sub(r"[^a-zA-Z0-9가-힣_-]+", "_", str(clean.get("label") or "password")).strip("_") or "password"
        val = f"{{{{SECRET:{safe_lbl}}}}}"
    clean["value"] = val
    clean["is_secret"] = is_sec
    return clean


def _ensure_recorder_script(cdp_port: int) -> None:
    try:
        target = browser_agent.get_active_page_target(cdp_port)
        if target:
            browser_agent.cdp_call(
                cdp_port,
                "Page.addScriptToEvaluateOnNewDocument",
                {"source": RECORDER_INJECT_JS},
            )
        browser_agent.cdp_eval(cdp_port, RECORDER_INJECT_JS)
    except Exception:
        pass


def start_recording(bot_id: str, cdp_port: int, start_url: Optional[str] = None) -> Dict[str, Any]:
    if start_url:
        browser_agent.navigate(cdp_port, start_url, wait_sec=1.5)
    _ensure_recorder_script(cdp_port)
    info = browser_agent.get_page_info(cdp_port)
    rec = {
        "recording_id": f"rec-{secrets.token_hex(3)}",
        "bot_id": bot_id,
        "cdp_port": int(cdp_port),
        "start_url": str(info.get("url") or start_url or ""),
        "started_at": _now_iso(),
        "steps": [],
        "active": True,
    }
    with _REC_LOCK:
        _ACTIVE_RECORDINGS[bot_id] = rec
    return dict(rec)


def poll_recording(bot_id: str) -> Dict[str, Any]:
    with _REC_LOCK:
        rec = _ACTIVE_RECORDINGS.get(bot_id)
        if not rec or not rec.get("active"):
            return {"active": False, "steps": []}
        cdp_port = int(rec["cdp_port"])

    _ensure_recorder_script(cdp_port)
    drained = []
    try:
        res = browser_agent.cdp_eval(
            cdp_port,
            "(() => { const ev = window.__vincoRecorderEvents || []; window.__vincoRecorderEvents = []; return ev; })()",
        )
        if isinstance(res, list):
            drained = res
    except Exception:
        pass

    with _REC_LOCK:
        rec = _ACTIVE_RECORDINGS.get(bot_id)
        if not rec:
            return {"active": False, "steps": []}
        steps: List[Dict[str, Any]] = rec["steps"]
        for raw_ev in drained:
            if not isinstance(raw_ev, dict):
                continue
            step = sanitize_recorded_step(raw_ev)
            if (
                steps
                and steps[-1].get("action") == step.get("action")
                and steps[-1].get("selector") == step.get("selector")
                and steps[-1].get("action") == "type"
            ):
                steps[-1] = {**step, "step_no": steps[-1]["step_no"]}
            else:
                step["step_no"] = len(steps) + 1
                steps.append(step)
        return {
            "active": True,
            "recording_id": rec["recording_id"],
            "bot_id": bot_id,
            "start_url": rec["start_url"],
            "step_count": len(steps),
            "steps": list(steps),
        }


def stop_and_save_routine(
    bot_id: str,
    name: str = "",
    description: str = "",
    routine_id: Optional[str] = None,
) -> Dict[str, Any]:
    ensure_config_directories()
    snapshot = poll_recording(bot_id)
    with _REC_LOCK:
        rec = _ACTIVE_RECORDINGS.pop(bot_id, None) or snapshot
    rid = re.sub(r"[^a-zA-Z0-9_-]+", "-", str(routine_id or "").strip().lower()).strip("-_")
    if not rid:
        rid = f"rtn-{secrets.token_hex(3)}"
    steps = [sanitize_recorded_step(s) for s in (rec.get("steps") or [])]
    for idx, s in enumerate(steps, 1):
        s["step_no"] = idx

    routine = {
        "schema_version": 1,
        "id": rid,
        "bot_id": bot_id,
        "name": str(name or f"시연 루틴 ({rid})").strip()[:80],
        "description": str(description or "사용자가 브라우저에서 직접 시연해 저장한 작업 루틴").strip()[:500],
        "start_url": str(rec.get("start_url") or ""),
        "step_count": len(steps),
        "steps": steps,
        "created_at": _now_iso(),
        "updated_at": _now_iso(),
    }
    json_path = BOT_ROUTINES_DIR / f"{rid}.json"
    tmp = json_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(routine, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, json_path)

    md_lines = [
        f"# 시연 루틴: {routine['name']} (`{rid}`)",
        "",
        f"- **봇 ID**: `{bot_id}`",
        f"- **시작 URL**: {routine['start_url'] or '-'}",
        f"- **단계 수**: {len(steps)}단계",
        "",
        "## 실행 단계",
        "",
    ]
    for s in steps:
        val_disp = s.get("value") or ""
        md_lines.append(
            f"{s['step_no']}. `{s.get('action')}` · 대상 `{s.get('selector')}`"
            + (f" ({s.get('label')})" if s.get("label") else "")
            + (f" → 값 `{val_disp}`" if val_disp else "")
        )
    (BOT_ROUTINES_DIR / f"{rid}.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    return routine


def list_routines(bot_id: Optional[str] = None) -> List[Dict[str, Any]]:
    ensure_config_directories()
    out: List[Dict[str, Any]] = []
    for p in sorted(BOT_ROUTINES_DIR.glob("*.json"), key=lambda x: x.stat().st_mtime, reverse=True):
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(obj, dict) and obj.get("id"):
                if bot_id and str(obj.get("bot_id") or "") != bot_id:
                    continue
                out.append(obj)
        except Exception:
            continue
    return out


def get_routine(routine_id: str) -> Optional[Dict[str, Any]]:
    rid = str(routine_id or "").strip()
    p = BOT_ROUTINES_DIR / f"{rid}.json"
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def delete_routine(routine_id: str) -> bool:
    rid = str(routine_id or "").strip()
    removed = False
    for ext in (".json", ".md"):
        p = BOT_ROUTINES_DIR / f"{rid}{ext}"
        if p.exists():
            p.unlink()
            removed = True
    return removed


def replay_routine(
    bot_id: str,
    routine_id: str,
    cdp_port: int,
    secrets_map: Optional[Dict[str, str]] = None,
    start_step_index: int = 0,
    pause_on_human_gate: bool = True,
) -> Dict[str, Any]:
    """저장된 시연 루틴을 단계별로 재실행하며, 보안 게이트 감지 시 즉시 정지·승인 요청을 생성합니다."""
    routine = get_routine(routine_id)
    if not routine:
        return {"ok": False, "status": "FAILED", "error": f"루틴을 찾을 수 없습니다: {routine_id}"}

    started_at = _now_iso()
    run_id = f"run-{int(time.time()*1000)%1000000}"
    start_url = str(routine.get("start_url") or "").strip()
    if start_step_index == 0 and start_url:
        browser_agent.navigate(cdp_port, start_url, wait_sec=1.5)

    steps = routine.get("steps") or []
    executed: List[Dict[str, Any]] = []
    for idx in range(max(0, int(start_step_index)), len(steps)):
        st = steps[idx]
        if pause_on_human_gate:
            gate = browser_agent.detect_human_gate(cdp_port)
            if gate.get("needs_human"):
                shot = ""
                try:
                    shot = browser_agent.capture_screenshot_b64(cdp_port)
                except Exception:
                    pass
                apr = bot_memory.create_approval_request(
                    bot_id=bot_id,
                    reason=str(gate.get("reason") or "사람의 직접 확인이 필요합니다."),
                    gate_type=str(gate.get("gate_type") or "human_gate"),
                    action_desc=f"루틴 [{routine.get('name')}] {idx+1}단계 전 인간 개입 필요",
                    target_url=str(gate.get("url") or start_url),
                    run_id=run_id,
                    screenshot_b64=shot,
                    resume_payload={
                        "routine_id": routine_id,
                        "next_step_index": idx,
                    },
                )
                bot_memory.append_bot_run(
                    bot_id,
                    {
                        "run_id": run_id,
                        "trigger": "replay",
                        "status": "AWAITING_APPROVAL",
                        "routine_id": routine_id,
                        "approval_id": apr["id"],
                        "target_url": str(gate.get("url") or start_url),
                        "summary": f"{idx+1}단계에서 {gate.get('gate_type')} 감지로 승인 대기 전환",
                        "started_at": started_at,
                    },
                )
                return {
                    "ok": False,
                    "status": "AWAITING_APPROVAL",
                    "approval": apr,
                    "executed_steps": executed,
                    "paused_at_step": idx,
                }

        res = browser_agent.perform_action(
            cdp_port=cdp_port,
            action=str(st.get("action") or ""),
            selector=str(st.get("selector") or ""),
            value=str(st.get("value") or ""),
            secrets_map=secrets_map,
        )
        if res.get("needs_human"):
            shot = ""
            try:
                shot = browser_agent.capture_screenshot_b64(cdp_port)
            except Exception:
                pass
            apr = bot_memory.create_approval_request(
                bot_id=bot_id,
                reason=str(res.get("reason") or "비밀 변수 입력 또는 사람 승인 필요"),
                gate_type=str(res.get("gate_type") or "secret_required"),
                action_desc=f"루틴 [{routine.get('name')}] {idx+1}단계: {st.get('label') or st.get('selector')}",
                target_url=start_url,
                run_id=run_id,
                screenshot_b64=shot,
                resume_payload={
                    "routine_id": routine_id,
                    "next_step_index": idx,
                    "secret_key": res.get("secret_key", ""),
                },
            )
            bot_memory.append_bot_run(
                bot_id,
                {
                    "run_id": run_id,
                    "trigger": "replay",
                    "status": "AWAITING_APPROVAL",
                    "routine_id": routine_id,
                    "approval_id": apr["id"],
                    "summary": apr["reason"],
                    "started_at": started_at,
                },
            )
            return {
                "ok": False,
                "status": "AWAITING_APPROVAL",
                "approval": apr,
                "executed_steps": executed,
                "paused_at_step": idx,
            }
        executed.append({"step_no": st.get("step_no", idx + 1), "action": st.get("action"), "result": res})
        if not res.get("ok"):
            bot_memory.append_bot_run(
                bot_id,
                {
                    "run_id": run_id,
                    "trigger": "replay",
                    "status": "FAILED",
                    "routine_id": routine_id,
                    "summary": f"{idx+1}단계 실행 실패: {res.get('error', '')}",
                    "started_at": started_at,
                },
            )
            return {"ok": False, "status": "FAILED", "error": res.get("error"), "executed_steps": executed}

    info = browser_agent.extract_text(cdp_port, max_chars=1500)
    bot_memory.append_bot_memory(
        bot_id,
        fact=f"시연 루틴 '{routine.get('name')}' ({len(executed)}단계) 재실행 완료 @ {info.get('url', '')}",
        source="routine_replay",
        last_url=info.get("url") or start_url,
    )
    bot_memory.append_bot_run(
        bot_id,
        {
            "run_id": run_id,
            "trigger": "replay",
            "status": "DONE",
            "routine_id": routine_id,
            "target_url": str(info.get("url") or start_url),
            "summary": f"루틴 '{routine.get('name')}' {len(executed)}단계 재실행 완료 (제목: {info.get('title', '')})",
            "started_at": started_at,
        },
    )
    return {
        "ok": True,
        "status": "DONE",
        "run_id": run_id,
        "executed_steps": executed,
        "page_info": info,
    }
