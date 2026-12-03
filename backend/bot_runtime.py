"""
자율 AI 봇 런타임 오케스트레이터 (스케줄 실행 · 메신저 명령 라우팅 · 승인 재개 · 브라우저 AI 작업)
"""
from __future__ import annotations

import threading
import time
from datetime import datetime
from typing import Any, Callable, Dict, Optional

from backend import (
    bot_memory,
    bot_scheduler,
    browser_agent,
    channel_bridge,
    local_llm_client,
    routine_recorder,
    workstation_manager,
)

_LOCK = threading.RLock()
_ASK_LLM_FN: Optional[Callable[..., Dict[str, Any]]] = None
_DISPATCH_MISSION_FN: Optional[Callable[[str, str], Dict[str, Any]]] = None
_SCHED_DAEMON: Optional[bot_scheduler.BotSchedulerDaemon] = None
_CHAN_DAEMON: Optional[channel_bridge.ChannelBridgeDaemon] = None


def _now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def configure_callbacks(
    ask_llm_fn: Optional[Callable[..., Dict[str, Any]]] = None,
    dispatch_mission_fn: Optional[Callable[[str, str], Dict[str, Any]]] = None,
) -> None:
    global _ASK_LLM_FN, _DISPATCH_MISSION_FN
    if ask_llm_fn is not None:
        _ASK_LLM_FN = ask_llm_fn
    if dispatch_mission_fn is not None:
        _DISPATCH_MISSION_FN = dispatch_mission_fn


