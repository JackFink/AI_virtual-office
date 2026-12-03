"""
이중 실행 런타임(Docker + noVNC 가상 워크스테이션 / 격리 로컬 Chrome CDP) 매니저
- Docker Desktop 데몬과 vinco-workstation:latest 이미지가 가용할 때 격리 컨테이너 기동 (noVNC 6080 + CDP 19222)
- Docker가 미기동 상태거나 로컬 모드 지정 시 호스트 격리 Chrome CDP 세션으로 자동 폴백
"""
from __future__ import annotations

import json
import os
import re
import shutil
import socket
import subprocess
import threading
import time
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.request import Request, urlopen

from backend import bot_memory, browser_agent
from backend.config_paths import BOT_PROFILES_DIR, ROOT, ensure_config_directories

IMAGE_NAME = "vinco-workstation:latest"
DOCKERFILE_DIR = ROOT / "docker" / "workstation"
_WS_LOCK = threading.RLock()
_DOCKER_STATUS_CACHE: Dict[str, Any] = {"checked_at": 0.0, "data": None}


def find_docker_exe() -> Optional[str]:
    hit = shutil.which("docker")
    if hit:
        return hit
    if os.name == "nt":
        for p in (
            r"C:\Program Files\Docker\Docker\resources\bin\docker.exe",
            r"C:\ProgramData\DockerDesktop\version-bin\docker.exe",
        ):
            if os.path.exists(p):
                return p
    return None


def _run_docker(args: List[str], timeout: float = 12.0) -> subprocess.CompletedProcess:
    exe = find_docker_exe()
    if not exe:
        raise FileNotFoundError("docker CLI를 찾을 수 없습니다.")
    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0) if os.name == "nt" else 0
    return subprocess.run(
        [exe, *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        creationflags=creationflags,
    )


def get_docker_runtime_status(refresh: bool = False) -> Dict[str, Any]:
    now = time.time()
    with _WS_LOCK:
        cached = _DOCKER_STATUS_CACHE.get("data")
        if not refresh and cached and (now - float(_DOCKER_STATUS_CACHE.get("checked_at") or 0)) < 5.0:
            return dict(cached)

    exe = find_docker_exe()
    if not exe:
        data = {
            "docker_cli": False,
            "docker_running": False,
            "server_version": "",
            "image_ready": False,
            "image_name": IMAGE_NAME,
            "recommended_mode": "local_chrome_cdp",
            "reason": "Docker CLI가 설치되어 있지 않아 로컬 Chrome CDP 모드로 동작합니다.",
        }
        with _WS_LOCK:
            _DOCKER_STATUS_CACHE.update({"checked_at": now, "data": data})
        return dict(data)

    try:
        info = _run_docker(["info", "--format", "{{.ServerVersion}}"], timeout=6.0)
    except Exception as exc:
        data = {
            "docker_cli": True,
            "docker_running": False,
            "server_version": "",
            "image_ready": False,
            "image_name": IMAGE_NAME,
            "recommended_mode": "local_chrome_cdp",
            "reason": f"Docker 데몬 응답 대기 실패 ({exc}) — 로컬 Chrome CDP 폴백 사용 가능",
        }
        with _WS_LOCK:
            _DOCKER_STATUS_CACHE.update({"checked_at": now, "data": data})
        return dict(data)

    running = info.returncode == 0
    ver = info.stdout.strip() if running else ""
    img_ready = False
    if running:
        try:
            chk = _run_docker(["image", "inspect", IMAGE_NAME], timeout=6.0)
            img_ready = chk.returncode == 0
        except Exception:
            img_ready = False

    if running and img_ready:
        reason = f"Docker Engine {ver} 및 워크스테이션 이미지({IMAGE_NAME}) 준비 완료"
        rec_mode = "docker_novnc"
    elif running:
        reason = f"Docker Engine {ver} 가동 중 · 이미지 빌드 필요 ({IMAGE_NAME})"
        rec_mode = "local_chrome_cdp"
    else:
        reason = "Docker Desktop 데몬이 꺼져 있어 격리 로컬 Chrome CDP 모드로 자동 폴백합니다."
        rec_mode = "local_chrome_cdp"

    data = {
        "docker_cli": True,
        "docker_running": running,
        "server_version": ver,
        "image_ready": img_ready,
        "image_name": IMAGE_NAME,
        "recommended_mode": rec_mode,
        "reason": reason,
    }
    with _WS_LOCK:
        _DOCKER_STATUS_CACHE.update({"checked_at": now, "data": data})
    return dict(data)


def build_workstation_image() -> Dict[str, Any]:
    if not DOCKERFILE_DIR.exists():
        return {"ok": False, "error": f"Dockerfile 폴더가 없습니다: {DOCKERFILE_DIR}"}
    res = _run_docker(["build", "-t", IMAGE_NAME, str(DOCKERFILE_DIR)], timeout=600.0)
    get_docker_runtime_status(refresh=True)
    return {
        "ok": res.returncode == 0,
        "image_name": IMAGE_NAME,
        "returncode": res.returncode,
        "stdout_tail": (res.stdout or "")[-2500:],
        "stderr_tail": (res.stderr or "")[-2500:],
    }


def _container_name(bot_id: str) -> str:
    safe = re.sub(r"[^a-zA-Z0-9_.-]+", "-", str(bot_id or "bot").lower()).strip("-")
    return f"vinco-bot-{safe}"[:52]


def _is_port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.25)
        return s.connect_ex(("127.0.0.1", port)) != 0


