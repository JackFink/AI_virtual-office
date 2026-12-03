"""
로컬 24시간 소형 LLM 추론 엔진 커넥터 (Ollama · LM Studio OpenAI 호환 API)
- 토큰 요금 / 클라우드 일일 쿼터 제한 없이 로컬 PC에서 24시간 자율 봇 추론·요약 수행
- LM Studio: 기본 http://127.0.0.1:1234/v1
- Ollama   : 기본 http://127.0.0.1:11434/v1 (+ 네이티브 /api/tags 조회)
"""
from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from backend.config_paths import LOCAL_LLM_CONFIG_FILE, ensure_config_directories

_LLM_LOCK = threading.RLock()
_PROBE_CACHE: Dict[str, Any] = {"at": 0.0, "data": None}


def _now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def default_local_llm_config() -> Dict[str, Any]:
    return {
        "schema_version": 1,
        "default_provider": "auto_local_first",  # auto_local_first | lmstudio | ollama | office_cli
        "default_model": "",
        "ollama_base_url": "http://127.0.0.1:11434/v1",
        "lmstudio_base_url": "http://127.0.0.1:1234/v1",
        "api_key": "local-no-key-required",
        "temperature": 0.3,
        "max_tokens": 1024,
        "timeout_sec": 90,
        "keep_alive": "30m",
        "updated_at": _now_iso(),
    }


def _normalize_v1_url(url: str, fallback: str) -> str:
    s = str(url or "").strip().rstrip("/")
    if not s:
        return fallback
    if not s.startswith(("http://", "https://")):
        s = "http://" + s
    if not s.endswith("/v1"):
        s = s + "/v1"
    return s


def load_local_llm_config() -> Dict[str, Any]:
    ensure_config_directories()
    base = default_local_llm_config()
    with _LLM_LOCK:
        if not LOCAL_LLM_CONFIG_FILE.exists():
            return base
        try:
            raw = json.loads(LOCAL_LLM_CONFIG_FILE.read_text(encoding="utf-8"))
        except Exception:
            return base
        if isinstance(raw, dict):
            for k in (
                "default_provider",
                "default_model",
                "ollama_base_url",
                "lmstudio_base_url",
                "api_key",
                "temperature",
                "max_tokens",
                "timeout_sec",
                "keep_alive",
                "updated_at",
            ):
                if k in raw and raw[k] is not None:
                    base[k] = raw[k]
    base["ollama_base_url"] = _normalize_v1_url(base.get("ollama_base_url", ""), "http://127.0.0.1:11434/v1")
    base["lmstudio_base_url"] = _normalize_v1_url(base.get("lmstudio_base_url", ""), "http://127.0.0.1:1234/v1")
    return base


def save_local_llm_config(payload: Dict[str, Any]) -> Dict[str, Any]:
    ensure_config_directories()
    if not isinstance(payload, dict):
        raise ValueError("유효한 설정 객체가 필요합니다.")
    with _LLM_LOCK:
        cur = load_local_llm_config()
        if "default_provider" in payload:
            p = str(payload["default_provider"] or "auto_local_first").strip().lower()
            if p in ("auto_local_first", "lmstudio", "ollama", "office_cli"):
                cur["default_provider"] = p
        if "default_model" in payload:
            cur["default_model"] = str(payload["default_model"] or "").strip()[:180]
        if "ollama_base_url" in payload and str(payload["ollama_base_url"]).strip():
            cur["ollama_base_url"] = _normalize_v1_url(payload["ollama_base_url"], "http://127.0.0.1:11434/v1")
        if "lmstudio_base_url" in payload and str(payload["lmstudio_base_url"]).strip():
            cur["lmstudio_base_url"] = _normalize_v1_url(payload["lmstudio_base_url"], "http://127.0.0.1:1234/v1")
        if "api_key" in payload and str(payload["api_key"]).strip():
            cur["api_key"] = str(payload["api_key"]).strip()[:200]
        if "temperature" in payload:
            cur["temperature"] = max(0.0, min(2.0, float(payload["temperature"])))
        if "max_tokens" in payload:
            cur["max_tokens"] = max(64, min(16384, int(payload["max_tokens"])))
        if "timeout_sec" in payload:
            cur["timeout_sec"] = max(10, min(300, int(payload["timeout_sec"])))
        if "keep_alive" in payload:
            cur["keep_alive"] = str(payload["keep_alive"] or "30m").strip()[:20]
        cur["updated_at"] = _now_iso()

        LOCAL_LLM_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = LOCAL_LLM_CONFIG_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(cur, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, LOCAL_LLM_CONFIG_FILE)
        return dict(cur)