def execute_bot_task(
    bot_id: str,
    prompt: str = "",
    trigger: str = "manual",
    routine_id: str = "",
    target_url: str = "",
    schedule_id: str = "",
    notify: bool = True,
    use_llm: bool = True,
) -> Dict[str, Any]:
    """단일 봇 작업(루틴 재실행 또는 격리 브라우저 점검 + AI 요약 + 메모리 저장)을 수행합니다."""
    bot = bot_memory.get_bot(bot_id)
    if not bot:
        return {"ok": False, "status": "FAILED", "error": f"봇을 찾을 수 없습니다: {bot_id}"}

    started_at = _now_iso()
    run_id = f"run-{int(time.time()*1000)%1000000}"
    bot_memory.set_bot_status(bot_id, "RUNNING")
    url_use = str(target_url or bot.get("start_url") or "").strip()

    try:
        # 1) 시연 루틴 지정 시 루틴 재실행
        if routine_id:
            ws = workstation_manager.start_workstation(
                bot_id, mode=str(bot.get("runtime_mode") or "auto"), start_url=url_use or None
            )
            cdp_port = int(ws["cdp_port"])
            rep = routine_recorder.replay_routine(bot_id, routine_id, cdp_port=cdp_port)
            if schedule_id:
                bot_scheduler.mark_schedule_executed(
                    schedule_id,
                    status=rep.get("status", "DONE"),
                    summary=str((rep.get("approval") or {}).get("reason") or rep.get("error") or "루틴 재실행 완료"),
                    advance_next=False,
                )
            if rep.get("status") == "AWAITING_APPROVAL":
                apr = rep.get("approval") or {}
                if notify:
                    channel_bridge.notify_channels(
                        f"승인 게이트 정지 · {bot['name']}",
                        f"{apr.get('reason', '사람 확인 필요')}\nURL: {apr.get('target_url', '')}\n승인ID: {apr.get('id', '')}",
                        approval_id=apr.get("id"),
                        category="approval_gate",
                    )
            else:
                bot_memory.set_bot_status(bot_id, "IDLE")
                if notify:
                    channel_bridge.notify_channels(
                        f"자율 봇 루틴 완료 · {bot['name']}",
                        f"루틴 `{routine_id}` 재실행 결과: {rep.get('status')}",
                        category="bot_run",
                    )
            return rep

        # 2) 일반 브라우저 점검 + AI 요약
        page_ctx = ""
        page_meta: Dict[str, Any] = {}
        if url_use:
            ws = workstation_manager.start_workstation(
                bot_id, mode=str(bot.get("runtime_mode") or "auto"), start_url=url_use
            )
            cdp_port = int(ws["cdp_port"])
            nav_url = workstation_manager.normalize_url_for_session(ws, url_use)
            browser_agent.navigate(cdp_port, nav_url, wait_sec=1.5)
            gate = browser_agent.detect_human_gate(cdp_port)
            if gate.get("needs_human"):
                shot = ""
                try:
                    shot = browser_agent.capture_screenshot_b64(cdp_port)
                except Exception:
                    pass
                apr = bot_memory.create_approval_request(
                    bot_id=bot_id,
                    reason=str(gate.get("reason") or "사람 확인이 필요합니다."),
                    gate_type=str(gate.get("gate_type") or "human_gate"),
                    action_desc=prompt or f"URL 점검: {url_use}",
                    target_url=str(gate.get("url") or url_use),
                    run_id=run_id,
                    screenshot_b64=shot,
                    resume_payload={"prompt": prompt, "target_url": url_use},
                )
                bot_memory.append_bot_run(
                    bot_id,
                    {
                        "run_id": run_id,
                        "trigger": trigger,
                        "status": "AWAITING_APPROVAL",
                        "approval_id": apr["id"],
                        "target_url": url_use,
                        "summary": apr["reason"],
                        "started_at": started_at,
                    },
                )
                if schedule_id:
                    bot_scheduler.mark_schedule_executed(
                        schedule_id, status="AWAITING_APPROVAL", summary=apr["reason"], advance_next=False
                    )
                if notify:
                    channel_bridge.notify_channels(
                        f"승인 게이트 정지 · {bot['name']}",
                        f"{apr['reason']}\nURL: {url_use}\n승인ID: {apr['id']}",
                        approval_id=apr["id"],
                        category="approval_gate",
                    )
                return {"ok": False, "status": "AWAITING_APPROVAL", "approval": apr}

            page_meta = browser_agent.extract_text(cdp_port, max_chars=2500)
            page_ctx = (
                f"\n[현재 브라우저 페이지]\nURL: {page_meta.get('url', '')}\n제목: {page_meta.get('title', '')}\n"
                f"본문 발췌:\n{page_meta.get('text', '')}\n"
            )

        mem_ctx = bot_memory.build_bot_prompt_context(bot_id)
        task_prompt = (
            f"{mem_ctx}{page_ctx}\n"
            f"[수행 요청]\n{prompt or '현재 화면의 핵심 상태와 주요 내용을 간결히 요약해 주세요.'}"
        )

        summary_text = ""
        llm_engine = ""
        llm_seconds = 0.0
        global_llm_cfg = local_llm_client.load_local_llm_config()
        raw_bot_prov = str(bot.get("llm_provider") or "inherit").strip().lower()
        llm_prov = str(global_llm_cfg.get("default_provider") or "auto_local_first").strip().lower() if raw_bot_prov in ("", "inherit") else raw_bot_prov
        llm_model = str(bot.get("llm_model") or "").strip() or str(global_llm_cfg.get("default_model") or "").strip()
        llm_base_url = str(bot.get("llm_base_url") or "").strip()

        if use_llm:
            want_local = llm_prov in ("auto_local_first", "lmstudio", "ollama") or llm_model.startswith(("ollama:", "lmstudio:"))
            local_attempted = False
            local_err = ""
            if want_local:
                local_attempted = True
                lres = local_llm_client.chat_completion_local(
                    prompt=task_prompt,
                    system_prompt=str(bot.get("system_prompt") or ""),
                    provider=llm_prov,
                    model=llm_model,
                    base_url=llm_base_url,
                )
                if lres.get("ok"):
                    summary_text = str(lres.get("reply") or "").strip()
                    llm_engine = f"{lres.get('provider')} / {lres.get('model')} ($0 무제한)"
                    llm_seconds = float(lres.get("seconds") or 0.0)
                else:
                    local_err = str(lres.get("error") or "")

            if not summary_text and llm_prov in ("lmstudio", "ollama"):
                raise RuntimeError(
                    local_err or f"지정된 로컬 LLM({llm_prov})이 응답하지 않습니다. Ollama(11434) 또는 LM Studio(1234) 서버를 확인해 주세요."
                )

            if not summary_text and _ASK_LLM_FN is not None and (not local_attempted or llm_prov in ("auto_local_first", "office_cli")):
                llm_res = _ASK_LLM_FN(
                    "research",
                    task_prompt,
                    agent_name=str(bot.get("name") or bot_id),
                    system_prompt=str(bot.get("system_prompt") or ""),
                    emp_id_override=str(bot.get("linked_employee_id") or "31"),
                    effort_level="low",
                )
                summary_text = str(llm_res.get("reply") or llm_res.get("answer") or llm_res.get("text") or "").strip()
                llm_engine = str(llm_res.get("label") or llm_res.get("provider") or "office_cli")

        if not summary_text:
            summary_text = (
                f"페이지 '{page_meta.get('title') or url_use or bot['name']}' 점검 완료 "
                f"(본문 {len(str(page_meta.get('text') or ''))}자 추출)."
            )

        bot_memory.append_bot_memory(
            bot_id,
            fact=f"[{trigger}] {summary_text[:500]}",
            summary=summary_text[:900],
            source=trigger,
            last_url=page_meta.get("url") or url_use or None,
        )
        bot_memory.append_bot_run(
            bot_id,
            {
                "run_id": run_id,
                "trigger": trigger,
                "status": "DONE",
                "target_url": str(page_meta.get("url") or url_use),
                "llm_engine": llm_engine,
                "llm_seconds": llm_seconds,
                "summary": summary_text[:900],
                "started_at": started_at,
            },
        )
        bot_memory.set_bot_status(bot_id, "IDLE")
        if schedule_id:
            bot_scheduler.mark_schedule_executed(schedule_id, status="DONE", summary=summary_text[:280], advance_next=False)
        if notify:
            channel_bridge.notify_channels(
                f"자율 봇 완료 · {bot['name']}",
                (f"[{llm_engine}]\n" if llm_engine else "") + summary_text[:950],
                category="bot_run",
            )
        return {
            "ok": True,
            "status": "DONE",
            "run_id": run_id,
            "llm_engine": llm_engine,
            "llm_seconds": llm_seconds,
            "summary": summary_text,
            "page": page_meta,
        }
    except Exception as exc:
        err = f"봇 작업 실행 오류: {exc}"
        bot_memory.set_bot_status(bot_id, "IDLE")
        bot_memory.append_bot_run(
            bot_id,
            {
                "run_id": run_id,
                "trigger": trigger,
                "status": "FAILED",
                "target_url": url_use,
                "summary": err,
                "started_at": started_at,
            },
        )
        if schedule_id:
            bot_scheduler.mark_schedule_executed(schedule_id, status="FAILED", summary=err[:280], advance_next=False)
        return {"ok": False, "status": "FAILED", "error": err}