def _pick_free_port(start: int, end: int) -> int:
    for p in range(start, end):
        if _is_port_free(p):
            return p
    raise RuntimeError(f"사용 가능한 포트를 찾을 수 없습니다 ({start}-{end}).")


def _inspect_container(name: str) -> Optional[Dict[str, Any]]:
    try:
        res = _run_docker(["inspect", name], timeout=6.0)
        if res.returncode != 0:
            return None
        arr = json.loads(res.stdout)
        return arr[0] if isinstance(arr, list) and arr else None
    except Exception:
        return None


def _extract_mapped_port(inspect_obj: Dict[str, Any], internal_port: str) -> int:
    ports = ((inspect_obj.get("NetworkSettings") or {}).get("Ports") or {}).get(internal_port) or []
    for entry in ports:
        if isinstance(entry, dict) and entry.get("HostPort"):
            try:
                return int(entry["HostPort"])
            except Exception:
                continue
    return 0


def _wait_http_cdp(port: int, timeout_sec: float = 15.0) -> bool:
    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        try:
            req = Request(f"http://127.0.0.1:{port}/json/version", headers={"Accept": "application/json"})
            with urlopen(req, timeout=1.5) as resp:
                if resp.status == 200:
                    return True
        except Exception:
            pass
        time.sleep(0.35)
    return False


def _rewrite_loopback_for_docker(url: str) -> str:
    s = str(url or "").strip()
    if not s:
        return "about:blank"
    return (
        s.replace("http://127.0.0.1:", "http://host.docker.internal:")
        .replace("http://localhost:", "http://host.docker.internal:")
    )


def normalize_url_for_session(sess: Optional[Dict[str, Any]], url: str) -> str:
    s = str(url or "").strip()
    if not s:
        return s
    if isinstance(sess, dict) and sess.get("mode") == "docker_novnc":
        return _rewrite_loopback_for_docker(s)
    return s


def start_workstation(
    bot_id: str,
    mode: str = "auto",
    start_url: Optional[str] = None,
    headless: bool = False,
) -> Dict[str, Any]:
    ensure_config_directories()
    bot = bot_memory.get_bot(bot_id)
    if not bot:
        raise ValueError(f"봇을 찾을 수 없습니다: {bot_id}")

    url_use = str(start_url or bot.get("start_url") or "http://127.0.0.1:8080/design-catalog.html").strip()
    req_mode = str(mode or bot.get("runtime_mode") or "auto").strip().lower()
    rt = get_docker_runtime_status(refresh=True)

    use_docker = False
    if req_mode == "docker_novnc":
        use_docker = bool(rt["docker_running"] and rt["image_ready"])
    elif req_mode == "auto":
        use_docker = bool(rt["docker_running"] and rt["image_ready"])

    if use_docker:
        cname = _container_name(bot_id)
        existing = _inspect_container(cname)
        if existing and (existing.get("State") or {}).get("Running"):
            novnc_port = _extract_mapped_port(existing, "6080/tcp")
            cdp_port = _extract_mapped_port(existing, "19222/tcp")
            if novnc_port and cdp_port and _wait_http_cdp(cdp_port, timeout_sec=3.0):
                novnc_url = f"http://127.0.0.1:{novnc_port}/vnc.html?autoconnect=1&resize=scale"
                sess = browser_agent.register_external_cdp_session(
                    bot_id,
                    cdp_port=cdp_port,
                    mode="docker_novnc",
                    extra={"container_name": cname, "novnc_port": novnc_port, "novnc_url": novnc_url},
                )
                return {"ok": True, **sess, "reused": True}

        if existing:
            _run_docker(["rm", "-f", cname], timeout=10.0)

        novnc_port = _pick_free_port(16080, 16150)
        cdp_port = _pick_free_port(19222, 19290)
        bot_dir = bot_memory.get_bot_dir(bot_id)
        ws_dir = (bot_dir / "workspace").resolve()
        prof_dir = (BOT_PROFILES_DIR / bot_id).resolve()
        ws_dir.mkdir(parents=True, exist_ok=True)
        prof_dir.mkdir(parents=True, exist_ok=True)
        docker_url = _rewrite_loopback_for_docker(url_use)

        run_cmd = [
            "run",
            "-d",
            "--name",
            cname,
            "--shm-size=1g",
            "--add-host=host.docker.internal:host-gateway",
            "-p",
            f"127.0.0.1:{novnc_port}:6080",
            "-p",
            f"127.0.0.1:{cdp_port}:19222",
            "-e",
            f"START_URL={docker_url}",
            "-v",
            f"{str(ws_dir)}:/workspace",
            "-v",
            f"{str(prof_dir)}:/data/chrome-profile",
            IMAGE_NAME,
        ]
        res = _run_docker(run_cmd, timeout=25.0)
        if res.returncode != 0:
            raise RuntimeError(f"Docker 워크스테이션 기동 실패: {res.stderr or res.stdout}")
        if not _wait_http_cdp(cdp_port, timeout_sec=18.0):
            raise RuntimeError(f"Docker 컨테이너 내부 Chromium CDP 준비 타임아웃 (cdp_port={cdp_port})")

        novnc_url = f"http://127.0.0.1:{novnc_port}/vnc.html?autoconnect=1&resize=scale"
        sess = browser_agent.register_external_cdp_session(
            bot_id,
            cdp_port=cdp_port,
            mode="docker_novnc",
            extra={"container_name": cname, "novnc_port": novnc_port, "novnc_url": novnc_url},
        )
        return {"ok": True, **sess, "reused": False}

    # 호스트 격리 로컬 Chrome CDP 폴백
    sess = browser_agent.start_local_chrome_session(bot_id, start_url=url_use, headless=headless)
    return {
        "ok": True,
        **sess,
        "fallback_reason": "" if req_mode == "local_chrome_cdp" else rt.get("reason", ""),
    }