def _is_embedding_model(model_id: str) -> bool:
    low = str(model_id or "").lower()
    return any(tok in low for tok in ("embed", "bge-", "nomic-embed", "mxbai-embed"))


def _http_json(
    url: str,
    body: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, str]] = None,
    timeout: float = 3.0,
) -> Tuple[bool, Any, str]:
    hdrs = {"Accept": "application/json"}
    data = None
    if body is not None:
        hdrs["Content-Type"] = "application/json; charset=utf-8"
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
    if headers:
        hdrs.update(headers)
    req = Request(url, data=data, headers=hdrs, method="POST" if data is not None else "GET")
    try:
        with urlopen(req, timeout=timeout) as resp:
            txt = resp.read().decode("utf-8", errors="replace")
            return True, json.loads(txt) if txt.strip() else {}, ""
    except HTTPError as exc:
        err = exc.read().decode("utf-8", errors="replace") if exc.fp else str(exc)
        return False, None, f"HTTP {exc.code}: {err[:300]}"
    except URLError as exc:
        return False, None, str(exc.reason)
    except Exception as exc:
        return False, None, str(exc)


def find_ollama_exe() -> Optional[str]:
    hit = shutil.which("ollama")
    if hit:
        return hit
    if os.name == "nt":
        cand = Path(os.path.expandvars(r"%LOCALAPPDATA%\Programs\Ollama\ollama.exe"))
        if cand.exists():
            return str(cand)
    return None


def find_lmstudio_exe() -> Optional[str]:
    if os.name == "nt":
        for raw in (
            r"C:\Program Files\LM Studio\LM Studio.exe",
            os.path.expandvars(r"%LOCALAPPDATA%\Programs\LM Studio\LM Studio.exe"),
            os.path.expandvars(r"%LOCALAPPDATA%\LM-Studio\LM Studio.exe"),
        ):
            if raw and os.path.exists(raw):
                return raw
    return shutil.which("lms")


