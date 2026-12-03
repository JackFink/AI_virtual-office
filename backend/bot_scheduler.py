"""
상시 백그라운드 봇 스케줄러 엔진
- 지원 주기:
  1) interval : N분마다 반복 (interval_minutes)
  2) daily    : 매일 HH:MM (time_hhmm)
  3) weekly   : 매주 요일(weekday 0=월~6=일) + HH:MM
  4) once     : 지정 일시 1회 실행 (run_at ISO 문자열)
  5) cron     : 표준 5필드 Cron 표현식 (분 시 일 월 요일)
  6) webhook  : 수동/웹훅 트리거 전용 (자동 폴링 미실행)
"""
from __future__ import annotations

import json
import os
import secrets
import threading
import time
from datetime import datetime, timedelta
from typing import Any, Callable, Dict, List, Optional

from backend.config_paths import BOT_SCHEDULES_FILE, ensure_config_directories

_SCHED_LOCK = threading.RLock()


def _now_local() -> datetime:
    return datetime.now().astimezone()


def _parse_iso(val: str) -> Optional[datetime]:
    s = str(val or "").strip()
    if not s:
        return None
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=_now_local().tzinfo)
        return dt.astimezone(_now_local().tzinfo)
    except Exception:
        return None


def _atomic_write(data: Dict[str, Any]) -> None:
    ensure_config_directories()
    tmp = BOT_SCHEDULES_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, BOT_SCHEDULES_FILE)


def _load_raw() -> List[Dict[str, Any]]:
    ensure_config_directories()
    if not BOT_SCHEDULES_FILE.exists():
        return []
    try:
        data = json.loads(BOT_SCHEDULES_FILE.read_text(encoding="utf-8"))
        items = data.get("schedules") if isinstance(data, dict) else data
        return [dict(x) for x in (items or []) if isinstance(x, dict) and x.get("id")]
    except Exception:
        return []


def _save_raw(items: List[Dict[str, Any]]) -> None:
    _atomic_write(
        {
            "schema_version": 1,
            "updated_at": _now_local().isoformat(timespec="seconds"),
            "schedules": items,
        }
    )


def _match_cron_field(expr: str, value: int, min_v: int, max_v: int, allow_dow7: bool = False) -> bool:
    for part in str(expr or "*").split(","):
        part = part.strip()
        if not part:
            continue
        step = 1
        if "/" in part:
            base, step_s = part.split("/", 1)
            step = max(1, int(step_s))
        else:
            base = part
        if base == "*":
            lo, hi = min_v, max_v
        elif "-" in base:
            a_s, b_s = base.split("-", 1)
            lo, hi = int(a_s), int(b_s)
        else:
            lo = hi = int(base)
        candidates = set(range(lo, hi + 1, step))
        if allow_dow7 and 7 in candidates:
            candidates.add(0)
        if value in candidates:
            return True
    return False


def compute_next_run_iso(sched: Dict[str, Any], from_dt: Optional[datetime] = None) -> str:
    """스케줄 정의로부터 다음 실행 시각 ISO 문자열을 계산합니다."""
    now = from_dt or _now_local()
    kind = str(sched.get("kind") or "interval").strip().lower()
    if not sched.get("enabled", True):
        return ""
    if kind == "webhook":
        return ""
    if kind == "once":
        run_at = _parse_iso(str(sched.get("run_at") or ""))
        if run_at and run_at > now:
            return run_at.isoformat(timespec="seconds")
        return ""
    if kind == "interval":
        mins = max(1, min(10080, int(sched.get("interval_minutes") or 60)))
        nxt = now + timedelta(minutes=mins)
        return nxt.isoformat(timespec="seconds")
    if kind == "daily":
        hhmm = str(sched.get("time_hhmm") or "09:00").strip()
        hh, mm = [int(x) for x in hhmm.split(":", 1)]
        cand = now.replace(hour=max(0, min(23, hh)), minute=max(0, min(59, mm)), second=0, microsecond=0)
        if cand <= now:
            cand += timedelta(days=1)
        return cand.isoformat(timespec="seconds")
    if kind == "weekly":
        hhmm = str(sched.get("time_hhmm") or "09:00").strip()
        hh, mm = [int(x) for x in hhmm.split(":", 1)]
        target_wd = max(0, min(6, int(sched.get("weekday") or 0)))  # 0=Mon..6=Sun
        cand = now.replace(hour=max(0, min(23, hh)), minute=max(0, min(59, mm)), second=0, microsecond=0)
        delta_days = (target_wd - cand.weekday()) % 7
        cand += timedelta(days=delta_days)
        if cand <= now:
            cand += timedelta(days=7)
        return cand.isoformat(timespec="seconds")
    if kind == "cron":
        fields = str(sched.get("cron_expr") or "0 * * * *").split()
        if len(fields) != 5:
            return (now + timedelta(hours=1)).isoformat(timespec="seconds")
        f_min, f_hour, f_dom, f_mon, f_dow = fields
        probe = (now + timedelta(minutes=1)).replace(second=0, microsecond=0)
        for _ in range(60 * 24 * 14):  # max 14일 탐색
            cron_dow = (probe.weekday() + 1) % 7  # 0=Sun..6=Sat
            try:
                ok = (
                    _match_cron_field(f_min, probe.minute, 0, 59)
                    and _match_cron_field(f_hour, probe.hour, 0, 23)
                    and _match_cron_field(f_dom, probe.day, 1, 31)
                    and _match_cron_field(f_mon, probe.month, 1, 12)
                    and _match_cron_field(f_dow, cron_dow, 0, 7, allow_dow7=True)
                )
            except ValueError:
                return ""
            if ok:
                return probe.isoformat(timespec="seconds")
            probe += timedelta(minutes=1)
        return ""
    return ""