def stop_workstation(bot_id: str) -> Dict[str, Any]:
    stopped_local = browser_agent.stop_local_chrome_session(bot_id)
    stopped_docker = False
    rt = get_docker_runtime_status()
    if rt.get("docker_running"):
        cname = _container_name(bot_id)
        if _inspect_container(cname):
            res = _run_docker(["rm", "-f", cname], timeout=12.0)
            stopped_docker = res.returncode == 0
    return {"ok": True, "bot_id": bot_id, "stopped_local": stopped_local, "stopped_docker": stopped_docker}


def get_workstation_status(bot_id: Optional[str] = None, refresh: bool = False) -> Dict[str, Any]:
    rt = get_docker_runtime_status(refresh=refresh)
    sessions: Dict[str, Any] = {}
    if bot_id:
        sess = browser_agent.get_bot_cdp_session(bot_id)
        if not sess and rt.get("docker_running"):
            cname = _container_name(bot_id)
            insp = _inspect_container(cname)
            if insp and (insp.get("State") or {}).get("Running"):
                novnc_port = _extract_mapped_port(insp, "6080/tcp")
                cdp_port = _extract_mapped_port(insp, "19222/tcp")
                if cdp_port:
                    sess = browser_agent.register_external_cdp_session(
                        bot_id,
                        cdp_port=cdp_port,
                        mode="docker_novnc",
                        extra={
                            "container_name": cname,
                            "novnc_port": novnc_port,
                            "novnc_url": f"http://127.0.0.1:{novnc_port}/vnc.html?autoconnect=1&resize=scale",
                        },
                    )
        if sess:
            sessions[bot_id] = sess
    else:
        for b in bot_memory.list_bots():
            bid = b["id"]
            s = browser_agent.get_bot_cdp_session(bid)
            if s:
                sessions[bid] = s
    return {"ok": True, "runtime": rt, "sessions": sessions}


def capture_workstation_preview(bot_id: str) -> Dict[str, Any]:
    sess = browser_agent.get_bot_cdp_session(bot_id)
    if not sess or not sess.get("cdp_port"):
        st = get_workstation_status(bot_id)
        sess = (st.get("sessions") or {}).get(bot_id)
    if not sess or not sess.get("cdp_port"):
        return {"ok": False, "active": False, "error": "활성 워크스테이션 세션이 없습니다."}
    cdp_port = int(sess["cdp_port"])
    try:
        info = browser_agent.get_page_info(cdp_port)
        gate = browser_agent.detect_human_gate(cdp_port)
        img_b64 = browser_agent.capture_screenshot_b64(cdp_port, fmt="jpeg", quality=75)
        return {
            "ok": True,
            "active": True,
            "session": sess,
            "page": info,
            "human_gate": gate,
            "screenshot_b64": img_b64,
        }
    except Exception as exc:
        return {"ok": False, "active": False, "session": sess, "error": str(exc)}