def _can_reach_url_fast(url: str, timeout: float = 0.25) -> bool:
    try:
        parsed = urlparse(url)
        host = parsed.hostname or "127.0.0.1"
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def probe_local_llm_servers(custom_cfg: Optional[Dict[str, Any]] = None, refresh: bool = False) -> Dict[str, Any]:
    """Ollama (11434)와 LM Studio (1234) 서버 생존 상태 및 로드된 모델 목록을 병렬로 빠르게 탐지합니다."""
    now = time.time()
    if custom_cfg is None and not refresh:
        cached = _PROBE_CACHE.get("data")
        if cached and (now - float(_PROBE_CACHE.get("at") or 0.0)) < 4.0:
            return dict(cached)

    cfg = custom_cfg or load_local_llm_config()
    ol_v1 = _normalize_v1_url(cfg.get("ollama_base_url", ""), "http://127.0.0.1:11434/v1")
    lms_v1 = _normalize_v1_url(cfg.get("lmstudio_base_url", ""), "http://127.0.0.1:1234/v1")
    ol_root = ol_v1[:-3] if ol_v1.endswith("/v1") else ol_v1

    def _probe_ollama() -> Dict[str, Any]:
        models: List[Dict[str, Any]] = []
        running = False
        err = ""
        if not _can_reach_url_fast(ol_v1, timeout=0.25):
            return {"running": False, "models": [], "error": "연결 대기 (포트 응답 없음)"}
        ok_tags, tags_data, tags_err = _http_json(f"{ol_root}/api/tags", timeout=1.0)
        if ok_tags and isinstance(tags_data, dict):
            running = True
            for m in tags_data.get("models") or []:
                if not isinstance(m, dict):
                    continue
                mid = str(m.get("name") or m.get("model") or "").strip()
                if not mid:
                    continue
                det = m.get("details") if isinstance(m.get("details"), dict) else {}
                models.append(
                    {
                        "id": mid,
                        "provider": "ollama",
                        "parameter_size": str(det.get("parameter_size") or ""),
                        "quantization": str(det.get("quantization_level") or ""),
                        "is_embedding": _is_embedding_model(mid),
                    }
                )
        else:
            ok_v1, v1_data, v1_err = _http_json(f"{ol_v1}/models", timeout=1.0)
            if ok_v1 and isinstance(v1_data, dict):
                running = True
                for m in v1_data.get("data") or []:
                    mid = str((m or {}).get("id") or "").strip()
                    if mid:
                        models.append({"id": mid, "provider": "ollama", "is_embedding": _is_embedding_model(mid)})
            else:
                err = tags_err or v1_err
        return {"running": running, "models": models, "error": "" if running else err}

    def _probe_lms() -> Dict[str, Any]:
        models: List[Dict[str, Any]] = []
        running = False
        err = ""
        if not _can_reach_url_fast(lms_v1, timeout=0.25):
            return {"running": False, "models": [], "error": "LM Studio Developer Server를 시작하세요."}
        ok_lms, lms_data, lms_e = _http_json(f"{lms_v1}/models", timeout=1.0)
        if ok_lms and isinstance(lms_data, dict):
            running = True
            for m in lms_data.get("data") or []:
                mid = str((m or {}).get("id") or "").strip()
                if mid:
                    models.append({"id": mid, "provider": "lmstudio", "is_embedding": _is_embedding_model(mid)})
        else:
            err = lms_e
        return {"running": running, "models": models, "error": "" if running else err}

    with ThreadPoolExecutor(max_workers=2) as pool:
        f_ol = pool.submit(_probe_ollama)
        f_lms = pool.submit(_probe_lms)
        ol_res = f_ol.result()
        lms_res = f_lms.result()

    ol_models = ol_res["models"]
    ol_running = ol_res["running"]
    ol_err = ol_res["error"]
    lms_models = lms_res["models"]
    lms_running = lms_res["running"]
    lms_err = lms_res["error"]

    all_chat_models = [m for m in (lms_models + ol_models) if not m.get("is_embedding")]
    recommended = all_chat_models[0] if all_chat_models else None

    out = {
        "ok": True,
        "checked_at": _now_iso(),
        "ollama": {
            "running": ol_running,
            "installed": bool(find_ollama_exe()),
            "exe_path": find_ollama_exe() or "",
            "base_url": ol_v1,
            "models": ol_models,
            "chat_model_count": len([m for m in ol_models if not m.get("is_embedding")]),
            "error": "" if ol_running else ol_err,
        },
        "lmstudio": {
            "running": lms_running,
            "installed": bool(find_lmstudio_exe()),
            "exe_path": find_lmstudio_exe() or "",
            "base_url": lms_v1,
            "models": lms_models,
            "chat_model_count": len([m for m in lms_models if not m.get("is_embedding")]),
            "error": "" if lms_running else lms_err,
        },
        "recommended": recommended,
        "any_local_ready": bool(all_chat_models),
        "config": cfg,
    }
    if custom_cfg is None:
        _PROBE_CACHE.update({"at": time.time(), "data": out})
    return out