def list_schedules(bot_id: Optional[str] = None) -> List[Dict[str, Any]]:
    with _SCHED_LOCK:
        items = _load_raw()
        if bot_id:
            items = [x for x in items if str(x.get("bot_id") or "") == bot_id]
        return items


def get_schedule(schedule_id: str) -> Optional[Dict[str, Any]]:
    sid = str(schedule_id or "").strip()
    with _SCHED_LOCK:
        for item in _load_raw():
            if item.get("id") == sid:
                return item
    return None


def upsert_schedule(payload: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValueError("유효한 스케줄 객체가 필요합니다.")
    with _SCHED_LOCK:
        items = _load_raw()
        sid = str(payload.get("id") or "").strip() or f"sch-{secrets.token_hex(3)}"
        idx = next((i for i, x in enumerate(items) if x.get("id") == sid), -1)
        prev = dict(items[idx]) if idx >= 0 else {}
        now = _now_local()

        kind = str(payload.get("kind") or prev.get("kind") or "interval").strip().lower()
        if kind not in ("interval", "daily", "weekly", "once", "cron", "webhook"):
            kind = "interval"

        enabled = bool(payload.get("enabled", prev.get("enabled", True)))
        rec: Dict[str, Any] = {
            "id": sid,
            "bot_id": str(payload.get("bot_id") or prev.get("bot_id") or "bot-research-scout").strip(),
            "name": str(payload.get("name") or prev.get("name") or f"자동 작업 ({sid})").strip()[:80],
            "enabled": enabled,
            "kind": kind,
            "interval_minutes": max(1, min(10080, int(payload.get("interval_minutes") or prev.get("interval_minutes") or 60))),
            "time_hhmm": str(payload.get("time_hhmm") or prev.get("time_hhmm") or "09:00").strip()[:5],
            "weekday": max(0, min(6, int(payload.get("weekday") if "weekday" in payload else prev.get("weekday", 0)))),
            "run_at": str(payload.get("run_at") or prev.get("run_at") or "").strip(),
            "cron_expr": str(payload.get("cron_expr") or prev.get("cron_expr") or "0 * * * *").strip()[:60],
            "action_type": str(payload.get("action_type") or prev.get("action_type") or "bot_routine").strip(),
            "routine_id": str(payload.get("routine_id") or prev.get("routine_id") or "").strip(),
            "prompt": str(payload.get("prompt") or prev.get("prompt") or "할당된 URL을 점검하고 핵심 요약과 변경사항을 기록하세요.").strip()[:2000],
            "target_url": str(payload.get("target_url") or prev.get("target_url") or "").strip()[:600],
            "team_id": str(payload.get("team_id") or prev.get("team_id") or "team-core").strip(),
            "notify_channels": bool(payload.get("notify_channels", prev.get("notify_channels", True))),
            "last_run_at": prev.get("last_run_at") or "",
            "last_status": prev.get("last_status") or "",
            "last_summary": prev.get("last_summary") or "",
            "run_count": int(prev.get("run_count") or 0),
            "created_at": prev.get("created_at") or now.isoformat(timespec="seconds"),
            "updated_at": now.isoformat(timespec="seconds"),
        }
        if not rec["next_run_at"] if "next_run_at" in rec else True:
            pass
        custom_next = str(payload.get("next_run_at") or "").strip()
        rec["next_run_at"] = custom_next if custom_next else compute_next_run_iso(rec, from_dt=now)

        if idx >= 0:
            items[idx] = rec
        else:
            items.insert(0, rec)
        _save_raw(items)
        return rec


def toggle_schedule(schedule_id: str, enabled: Optional[bool] = None) -> Optional[Dict[str, Any]]:
    sid = str(schedule_id or "").strip()
    with _SCHED_LOCK:
        items = _load_raw()
        target = next((x for x in items if x.get("id") == sid), None)
        if not target:
            return None
        new_en = (not bool(target.get("enabled", True))) if enabled is None else bool(enabled)
        target["enabled"] = new_en
        target["updated_at"] = _now_local().isoformat(timespec="seconds")
        target["next_run_at"] = compute_next_run_iso(target) if new_en else ""
        _save_raw(items)
        return dict(target)


def delete_schedule(schedule_id: str) -> bool:
    sid = str(schedule_id or "").strip()
    with _SCHED_LOCK:
        items = _load_raw()
        filtered = [x for x in items if x.get("id") != sid]
        if len(filtered) == len(items):
            return False
        _save_raw(filtered)
        return True


def mark_schedule_executed(
    schedule_id: str,
    status: str = "DONE",
    summary: str = "",
    advance_next: bool = True,
) -> Optional[Dict[str, Any]]:
    sid = str(schedule_id or "").strip()
    now = _now_local()
    with _SCHED_LOCK:
        items = _load_raw()
        target = next((x for x in items if x.get("id") == sid), None)
        if not target:
            return None
        target["last_run_at"] = now.isoformat(timespec="seconds")
        target["last_status"] = str(status or "DONE")[:40]
        target["last_summary"] = str(summary or "")[:400]
        target["run_count"] = int(target.get("run_count") or 0) + 1
        target["updated_at"] = now.isoformat(timespec="seconds")
        if advance_next:
            if target.get("kind") == "once":
                target["enabled"] = False
                target["next_run_at"] = ""
            else:
                target["next_run_at"] = compute_next_run_iso(target, from_dt=now)
        _save_raw(items)
        return dict(target)


class BotSchedulerDaemon:
    """백그라운드 상시 스케줄러 스레드."""

    def __init__(self, on_due: Callable[[Dict[str, Any], str], None], poll_seconds: float = 10.0) -> None:
        self._on_due = on_due
        self._poll_seconds = max(2.0, float(poll_seconds))
        self._stop_event = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._active_ids: set[str] = set()
        self._active_lock = threading.Lock()
        self.last_tick_at: str = ""

    def start(self) -> None:
        if self._thread and self._thread.is_alive():
            return
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._loop, name="BotSchedulerDaemon", daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop_event.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=3.0)

    def is_running(self) -> bool:
        return bool(self._thread and self._thread.is_alive() and not self._stop_event.is_set())

    def _run_one(self, sched: Dict[str, Any], trigger: str) -> None:
        sid = str(sched.get("id") or "")
        try:
            self._on_due(sched, trigger)
        finally:
            with self._active_lock:
                self._active_ids.discard(sid)

    def trigger_now(self, schedule_id: str, trigger: str = "manual") -> Dict[str, Any]:
        sched = get_schedule(schedule_id)
        if not sched:
            return {"ok": False, "error": f"스케줄을 찾을 수 없습니다: {schedule_id}"}
        sid = str(sched["id"])
        with self._active_lock:
            if sid in self._active_ids:
                return {"ok": False, "error": "해당 스케줄이 이미 실행 중입니다."}
            self._active_ids.add(sid)
        mark_schedule_executed(sid, status="RUNNING", summary="수동/웹훅 트리거 실행 시작", advance_next=(trigger == "schedule"))
        t = threading.Thread(target=self._run_one, args=(sched, trigger), daemon=True)
        t.start()
        return {"ok": True, "schedule_id": sid, "trigger": trigger}

    def check_due_once(self) -> List[str]:
        """만기된 스케줄을 점검하고 비동기 실행합니다. 실행된 schedule_id 목록 반환."""
        now = _now_local()
        self.last_tick_at = now.isoformat(timespec="seconds")
        fired: List[str] = []
        for sched in list_schedules():
            if not sched.get("enabled", True):
                continue
            sid = str(sched.get("id") or "")
            nxt_dt = _parse_iso(str(sched.get("next_run_at") or ""))
            if not nxt_dt or nxt_dt > now:
                continue
            with self._active_lock:
                if sid in self._active_ids:
                    continue
                self._active_ids.add(sid)
            mark_schedule_executed(sid, status="RUNNING", summary="정기 스케줄 자동 실행 중", advance_next=True)
            t = threading.Thread(target=self._run_one, args=(sched, "schedule"), daemon=True)
            t.start()
            fired.append(sid)
        return fired

    def _loop(self) -> None:
        while not self._stop_event.is_set():
            try:
                self.check_due_once()
            except Exception:
                pass
            self._stop_event.wait(self._poll_seconds)
