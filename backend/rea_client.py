"""
REA (Reverse Engineer Anything · morluto/rea v7.0.0) 로컬 런타임 · CLI · MCP 연동 모듈 (backend/rea_client.py)
- 격리된 Node.js v26.14.0 LTS(tools/node/) 및 공식 rea-agents@7.0.0(tools/rea/) 런타임 상태 점검 및 실행
- JS/Electron/ASAR·패키지 아티팩트 정적 분석 Evidence 수집 및 캐시 저장
- 개발팀(team-core) 커스텀 파트 PART_REVERSE_ENGINEER (#31 현우) 미션 프롬프트 컨텍스트 생성
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from backend.config_paths import (
    REA_CACHE_DIR,
    REA_CONFIG_FILE,
    REA_DIR,
    REA_NODE_EXE,
    ROOT,
)

REA_REPO_URL = "https://github.com/morluto/rea"
REA_SKILL_DIR = ROOT / ".agents" / "skills" / "reverse-engineer-anything"
REA_ENTRY_MJS = REA_DIR / "node_modules" / "rea-agents" / "scripts" / "rea.mjs"
REA_PKG_JSON = REA_DIR / "node_modules" / "rea-agents" / "package.json"

_CFG_LOCK = threading.Lock()
_RUN_LOCK = threading.Lock()

DEFAULT_REA_CONFIG: Dict[str, Any] = {
    "enabled": True,
    "repo_url": REA_REPO_URL,
    "auto_inject_teams": ["team-core"],
    "auto_inject_parts": ["PART_REVERSE_ENGINEER"],
    "preferred_detail": "summary",
    "last_target_path": "",
    "last_analyzed_at": "",
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_rea_config() -> Dict[str, Any]:
    with _CFG_LOCK:
        cfg = dict(DEFAULT_REA_CONFIG)
        if REA_CONFIG_FILE.is_file():
            try:
                raw = json.loads(REA_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    for k in DEFAULT_REA_CONFIG:
                        if k in raw and raw[k] is not None:
                            cfg[k] = raw[k]
            except Exception:
                pass
        return cfg


def save_rea_config(updates: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(updates, dict):
        updates = {}
    with _CFG_LOCK:
        merged = dict(DEFAULT_REA_CONFIG)
        if REA_CONFIG_FILE.is_file():
            try:
                raw = json.loads(REA_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    merged.update({k: raw[k] for k in DEFAULT_REA_CONFIG if k in raw and raw[k] is not None})
            except Exception:
                pass
        for k in DEFAULT_REA_CONFIG:
            if k in updates and updates[k] is not None:
                merged[k] = updates[k]
        REA_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = REA_CONFIG_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, REA_CONFIG_FILE)
        return merged


def locate_rea_runtime() -> Dict[str, Any]:
    node_exists = REA_NODE_EXE.is_file()
    entry_exists = REA_ENTRY_MJS.is_file()
    skill_md = REA_SKILL_DIR / "SKILL.md"
    refs_dir = REA_SKILL_DIR / "references"
    ref_files = sorted(p.name for p in refs_dir.glob("*.md")) if refs_dir.is_dir() else []

    pkg_version = ""
    if REA_PKG_JSON.is_file():
        try:
            pkg_obj = json.loads(REA_PKG_JSON.read_text(encoding="utf-8"))
            pkg_version = str(pkg_obj.get("version") or "").strip()
        except Exception:
            pkg_version = ""

    return {
        "ready": bool(node_exists and entry_exists),
        "repo_url": REA_REPO_URL,
        "node_exe": str(REA_NODE_EXE),
        "node_exists": node_exists,
        "rea_entry": str(REA_ENTRY_MJS),
        "entry_exists": entry_exists,
        "package_version": pkg_version or "unknown",
        "skill_installed": skill_md.is_file(),
        "skill_md_path": str(skill_md) if skill_md.is_file() else "",
        "reference_docs": ref_files,
        "reference_count": len(ref_files),
        "mcp_stdio": {
            "command": str(REA_NODE_EXE),
            "args": [str(REA_ENTRY_MJS), "mcp"],
        },
    }


def _subprocess_env() -> Dict[str, str]:
    env = dict(os.environ)
    extra_bins = [str(REA_NODE_EXE.parent)]
    jdk25_dir = ROOT / "tools" / "jdk25"
    if (jdk25_dir / "bin" / "java.exe").is_file():
        env.setdefault("JAVA_HOME", str(jdk25_dir))
        extra_bins.insert(0, str(jdk25_dir / "bin"))
    jadx_cli_bin = ROOT / "tools" / "jadx" / "cli" / "bin"
    if jadx_cli_bin.is_dir():
        extra_bins.append(str(jadx_cli_bin))
    old_path = env.get("PATH", "")
    missing_bins = [b for b in extra_bins if b.lower() not in old_path.lower()]
    if missing_bins:
        env["PATH"] = f"{os.pathsep.join(missing_bins)}{os.pathsep}{old_path}"
    return env


def run_rea_cli(sub_args: List[str], timeout_sec: int = 60) -> Dict[str, Any]:
    rt = locate_rea_runtime()
    if not rt["ready"]:
        return {
            "ok": False,
            "exit_code": -1,
            "error": "REA 런타임(tools/node/node.exe 또는 rea-agents)이 설치되어 있지 않습니다.",
            "stdout": "",
            "stderr": "",
            "data": None,
        }

    cmd = [str(REA_NODE_EXE), str(REA_ENTRY_MJS), *[str(a) for a in (sub_args or [])]]
    with _RUN_LOCK:
        try:
            proc = subprocess.run(
                cmd,
                cwd=str(REA_DIR),
                env=_subprocess_env(),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=max(5, int(timeout_sec)),
            )
        except subprocess.TimeoutExpired:
            return {
                "ok": False,
                "exit_code": -2,
                "error": f"REA 실행 시간 초과 ({timeout_sec}s)",
                "stdout": "",
                "stderr": "",
                "data": None,
            }
        except Exception as exc:
            return {
                "ok": False,
                "exit_code": -3,
                "error": f"REA 프로세스 실행 오류: {exc}",
                "stdout": "",
                "stderr": "",
                "data": None,
            }

    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    parsed: Any = None
    if out:
        try:
            parsed = json.loads(out)
        except Exception:
            # Handle trailing/leading log lines around JSON payload if present
            brace_idx = out.find("{")
            if brace_idx != -1:
                try:
                    parsed = json.loads(out[brace_idx:])
                except Exception:
                    parsed = None

    return {
        "ok": proc.returncode == 0,
        "exit_code": proc.returncode,
        "command": cmd,
        "stdout": out,
        "stderr": err,
        "data": parsed,
        "error": "" if proc.returncode == 0 else (err or out or f"REA 종료 코드 {proc.returncode}"),
    }


def _list_recent_analyses(limit: int = 8) -> List[Dict[str, Any]]:
    if not REA_CACHE_DIR.is_dir():
        return []
    items: List[Dict[str, Any]] = []
    files = sorted(REA_CACHE_DIR.glob("rea_*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    for fp in files[:limit]:
        try:
            obj = json.loads(fp.read_text(encoding="utf-8"))
            items.append({
                "file": fp.name,
                "path": str(fp),
                "target": obj.get("target") or "",
                "workflow": obj.get("workflow") or "",
                "created_at": obj.get("created_at") or "",
                "ok": bool(obj.get("ok")),
                "summary": obj.get("summary") or "",
            })
        except Exception:
            continue
    return items


def get_rea_status(run_doctor: bool = False) -> Dict[str, Any]:
    cfg = load_rea_config()
    rt = locate_rea_runtime()

    node_ver = ""
    if rt["node_exists"]:
        try:
            p = subprocess.run(
                [str(REA_NODE_EXE), "-v"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=8,
            )
            if p.returncode == 0:
                node_ver = (p.stdout or "").strip()
        except Exception:
            pass

    doctor_data = None
    doctor_cache = REA_CACHE_DIR / "doctor_latest.json"
    if run_doctor and rt["ready"]:
        doc_res = run_rea_cli(["doctor", "--json"], timeout_sec=35)
        if isinstance(doc_res.get("data"), dict):
            doctor_data = doc_res["data"]
            try:
                REA_CACHE_DIR.mkdir(parents=True, exist_ok=True)
                doctor_cache.write_text(json.dumps(doctor_data, ensure_ascii=False, indent=2), encoding="utf-8")
            except Exception:
                pass
    elif doctor_cache.is_file():
        try:
            doctor_data = json.loads(doctor_cache.read_text(encoding="utf-8"))
        except Exception:
            doctor_data = None

    catalog_info = (doctor_data or {}).get("catalog", {}).get("counts", {}) if isinstance(doctor_data, dict) else {}
    providers_summary: List[Dict[str, Any]] = []
    if isinstance(doctor_data, dict):
        for pr in doctor_data.get("providerInspections") or []:
            if isinstance(pr, dict):
                providers_summary.append({
                    "id": pr.get("id"),
                    "available": bool(pr.get("available")),
                    "configured": bool(pr.get("configured")),
                })

    return {
        "ok": True,
        "config": cfg,
        "runtime": {**rt, "node_version": node_ver},
        "catalog_counts": catalog_info or {"cli_commands": 217, "mcp_tools": 274, "mcp_prompts": 6},
        "providers": providers_summary,
        "recent_analyses": _list_recent_analyses(limit=6),
    }


def _resolve_target_path(raw_target: str) -> Optional[Path]:
    s = str(raw_target or "").strip().strip('"').strip("'")
    if not s or "\x00" in s:
        return None
    cand = Path(s)
    if not cand.is_absolute():
        cand = (ROOT / cand).resolve()
    else:
        cand = cand.resolve()
    return cand


def analyze_target_quick(
    target_path: str,
    workflow: str = "auto",
    detail: str = "summary",
    timeout_sec: int = 90,
) -> Dict[str, Any]:
    rt = locate_rea_runtime()
    if not rt["ready"]:
        return {"ok": False, "error": "REA 런타임이 준비되지 않았습니다."}

    target = _resolve_target_path(target_path)
    if target is None or not target.exists():
        return {"ok": False, "error": f"분석 대상 경로를 찾을 수 없습니다: {target_path}"}

    wf = (workflow or "auto").strip().lower()
    if wf == "auto":
        suf = target.suffix.lower()
        if suf == ".asar" or (target.is_dir() and (target / "package.json").is_file()):
            wf = "javascript"
        elif target.is_dir():
            wf = "desktop"
        elif suf in (".zip", ".apk", ".ipa", ".msix", ".appx", ".jar", ".exe", ".dll", ".so", ".dylib", ".elf", ".wasm", ".pyc", ".db", ".sqlite"):
            wf = "artifact"
        else:
            wf = "exposure"

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_stem = re.sub(r"[^a-zA-Z0-9_-]", "_", target.stem or "target")[:28]
    REA_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    ev_bundle_file = REA_CACHE_DIR / f"ev_{stamp}_{safe_stem}.json"
    idx_ev = 1
    while ev_bundle_file.exists():
        ev_bundle_file = REA_CACHE_DIR / f"ev_{stamp}_{idx_ev}_{safe_stem}.json"
        idx_ev += 1

    eff_detail = detail if detail in ("summary", "complete") else "summary"
    if wf == "javascript":
        cli_args = [
            "analyze-javascript-application",
            str(target),
            "--detail",
            eff_detail,
            "--semantic-analysis",
            "structure-only" if eff_detail == "summary" else "complete",
            "--evidence_output",
            str(ev_bundle_file),
            "--json",
        ]
    elif wf == "desktop":
        cli_args = [
            "inspect-desktop-application",
            str(target),
            "--detail",
            eff_detail,
            "--evidence_output",
            str(ev_bundle_file),
            "--json",
        ]
    elif wf == "artifact":
        cli_args = [
            "inspect-artifact",
            str(target),
            "--detail",
            eff_detail,
            "--evidence_output",
            str(ev_bundle_file),
            "--json",
        ]
    elif wf == "exposure":
        cli_args = ["audit-release-exposure", str(target), "--json"]
    else:
        cli_args = ["analyze", str(target), "--json"]

    res = run_rea_cli(cli_args, timeout_sec=timeout_sec)
    data = res.get("data")

    summary_parts: List[str] = []
    if isinstance(data, dict):
        root_obj = data.get("summary") if isinstance(data.get("summary"), dict) else data
        if root_obj.get("evidence_id"):
            summary_parts.append(f"evidence={root_obj['evidence_id'][:18]}")
        subj = root_obj.get("subject") if isinstance(root_obj.get("subject"), dict) else {}
        ident = subj.get("identity") if isinstance(subj.get("identity"), dict) else {}
        if ident.get("format"):
            summary_parts.append(f"format={ident['format']}")
        if data.get("schemaVersion"):
            summary_parts.append(f"schema={data.get('schemaVersion')}")
        ev = root_obj.get("checks") or data.get("evidence") or data.get("findings") or data.get("modules") or data.get("entries")
        if isinstance(ev, dict):
            summary_parts.append(f"keys={','.join(list(ev.keys())[:6])}")
        elif isinstance(ev, list):
            summary_parts.append(f"items={len(ev)}")
        if isinstance(data.get("summary"), str):
            summary_parts.append(data["summary"][:220])
    summary_text = " · ".join(p for p in summary_parts if p) or (res.get("stdout") or res.get("error") or "")[:240]

    cache_file = REA_CACHE_DIR / f"rea_{stamp}_{safe_stem}.json"
    record = {
        "ok": bool(res.get("ok")),
        "created_at": _utc_now(),
        "workflow": wf,
        "target": str(target),
        "exit_code": res.get("exit_code"),
        "evidence_bundle": str(ev_bundle_file) if ev_bundle_file.is_file() else "",
        "summary": summary_text,
        "error": res.get("error") or "",
        "data": data,
        "stdout_excerpt": (res.get("stdout") or "")[:3000],
    }
    try:
        cache_file.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass

    save_rea_config({
        "last_target_path": str(target),
        "last_analyzed_at": _utc_now(),
    })

    return {
        "ok": bool(res.get("ok")),
        "workflow": wf,
        "target": str(target),
        "summary": summary_text,
        "evidence_bundle": str(ev_bundle_file) if ev_bundle_file.is_file() else "",
        "saved_path": str(cache_file),
        "data": data,
        "error": res.get("error") or "",
    }


def build_rea_prompt_context(
    goal: str = "",
    team_id: str = "",
    part_roles: Optional[List[str]] = None,
    max_chars: int = 2400,
) -> str:
    if max_chars <= 0:
        return ""
    cfg = load_rea_config()
    if not cfg.get("enabled", True):
        return ""

    goal_low = str(goal or "").lower()
    explicit_rea = any(k in goal_low for k in ("rea", "reverse engineer", "역공학", "디컴파일", "asar", "바이너리 분석"))
    part_set = {str(p or "").strip().upper() for p in (part_roles or [])}
    team_ok = (team_id in (cfg.get("auto_inject_teams") or ["team-core"])) and (
        bool(part_set & set(cfg.get("auto_inject_parts") or ["PART_REVERSE_ENGINEER"])) or explicit_rea
    )
    if not (team_ok or explicit_rea):
        return ""

    rt = locate_rea_runtime()
    lines = [
        "=== [REA (Reverse Engineer Anything · morluto/rea v7.0.0) 실행 환경 및 근거 규칙] ===",
        f"- 공식 저장소: {REA_REPO_URL} (rea-agents@{rt.get('package_version') or '7.0.0'})",
        f"- Node 런타임: {rt.get('node_exe')} (ready={rt.get('ready')})",
        f"- CLI 엔트리: {rt.get('rea_entry')}",
        "- 대표 CLI 워크플로:",
        f'  * JS/Electron/ASAR: "{rt.get("node_exe")}" "{rt.get("rea_entry")}" analyze-javascript-application "<ASAR또는앱디렉터리>" --detail summary --evidence_output "<신규ev.json>" --json',
        f'  * 데스크톱 설치 폴더: "{rt.get("node_exe")}" "{rt.get("rea_entry")}" inspect-desktop-application "<디렉터리>" --detail summary --evidence_output "<신규ev.json>" --json',
        f'  * 패키지·아카이브(ZIP/APK/EXE): "{rt.get("node_exe")}" "{rt.get("rea_entry")}" inspect-artifact "<대상파일>" --detail summary --evidence_output "<신규ev.json>" --json',
        f'  * 단일 파일/폴더 노출 감사: "{rt.get("node_exe")}" "{rt.get("rea_entry")}" audit-release-exposure "<대상경로>" --json',
        f'  * MCP 서버 직접 연결: "{rt.get("node_exe")}" "{rt.get("rea_entry")}" mcp',
        f"- 공식 스킬 지침서: {rt.get('skill_md_path') or '.agents/skills/reverse-engineer-anything/SKILL.md'}",
        "- 필수 준수 원칙: 관찰 사실(Observations) / 추론(Inferences) / 미확인(Unknowns)을 엄격히 구분하고 Evidence ID·파일/주소 위치·한계를 명시한 뒤 후속 파트에 클린룸 명세를 전달하십시오.",
    ]

    recent = _list_recent_analyses(limit=2)
    if recent:
        lines.append("- 최근 REA 분석 캐시:")
        for r in recent:
            lines.append(f"  * [{r.get('workflow')}] {r.get('target')} -> {str(r.get('summary') or '')[:140]} ({r.get('path')})")

    joined = "\n".join(lines).strip()
    if len(joined) > max_chars:
        return joined[: max_chars - 20] + "\n...(이하 생략)..."
    return joined