def _on_schedule_due(sched: Dict[str, Any], trigger: str) -> None:
    sid = str(sched.get("id") or "")
    bid = str(sched.get("bot_id") or "bot-research-scout")
    act = str(sched.get("action_type") or "bot_routine").strip().lower()
    if act == "team_mission" and _DISPATCH_MISSION_FN is not None:
        team_id = str(sched.get("team_id") or "team-core")
        goal = str(sched.get("prompt") or sched.get("name") or "정기 예약 미션")
        res = _DISPATCH_MISSION_FN(team_id, goal)
        bot_scheduler.mark_schedule_executed(
            sid,
            status="DONE" if res.get("mission_id") else "FAILED",
            summary=f"팀 미션 생성: {res.get('mission_id') or res.get('error', '')}",
            advance_next=False,
        )
        return

    execute_bot_task(
        bot_id=bid,
        prompt=str(sched.get("prompt") or ""),
        trigger=trigger,
        routine_id=str(sched.get("routine_id") or ""),
        target_url=str(sched.get("target_url") or ""),
        schedule_id=sid,
        notify=bool(sched.get("notify_channels", True)),
        use_llm=True,
    )


def handle_channel_command(source_channel: str, sender_id: str, text: str) -> str:
    raw = str(text or "").strip()
    parts = raw.split()
    if not parts:
        return ""
    cmd = parts[0].lower().split("@")[0]

    if cmd in ("/start", "/help"):
        return (
            "🤖 VINCO 자율 오피스 메신저 브리지\n"
            f"- 내 Chat ID: {sender_id} ({source_channel})\n"
            "- /bots : 등록된 자율 봇 목록\n"
            "- /models : 연결된 Ollama · LM Studio 로컬 모델 조회\n"
            "- /run <봇ID> <지시내용> : 즉시 실행\n"
            "- /approvals : 승인 대기 목록 조회\n"
            "- /approve <승인ID> : 승인 재개\n"
            "- /reject <승인ID> : 작업 거절"
        )
    if cmd == "/models":
        p = local_llm_client.probe_local_llm_servers()
        lines = []
        ol = p["ollama"]
        lms = p["lmstudio"]
        lines.append(f"🦙 Ollama ({ol['base_url']}): {'가동 중' if ol['running'] else '중지'}")
        for m in ol["models"][:8]:
            lines.append(f"  · ollama:{m['id']}" + (f" ({m.get('parameter_size')})" if m.get("parameter_size") else ""))
        lines.append(f"💎 LM Studio ({lms['base_url']}): {'가동 중' if lms['running'] else '중지'}")
        for m in lms["models"][:8]:
            lines.append(f"  · lmstudio:{m['id']}" + (" [임베딩]" if m.get("is_embedding") else ""))
        return "\n".join(lines)
    if cmd == "/bots":
        bots = bot_memory.list_bots()
        if not bots:
            return "등록된 자율 봇이 없습니다."
        lines = [f"- {b['id']} | {b['name']} [{b.get('status', 'IDLE')}]" for b in bots[:10]]
        return "🤖 등록 봇 목록:\n" + "\n".join(lines)
    if cmd == "/approvals":
        aprs = bot_memory.list_approvals(status="PENDING")
        if not aprs:
            return "✅ 현재 대기 중인 승인 게이트가 없습니다."
        lines = [f"- {a['id']} ({a['bot_id']}): {a['reason'][:100]}" for a in aprs[:8]]
        return "⚠️ 승인 대기 큐:\n" + "\n".join(lines)
    if cmd in ("/approve", "approve") and len(parts) >= 2:
        aid = parts[1].strip()
        res = bot_memory.resolve_approval_request(aid, decision="approve", resolved_by=source_channel)
        if not res:
            return f"❌ 승인 ID를 찾을 수 없습니다: {aid}"
        return f"✅ {aid} 승인 완료 ({res.get('bot_id')})"
    if cmd in ("/reject", "reject") and len(parts) >= 2:
        aid = parts[1].strip()
        res = bot_memory.resolve_approval_request(aid, decision="reject", resolved_by=source_channel)
        if not res:
            return f"❌ 승인 ID를 찾을 수 없습니다: {aid}"
        return f"🛑 {aid} 거절 처리 완료 ({res.get('bot_id')})"
    if cmd == "/run":
        bots = bot_memory.list_bots()
        default_bid = bots[0]["id"] if bots else "bot-research-scout"
        if len(parts) >= 2 and bot_memory.get_bot(parts[1]):
            bid = parts[1]
            prompt = " ".join(parts[2:]) if len(parts) >= 3 else "외부 메신저 즉시 점검 요청"
        else:
            bid = default_bid
            prompt = " ".join(parts[1:]) if len(parts) >= 2 else "외부 메신저 즉시 점검 요청"
        threading.Thread(
            target=execute_bot_task,
            kwargs={"bot_id": bid, "prompt": prompt, "trigger": f"channel:{source_channel}", "notify": True},
            daemon=True,
        ).start()
        return f"▶️ 봇 `{bid}` 작업 실행을 시작했습니다. 완료 시 알림을 보냅니다."
    return "지원하지 않는 명령입니다. `/help`를 입력해 명령 목록을 확인하세요."


def get_scheduler_daemon() -> bot_scheduler.BotSchedulerDaemon:
    global _SCHED_DAEMON
    with _LOCK:
        if _SCHED_DAEMON is None:
            _SCHED_DAEMON = bot_scheduler.BotSchedulerDaemon(on_due=_on_schedule_due, poll_seconds=10.0)
        return _SCHED_DAEMON


def get_channel_daemon() -> channel_bridge.ChannelBridgeDaemon:
    global _CHAN_DAEMON
    with _LOCK:
        if _CHAN_DAEMON is None:
            _CHAN_DAEMON = channel_bridge.ChannelBridgeDaemon(command_handler=handle_channel_command)
        return _CHAN_DAEMON


def start_bot_daemons() -> None:
    get_scheduler_daemon().start()
    get_channel_daemon().start()


def stop_bot_daemons() -> None:
    if _SCHED_DAEMON is not None:
        _SCHED_DAEMON.stop()
    if _CHAN_DAEMON is not None:
        _CHAN_DAEMON.stop()