def start_ollama_daemon() -> Dict[str, Any]:
    """로컬에 Ollama가 설치되어 있지만 꺼져 있을 때 `ollama serve` 백그라운드 구동을 시도합니다."""
    st = probe_local_llm_servers()
    if st["ollama"]["running"]:
        return {"ok": True, "already_running": True, "ollama": st["ollama"]}
    exe = find_ollama_exe()
    if not exe:
        return {"ok": False, "error": "ollama.exe 설치 경로를 찾을 수 없습니다."}
    creationflags = 0
    if os.name == "nt":
        creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0) | getattr(subprocess, "DETACHED_PROCESS", 0)
    try:
        subprocess.Popen([exe, "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=creationflags)
        for _ in range(12):
            time.sleep(0.5)
            chk = probe_local_llm_servers()
            if chk["ollama"]["running"]:
                return {"ok": True, "started": True, "ollama": chk["ollama"]}
        return {"ok": False, "error": "ollama serve 시작 후 응답 대기 시간이 초과되었습니다."}
    except Exception as exc:
        return {"ok": False, "error": f"ollama serve 실행 실패: {exc}"}


def resolve_target_endpoint(
    provider: str = "auto_local_first",
    model: str = "",
    base_url_override: str = "",
) -> Tuple[str, str, str]:
    """
    (resolved_provider, base_url, resolved_model) 반환.
    로컬 서버가 준비되지 않은 경우 ("", "", "") 반환.
    """
    cfg = load_local_llm_config()
    req_prov = str(provider or cfg.get("default_provider") or "auto_local_first").strip().lower()
    req_model = str(model or "").strip()
    if not req_model:
        req_model = str(cfg.get("default_model") or "").strip()

    if req_model.startswith("ollama:"):
        req_prov = "ollama"
        req_model = req_model.split(":", 1)[1].strip()
    elif req_model.startswith("lmstudio:"):
        req_prov = "lmstudio"
        req_model = req_model.split(":", 1)[1].strip()

    if base_url_override and str(base_url_override).strip():
        ovr_url = _normalize_v1_url(base_url_override, "http://127.0.0.1:1234/v1")
        ok_m, m_data, _ = _http_json(f"{ovr_url}/models", timeout=1.5)
        if not req_model and ok_m and isinstance(m_data, dict):
            cands = [str((x or {}).get("id") or "") for x in (m_data.get("data") or []) if x]
            chat_cands = [c for c in cands if c and not _is_embedding_model(c)]
            if chat_cands:
                req_model = chat_cands[0]
        prov_tag = req_prov if req_prov in ("ollama", "lmstudio") else ("ollama" if "11434" in ovr_url else "lmstudio")
        return prov_tag, ovr_url, req_model

    probe = probe_local_llm_servers(cfg)

    def _pick_model(prov_name: str, explicit_m: str) -> str:
        ms = [m for m in (probe.get(prov_name, {}).get("models") or []) if not m.get("is_embedding")]
        if explicit_m:
            # explicit_m가 다른 백엔드 전용 이름인지 체크하지 않고 우선 전달 (서버에 모델이 있으면 그대로 동작)
            return explicit_m
        return str(ms[0]["id"]) if ms else ""

    if req_prov == "lmstudio":
        if probe["lmstudio"]["running"]:
            m = _pick_model("lmstudio", req_model)
            if m:
                return "lmstudio", probe["lmstudio"]["base_url"], m
        return "", "", ""

    if req_prov == "ollama":
        if probe["ollama"]["running"]:
            m = _pick_model("ollama", req_model)
            if m:
                return "ollama", probe["ollama"]["base_url"], m
        return "", "", ""

    if req_prov == "auto_local_first":
        # 명시적 모델명이 Ollama 또는 LM Studio에 존재하는 쪽 우선 선택
        if req_model:
            for p_name in ("lmstudio", "ollama"):
                if probe[p_name]["running"]:
                    ids = {m["id"] for m in probe[p_name]["models"]}
                    if req_model in ids:
                        return p_name, probe[p_name]["base_url"], req_model
        for p_name in ("lmstudio", "ollama"):
            if probe[p_name]["running"] and probe[p_name]["chat_model_count"] > 0:
                m = _pick_model(p_name, req_model)
                if m:
                    return p_name, probe[p_name]["base_url"], m
    return "", "", ""


def chat_completion_local(
    prompt: str,
    system_prompt: str = "",
    provider: str = "auto_local_first",
    model: str = "",
    base_url: str = "",
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
    timeout_sec: Optional[int] = None,
) -> Dict[str, Any]:
    """Ollama 또는 LM Studio OpenAI 호환 `/v1/chat/completions`를 직접 호출합니다 (토큰 제한 없음)."""
    cfg = load_local_llm_config()
    resolved_prov, endpoint_v1, resolved_model = resolve_target_endpoint(
        provider=provider,
        model=model,
        base_url_override=base_url,
    )
    if not endpoint_v1 or not resolved_model:
        return {
            "ok": False,
            "error": "실행 중인 Ollama(:11434) 또는 LM Studio(:1234) 서버 및 로드된 채팅 모델을 찾지 못했습니다.",
        }

    messages: List[Dict[str, str]] = []
    if system_prompt and str(system_prompt).strip():
        messages.append({"role": "system", "content": str(system_prompt).strip()})
    messages.append({"role": "user", "content": str(prompt or "").strip()})

    temp_val = cfg["temperature"] if temperature is None else float(temperature)
    max_tok_val = cfg["max_tokens"] if max_tokens is None else int(max_tokens)
    t_out = float(cfg["timeout_sec"] if timeout_sec is None else timeout_sec)
    api_key = str(cfg.get("api_key") or "local-no-key-required").strip()

    body: Dict[str, Any] = {
        "model": resolved_model,
        "messages": messages,
        "temperature": temp_val,
        "max_tokens": max_tok_val,
        "stream": False,
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
    }

    t0 = time.time()
    ok, data, err = _http_json(f"{endpoint_v1}/chat/completions", body=body, headers=headers, timeout=t_out)
    elapsed = round(time.time() - t0, 2)

    if not ok or not isinstance(data, dict):
        # 구버전 Ollama fallback (/api/chat)
        if resolved_prov == "ollama":
            ol_root = endpoint_v1[:-3] if endpoint_v1.endswith("/v1") else endpoint_v1
            ok2, data2, err2 = _http_json(
                f"{ol_root}/api/chat",
                body={
                    "model": resolved_model,
                    "messages": messages,
                    "stream": False,
                    "keep_alive": cfg.get("keep_alive", "30m"),
                    "options": {"temperature": temp_val, "num_predict": max_tok_val},
                },
                timeout=t_out,
            )
            elapsed = round(time.time() - t0, 2)
            if ok2 and isinstance(data2, dict):
                txt = str(((data2.get("message") or {}).get("content")) or "").strip()
                return {
                    "ok": bool(txt),
                    "provider": resolved_prov,
                    "model": resolved_model,
                    "base_url": endpoint_v1,
                    "reply": txt,
                    "seconds": elapsed,
                    "usage": {
                        "prompt_tokens": data2.get("prompt_eval_count", 0),
                        "completion_tokens": data2.get("eval_count", 0),
                    },
                }
            return {"ok": False, "provider": resolved_prov, "model": resolved_model, "error": err2 or err}
        return {"ok": False, "provider": resolved_prov, "model": resolved_model, "base_url": endpoint_v1, "error": err}

    choices = data.get("choices") or []
    first_msg = (choices[0].get("message") or {}) if choices and isinstance(choices[0], dict) else {}
    reply_txt = str(first_msg.get("content") or "").strip()
    if not reply_txt and first_msg.get("reasoning_content"):
        reply_txt = str(first_msg.get("reasoning_content") or "").strip()

    return {
        "ok": bool(reply_txt),
        "provider": resolved_prov,
        "model": resolved_model,
        "base_url": endpoint_v1,
        "reply": reply_txt,
        "seconds": elapsed,
        "usage": data.get("usage") if isinstance(data.get("usage"), dict) else {},
    }
