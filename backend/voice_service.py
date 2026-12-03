"""
VINCO AI Virtual Office — 완전 로컬·서버형 양방향 음성 입출력(STT + TTS) 서비스 모듈 ($0, 유료 API 키 불필요)

1. 로컬 STT (Speech-to-Text):
   - `faster-whisper` (CTranslate2 + PyAV 내장 디코더 + Silero VAD)
   - 기본 모델: `small` (`tiny` / `base` / `small` / `medium` 목록 제공, 사용자가 선택·활성화한 모델만 `models/voice/whisper/<size>/`에 다운로드)
   - GPU(CUDA) 가용 시 우선 시도 후, CUDA 런타임 DLL 미비 시 즉시 멀티스레드 CPU(`int8`)로 무중단 자동 폴백

2. 서버형 신경망·로컬 TTS (Text-to-Speech):
   - `auto` (기본): 직원별 성별·직급 다중 신경망 보이스(`edge_neural`: SunHi / InJoon / Hyunsu) 우선 합성 → 오프라인 시 `piper_local` → `windows_sapi` 자동 폴백
   - `piper_local`: 100% 오프라인 로컬 ONNX VITS 신경망(`rhasspy/piper-voices` `ko_KR-kss-medium.onnx`)
   - `windows_sapi`: 0MB 추가 설치 없는 Windows 내장 SAPI5(`Microsoft Heami Desktop` ko-KR) 오프라인 WAV 합성
"""
from __future__ import annotations

import asyncio
import hashlib
import io
import json
import os
import re
import site
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import wave
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from backend.config_paths import (
    CHARACTER_CONFIGS_FILE,
    ROOT,
    VOICE_CACHE_DIR,
    VOICE_MODELS_DIR,
    VOICE_SETTINGS_FILE,
)


def _ensure_venv_site_packages() -> bool:
    """Allows `python server.py 8080` (same major.minor ABI as `.venv`) to import `.venv` packages directly."""
    venv_sp = ROOT / ".venv" / "Lib" / "site-packages"
    if venv_sp.is_dir():
        sp_str = str(venv_sp)
        if sp_str not in sys.path:
            site.addsitedir(sp_str)
        if hasattr(os, "add_dll_directory"):
            for sub in ("ctranslate2", "onnxruntime/capi", "av.libs", "numpy.libs"):
                dll_dir = venv_sp / sub
                if dll_dir.is_dir():
                    try:
                        os.add_dll_directory(str(dll_dir))
                    except OSError:
                        pass
    try:
        import faster_whisper  # noqa: F401
        return True
    except Exception:
        return False


_IN_PROCESS_AVAILABLE = _ensure_venv_site_packages()
VENV_PYTHON_EXE = ROOT / ".venv" / "Scripts" / "python.exe"

WHISPER_MODELS_DIR = VOICE_MODELS_DIR / "whisper"
PIPER_MODELS_DIR = VOICE_MODELS_DIR / "piper"

PIPER_KO_MODEL_NAME = "ko_KR-kss-medium"
PIPER_KO_ONNX_URL = (
    "https://huggingface.co/rhasspy/piper-voices/resolve/main/ko/ko_KR/kss/medium/ko_KR-kss-medium.onnx"
)
PIPER_KO_JSON_URL = (
    "https://huggingface.co/rhasspy/piper-voices/resolve/main/ko/ko_KR/kss/medium/ko_KR-kss-medium.onnx.json"
)

WHISPER_MODEL_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "tiny",
        "label": "Tiny (약 75MB · 초경량 테스트용)",
        "approx_size_mb": 75,
        "recommended": False,
    },
    {
        "id": "base",
        "label": "Base (약 145MB · 경량 빠른 응답)",
        "approx_size_mb": 145,
        "recommended": False,
    },
    {
        "id": "small",
        "label": "Small (약 460MB · 기본 권장 · 한국어 균형)",
        "approx_size_mb": 460,
        "recommended": True,
    },
    {
        "id": "medium",
        "label": "Medium (약 1.5GB · 고정밀 한국어 전사)",
        "approx_size_mb": 1500,
        "recommended": False,
    },
]

TTS_ENGINE_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "auto",
        "label": "자동 하이브리드 (다중 성별 신경망 우선 · 오프라인 시 로컬 Piper/SAPI 자동 전환)",
    },
    {
        "id": "piper_local",
        "label": "완전 오프라인 신경망 (Piper ONNX ko_KR-kss-medium · 로컬 CPU 전용)",
    },
    {
        "id": "edge_neural",
        "label": "다중 화자 신경망 보이스 (여성 선희 · 남성 인준 · 남성 현수)",
    },
    {
        "id": "windows_sapi",
        "label": "Windows 내장 오프라인 음성 (Microsoft Heami Desktop · 무설치 폴백)",
    },
]

VOICE_PRESETS: List[Dict[str, Any]] = [
    {
        "id": "ko_female_calm",
        "label": "선희 · 차분한 여성 아나운서 (기획·총괄 기본)",
        "gender": "female",
        "edge_voice": "ko-KR-SunHiNeural",
        "base_rate": 1.0,
        "base_pitch_hz": 0,
        "piper_length_scale": 1.0,
        "piper_pitch_ratio": 1.0,
    },
    {
        "id": "ko_male_steady",
        "label": "인준 · 중후한 남성 팀장톤 (총괄·리뷰)",
        "gender": "male",
        "edge_voice": "ko-KR-InJoonNeural",
        "base_rate": 1.0,
        "base_pitch_hz": -4,
        "piper_length_scale": 1.03,
        "piper_pitch_ratio": 0.86,
    },
    {
        "id": "ko_male_brisk",
        "label": "현수 · 경쾌한 남성 실무톤 (개발·구현 브리핑)",
        "gender": "male",
        "edge_voice": "ko-KR-HyunsuMultilingualNeural",
        "base_rate": 1.04,
        "base_pitch_hz": 0,
        "piper_length_scale": 0.94,
        "piper_pitch_ratio": 0.91,
    },
    {
        "id": "ko_female_bright",
        "label": "선희 브라이트 · 명랑·또렷한 여성 실무톤",
        "gender": "female",
        "edge_voice": "ko-KR-SunHiNeural",
        "base_rate": 1.07,
        "base_pitch_hz": 8,
        "piper_length_scale": 0.93,
        "piper_pitch_ratio": 1.06,
    },
    {
        "id": "ko_female_warm",
        "label": "선희 소프트 · 부드러운 여성 검토·상담톤",
        "gender": "female",
        "edge_voice": "ko-KR-SunHiNeural",
        "base_rate": 0.95,
        "base_pitch_hz": -5,
        "piper_length_scale": 1.06,
        "piper_pitch_ratio": 0.96,
    },
    {
        "id": "ko_local_piper",
        "label": "로컬 KSS · 100% 오프라인 Piper 한국어 전용톤",
        "gender": "female",
        "force_engine": "piper_local",
        "edge_voice": "ko-KR-SunHiNeural",
        "base_rate": 1.0,
        "base_pitch_hz": 0,
        "piper_length_scale": 1.0,
        "piper_pitch_ratio": 1.0,
    },
]

_PRESET_MAP: Dict[str, Dict[str, Any]] = {p["id"]: p for p in VOICE_PRESETS}
_VALID_WHISPER_MODELS = {m["id"] for m in WHISPER_MODEL_CATALOG}
_VALID_TTS_ENGINES = {e["id"] for e in TTS_ENGINE_CATALOG}

DEFAULT_WAKE_WORDS: List[str] = ["빈코", "팀장님", "오피스"]

DEFAULT_VOICE_SETTINGS: Dict[str, Any] = {
    "stt_model": "small",
    "stt_language": "ko",
    "stt_auto_submit": False,
    "handsfree_enabled": False,
    "wake_word_enabled": True,
    "wake_words": list(DEFAULT_WAKE_WORDS),
    "command_listen_sec": 15,
    "utterance_silence_sec": 1.8,
    "handsfree_auto_submit": False,
    "tts_engine": "auto",
    "default_voice_preset": "ko_female_calm",
    "auto_speak_bubble": True,
    "auto_speak_approval": False,
    "tts_muted": False,
}

_SETTINGS_LOCK = threading.Lock()
_WHISPER_LOCK = threading.Lock()
_PIPER_LOCK = threading.Lock()

_LOADED_WHISPER_MODEL: Any = None
_LOADED_WHISPER_NAME: Optional[str] = None
_LOADED_WHISPER_DEVICE: str = "unloaded"

_LOADED_PIPER_VOICE: Any = None


def _normalize_voice_settings(raw: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    cfg = dict(DEFAULT_VOICE_SETTINGS)
    if isinstance(raw, dict):
        sm = str(raw.get("stt_model") or cfg["stt_model"]).strip().lower()
        if sm in _VALID_WHISPER_MODELS:
            cfg["stt_model"] = sm
        lang = str(raw.get("stt_language") or "ko").strip().lower()
        cfg["stt_language"] = lang if lang in ("ko", "en", "ja", "auto") else "ko"
        cfg["stt_auto_submit"] = bool(raw.get("stt_auto_submit", False))
        cfg["handsfree_enabled"] = bool(raw.get("handsfree_enabled", False))
        cfg["wake_word_enabled"] = bool(raw.get("wake_word_enabled", True))
        cfg["handsfree_auto_submit"] = bool(raw.get("handsfree_auto_submit", False))
        raw_ww = raw.get("wake_words")
        if isinstance(raw_ww, str):
            parsed_ww = [w.strip() for w in re.split(r"[,/|\n]+", raw_ww) if w.strip()]
        elif isinstance(raw_ww, list):
            parsed_ww = [str(w).strip() for w in raw_ww if str(w).strip()]
        else:
            parsed_ww = list(DEFAULT_WAKE_WORDS)
        cfg["wake_words"] = parsed_ww[:10] if parsed_ww else list(DEFAULT_WAKE_WORDS)
        try:
            cmd_sec = int(float(raw.get("command_listen_sec", cfg["command_listen_sec"])))
            cfg["command_listen_sec"] = max(5, min(120, cmd_sec))
        except (TypeError, ValueError):
            pass
        try:
            sil_sec = round(float(raw.get("utterance_silence_sec", cfg["utterance_silence_sec"])), 1)
            cfg["utterance_silence_sec"] = max(0.8, min(6.0, sil_sec))
        except (TypeError, ValueError):
            pass
        te = str(raw.get("tts_engine") or cfg["tts_engine"]).strip().lower()
        if te in _VALID_TTS_ENGINES:
            cfg["tts_engine"] = te
        vp = str(raw.get("default_voice_preset") or cfg["default_voice_preset"]).strip()
        if vp in _PRESET_MAP:
            cfg["default_voice_preset"] = vp
        cfg["auto_speak_bubble"] = bool(raw.get("auto_speak_bubble", True))
        cfg["auto_speak_approval"] = bool(raw.get("auto_speak_approval", False))
        cfg["tts_muted"] = bool(raw.get("tts_muted", False))
    return cfg


def load_voice_settings() -> Dict[str, Any]:
    with _SETTINGS_LOCK:
        if VOICE_SETTINGS_FILE.is_file():
            try:
                data = json.loads(VOICE_SETTINGS_FILE.read_text(encoding="utf-8"))
                return _normalize_voice_settings(data)
            except Exception:
                pass
        return dict(DEFAULT_VOICE_SETTINGS)


def save_voice_settings(updates: Dict[str, Any]) -> Dict[str, Any]:
    cur = load_voice_settings()
    if isinstance(updates, dict):
        merged = {**cur, **updates}
    else:
        merged = cur
    norm = _normalize_voice_settings(merged)
    with _SETTINGS_LOCK:
        VOICE_SETTINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = VOICE_SETTINGS_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(norm, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, VOICE_SETTINGS_FILE)
    return norm


def is_whisper_model_installed(model_size: str) -> bool:
    """Checks disk ONLY — never downloads unselected models."""
    size = str(model_size or "").strip().lower()
    if size not in _VALID_WHISPER_MODELS:
        return False
    direct_bin = WHISPER_MODELS_DIR / size / "model.bin"
    if direct_bin.is_file():
        return True
    hf_cache_dir = WHISPER_MODELS_DIR / f"models--Systran--faster-whisper-{size}"
    if hf_cache_dir.is_dir():
        for p in hf_cache_dir.rglob("model.bin"):
            if p.is_file():
                return True
    return False


def is_piper_korean_installed() -> bool:
    onnx_p = PIPER_MODELS_DIR / f"{PIPER_KO_MODEL_NAME}.onnx"
    json_p = PIPER_MODELS_DIR / f"{PIPER_KO_MODEL_NAME}.onnx.json"
    return onnx_p.is_file() and json_p.is_file() and onnx_p.stat().st_size > 1_000_000


def ensure_piper_korean_model() -> Tuple[Path, Path]:
    PIPER_MODELS_DIR.mkdir(parents=True, exist_ok=True)
    onnx_p = PIPER_MODELS_DIR / f"{PIPER_KO_MODEL_NAME}.onnx"
    json_p = PIPER_MODELS_DIR / f"{PIPER_KO_MODEL_NAME}.onnx.json"
    if not (json_p.is_file() and json_p.stat().st_size > 100):
        req_j = urllib.request.Request(PIPER_KO_JSON_URL, headers={"User-Agent": "VINCO-Voice/1.0"})
        with urllib.request.urlopen(req_j, timeout=30) as rj:
            tmp_j = json_p.with_suffix(".tmp")
            tmp_j.write_bytes(rj.read())
            os.replace(tmp_j, json_p)
    if not (onnx_p.is_file() and onnx_p.stat().st_size > 1_000_000):
        req_m = urllib.request.Request(PIPER_KO_ONNX_URL, headers={"User-Agent": "VINCO-Voice/1.0"})
        with urllib.request.urlopen(req_m, timeout=180) as rm:
            tmp_m = onnx_p.with_suffix(".tmp")
            with open(tmp_m, "wb") as f_out:
                while True:
                    chunk = rm.read(262144)
                    if not chunk:
                        break
                    f_out.write(chunk)
            os.replace(tmp_m, onnx_p)
    return onnx_p, json_p


def ensure_whisper_model_downloaded(model_size: str) -> Path:
    """Downloads ONLY the requested `model_size` into `models/voice/whisper/<size>`."""
    size = str(model_size or "small").strip().lower()
    if size not in _VALID_WHISPER_MODELS:
        size = "small"
    target_dir = WHISPER_MODELS_DIR / size
    if (target_dir / "model.bin").is_file():
        return target_dir
    if not _ensure_venv_site_packages():
        raise RuntimeError(".venv에 faster-whisper가 설치되어 있지 않습니다.")
    from faster_whisper.utils import download_model

    target_dir.mkdir(parents=True, exist_ok=True)
    downloaded_path = download_model(size, output_dir=str(target_dir))
    return Path(downloaded_path)


def _cuda_dlls_available() -> bool:
    if sys.platform != "win32":
        return True
    import ctypes
    try:
        ctypes.WinDLL("cublas64_12.dll")
        return True
    except OSError:
        return False


def _get_or_load_whisper(model_size: str, force_cpu: bool = False) -> Tuple[Any, str]:
    global _LOADED_WHISPER_MODEL, _LOADED_WHISPER_NAME, _LOADED_WHISPER_DEVICE
    size = str(model_size or "small").strip().lower()
    if size not in _VALID_WHISPER_MODELS:
        size = "small"

    with _WHISPER_LOCK:
        if (
            _LOADED_WHISPER_MODEL is not None
            and _LOADED_WHISPER_NAME == size
            and (not force_cpu or _LOADED_WHISPER_DEVICE == "cpu")
        ):
            return _LOADED_WHISPER_MODEL, _LOADED_WHISPER_DEVICE

        model_dir = ensure_whisper_model_downloaded(size)
        import ctranslate2
        from faster_whisper import WhisperModel

        cpu_threads = max(2, min(8, os.cpu_count() or 4))
        use_cuda = (not force_cpu) and (ctranslate2.get_cuda_device_count() > 0) and _cuda_dlls_available()
        if use_cuda:
            try:
                mdl = WhisperModel(str(model_dir), device="cuda", compute_type="float16")
                _LOADED_WHISPER_MODEL = mdl
                _LOADED_WHISPER_NAME = size
                _LOADED_WHISPER_DEVICE = "cuda"
                return mdl, "cuda"
            except Exception:
                pass

        mdl = WhisperModel(
            str(model_dir),
            device="cpu",
            compute_type="int8",
            cpu_threads=cpu_threads,
        )
        _LOADED_WHISPER_MODEL = mdl
        _LOADED_WHISPER_NAME = size
        _LOADED_WHISPER_DEVICE = "cpu"
        return mdl, "cpu"


def _run_venv_subcommand(action: str, payload: Dict[str, Any], timeout_sec: int = 180) -> Dict[str, Any]:
    if not VENV_PYTHON_EXE.is_file():
        raise RuntimeError(".venv Python 실행 파일을 찾을 수 없습니다.")
    proc = subprocess.run(
        [str(VENV_PYTHON_EXE), "-m", "backend.voice_service", action],
        input=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        capture_output=True,
        cwd=str(ROOT),
        timeout=timeout_sec,
    )
    if proc.returncode != 0:
        err_txt = proc.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"음성 엔진 서브프로세스 오류: {err_txt or proc.returncode}")
    return json.loads(proc.stdout.decode("utf-8", errors="replace"))


def _decode_audio_bytes_to_16k_f32(audio_bytes: bytes) -> Any:
    """Decodes WebM/Opus, WAV, MP3, Ogg, M4A in-memory to 16kHz mono float32 ndarray (compatible with PyAV 19+)."""
    import av
    import numpy as np

    resampler = av.AudioResampler(format="s16", layout="mono", rate=16000)
    chunks: List[Any] = []
    with av.open(io.BytesIO(audio_bytes), mode="r") as container:
        audio_streams = [s for s in container.streams if s.type == "audio"]
        if not audio_streams:
            raise ValueError("오디오 스트림을 찾을 수 없습니다.")
        for frame in container.decode(audio_streams[0]):
            frame.pts = None
            out_frames = resampler.resample(frame)
            if not isinstance(out_frames, list):
                out_frames = [out_frames] if out_frames is not None else []
            for of in out_frames:
                chunks.append(of.to_ndarray().reshape(-1))
        flushed = resampler.resample(None)
        if not isinstance(flushed, list):
            flushed = [flushed] if flushed is not None else []
        for of in flushed:
            chunks.append(of.to_ndarray().reshape(-1))

    if not chunks:
        return np.zeros(0, dtype=np.float32)
    pcm_s16 = np.concatenate(chunks)
    return pcm_s16.astype(np.float32) / 32768.0


def match_and_strip_wake_word(text: str, wake_words: Optional[List[str]] = None) -> Dict[str, Any]:
    """
    Checks whether `text` begins with one of `wake_words` (allowing optional short greeting interjection
    and Korean vocative particles like 야/아/님), and returns the stripped command text.
    """
    cleaned = re.sub(r"\s+", " ", str(text or "")).strip()
    words = [w.strip() for w in (wake_words or DEFAULT_WAKE_WORDS) if str(w).strip()]
    if not words:
        words = list(DEFAULT_WAKE_WORDS)
    if not cleaned:
        return {"matched": False, "wake_word": None, "command": "", "wake_only": False}

    token_patterns: List[Tuple[str, str]] = []
    for w in words:
        wl = w.lower()
        if wl in ("빈코", "빈코야", "vinco"):
            pat = r"(?:빈\s*코|빙\s*코|빈\s*코우|핀\s*코|vinco|binko)"
            canon = "빈코"
        elif wl in ("팀장님", "팀장", "총괄팀장", "총괄팀장님"):
            pat = r"(?:총괄\s*)?팀\s*장"
            canon = w
        elif wl in ("오피스", "가상오피스", "가상 오피스"):
            pat = r"(?:가상\s*)?오\s*피\s*스"
            canon = w
        else:
            compact_w = re.sub(r"\s+", "", w)
            pat = r"\s*".join(re.escape(ch) for ch in compact_w) if len(compact_w) >= 2 else re.escape(w)
            canon = w
        token_patterns.append((canon, pat))

    prefix_re = r"^[\s,.!?~\-]*(?:(?:어|음|저기|헤이|하이|오케이|야)\s*[,.\s]\s*)?"
    suffix_re = r"(?:야|아|님|씨|야아)?[\s,.!?~\-:]*(.*)$"

    for canon, pat in token_patterns:
        full_re = re.compile(prefix_re + pat + suffix_re, re.IGNORECASE)
        m = full_re.match(cleaned)
        if m:
            remainder = m.group(1).strip().lstrip(",.!?~-: ").strip()
            return {
                "matched": True,
                "wake_word": canon,
                "command": remainder,
                "wake_only": len(remainder) == 0,
            }

    return {"matched": False, "wake_word": None, "command": "", "wake_only": False}


def transcribe_audio_bytes(
    audio_bytes: bytes,
    filename_ext: str = ".webm",
    language: Optional[str] = None,
    model_override: Optional[str] = None,
    require_wake_word: bool = False,
    bypass_wake_once: bool = False,
) -> Dict[str, Any]:
    if not audio_bytes or len(audio_bytes) < 64:
        raise ValueError("녹음된 음성 데이터가 너무 짧거나 비어 있습니다.")

    settings = load_voice_settings()
    model_size = str(model_override or settings.get("stt_model") or "small").strip().lower()
    if model_size not in _VALID_WHISPER_MODELS:
        model_size = "small"
    eff_lang_cfg = str(language or settings.get("stt_language") or "ko").strip().lower()
    whisper_lang = None if eff_lang_cfg == "auto" else eff_lang_cfg
    wake_words = settings.get("wake_words") or DEFAULT_WAKE_WORDS
    enforce_wake = bool(require_wake_word and settings.get("wake_word_enabled", True) and not bypass_wake_once)

    ext = filename_ext if filename_ext.startswith(".") else f".{filename_ext}"
    if ext.lower() not in (".webm", ".wav", ".ogg", ".mp3", ".m4a", ".mp4"):
        ext = ".webm"

    t0 = time.perf_counter()
    if not _ensure_venv_site_packages():
        VOICE_CACHE_DIR.mkdir(parents=True, exist_ok=True)
        fd, tmp_path_str = tempfile.mkstemp(prefix="stt_", suffix=ext, dir=str(VOICE_CACHE_DIR))
        os.close(fd)
        tmp_path = Path(tmp_path_str)
        try:
            tmp_path.write_bytes(audio_bytes)
            return _run_venv_subcommand(
                "stt_file",
                {
                    "audio_path": str(tmp_path),
                    "language": eff_lang_cfg,
                    "model_size": model_size,
                    "require_wake_word": require_wake_word,
                    "bypass_wake_once": bypass_wake_once,
                },
            )
        finally:
            tmp_path.unlink(missing_ok=True)

    audio_f32 = _decode_audio_bytes_to_16k_f32(audio_bytes)
    if len(audio_f32) < 800:
        raise ValueError("오디오 길이가 너무 짧습니다 (0.05초 미만).")

    init_prompt = None
    if whisper_lang in (None, "ko"):
        expanded_hints = []
        for w in wake_words:
            expanded_hints.append(w)
            if not w.endswith(("야", "아", "님", "씨")):
                expanded_hints.append(f"{w}야")
        ww_hint = ", ".join(expanded_hints)
        init_prompt = f"{ww_hint}, 프로젝트 업무 지시."

    mdl, dev = _get_or_load_whisper(model_size, force_cpu=False)
    is_short_clip = len(audio_f32) <= 48000  # <= 3.0s @ 16kHz
    transcribe_kwargs: Dict[str, Any] = {
        "language": whisper_lang,
        "beam_size": 1 if is_short_clip else 3,
        "best_of": 1,
        "temperature": 0.0,
        "without_timestamps": True,
        "vad_filter": True,
        "vad_parameters": {"min_silence_duration_ms": 300},
        "no_speech_threshold": 0.6,
        "condition_on_previous_text": False,
    }
    if init_prompt:
        transcribe_kwargs["initial_prompt"] = init_prompt

    try:
        segments, info = mdl.transcribe(audio_f32, **transcribe_kwargs)
        seg_texts = [s.text.strip() for s in segments if s.text and s.text.strip()]
    except Exception as cuda_exc:
        if dev == "cuda":
            mdl, dev = _get_or_load_whisper(model_size, force_cpu=True)
            segments, info = mdl.transcribe(audio_f32, **transcribe_kwargs)
            seg_texts = [s.text.strip() for s in segments if s.text and s.text.strip()]
        else:
            raise cuda_exc

    raw_text = " ".join(seg_texts).strip()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    wake_info = match_and_strip_wake_word(raw_text, wake_words)
    if enforce_wake:
        if not wake_info["matched"]:
            return {
                "ok": True,
                "text": "",
                "raw_text": raw_text,
                "wake_filtered_out": True,
                "wake_matched": False,
                "wake_word": None,
                "wake_only": False,
                "language": getattr(info, "language", eff_lang_cfg or "ko"),
                "duration_sec": round(float(getattr(info, "duration", 0.0) or 0.0), 2),
                "elapsed_ms": elapsed_ms,
                "model": model_size,
                "device": dev,
                "engine": f"faster-whisper ({model_size}/{dev})",
            }
        final_text = wake_info["command"]
    else:
        # Even in armed follow-up or manual mic mode, if user happened to start with wake word + command, strip wake prefix cleanly
        final_text = wake_info["command"] if (wake_info["matched"] and not wake_info["wake_only"]) else raw_text

    return {
        "ok": True,
        "text": final_text,
        "raw_text": raw_text,
        "wake_filtered_out": False,
        "wake_matched": bool(wake_info["matched"]),
        "wake_word": wake_info["wake_word"],
        "wake_only": bool(wake_info["wake_only"]) if (enforce_wake or require_wake_word) else False,
        "language": getattr(info, "language", eff_lang_cfg or "ko"),
        "duration_sec": round(float(getattr(info, "duration", 0.0) or 0.0), 2),
        "elapsed_ms": elapsed_ms,
        "model": model_size,
        "device": dev,
        "engine": f"faster-whisper ({model_size}/{dev})",
    }


def clean_text_for_tts(raw_text: str, max_chars: int = 1600) -> str:
    txt = str(raw_text or "").strip()
    if not txt:
        return ""
    # Replace fenced code blocks with spoken notice
    txt = re.sub(r"```[\s\S]*?```", " 코드 블록 생략. ", txt)
    # Convert markdown links [label](url) -> label
    txt = re.sub(r"\[([^\]]+)\]\((?:https?|file)://[^\)]+\)", r"\1", txt)
    # Remove raw URLs and file:// paths
    txt = re.sub(r"(?:https?|file)://\S+", " 링크 ", txt)
    # Remove bracketed verification tags or stage codes if noisy
    txt = re.sub(r"\[(확실|추정|불확실|모름)\]", "", txt)
    # Strip markdown formatting tokens
    txt = re.sub(r"[`#*_~>|]+", " ", txt)
    # Collapse repeated punctuation / dashes
    txt = re.sub(r"[-=]{2,}", " ", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    if len(txt) > max_chars:
        cut = txt[:max_chars]
        last_dot = max(cut.rfind("."), cut.rfind("다."), cut.rfind("요."), cut.rfind("!"), cut.rfind("?"))
        txt = cut[: last_dot + 1] if last_dot > max_chars // 2 else (cut + " 이하 생략합니다.")
    return txt


def resolve_agent_voice_spec(
    agent_id: Optional[str] = None,
    voice_preset: Optional[str] = None,
    rate: Optional[float] = None,
    pitch_hz: Optional[int] = None,
) -> Dict[str, Any]:
    settings = load_voice_settings()
    preset_id = str(voice_preset or "").strip()
    char_rate: Optional[float] = None
    char_pitch: Optional[int] = None

    norm_aid = ""
    if agent_id:
        s_aid = str(agent_id).strip()
        norm_aid = s_aid.zfill(2) if s_aid.isdigit() else s_aid

    if norm_aid and CHARACTER_CONFIGS_FILE.is_file():
        try:
            chars = json.loads(CHARACTER_CONFIGS_FILE.read_text(encoding="utf-8"))
            c_entry = chars.get(norm_aid) if isinstance(chars, dict) else None
            if isinstance(c_entry, dict):
                if not preset_id and c_entry.get("voiceProfile") in _PRESET_MAP:
                    preset_id = str(c_entry["voiceProfile"])
                if c_entry.get("voiceRate") is not None:
                    try:
                        char_rate = float(c_entry["voiceRate"])
                    except (TypeError, ValueError):
                        pass
                if c_entry.get("voicePitch") is not None:
                    try:
                        char_pitch = int(float(c_entry["voicePitch"]))
                    except (TypeError, ValueError):
                        pass
                if not preset_id:
                    role_u = str(c_entry.get("triadRole") or "").upper()
                    aid_num = int(norm_aid) if norm_aid.isdigit() else 1
                    if role_u in ("HEAD", "LEAD"):
                        preset_id = "ko_male_steady" if aid_num % 2 == 1 else "ko_female_calm"
                    elif role_u == "REVIEWER":
                        preset_id = "ko_female_warm" if aid_num % 2 == 0 else "ko_male_steady"
                    elif role_u in ("BUILDER", "SUB_BUILDER"):
                        preset_id = "ko_male_brisk" if aid_num % 2 == 1 else "ko_female_bright"
        except Exception:
            pass

    if not preset_id or preset_id not in _PRESET_MAP:
        if norm_aid and norm_aid.isdigit():
            auto_cycle = [
                "ko_male_steady",
                "ko_female_calm",
                "ko_male_brisk",
                "ko_female_bright",
                "ko_female_warm",
            ]
            preset_id = auto_cycle[(int(norm_aid) - 1) % len(auto_cycle)]
        else:
            preset_id = settings.get("default_voice_preset") or "ko_female_calm"

    preset = _PRESET_MAP.get(preset_id, VOICE_PRESETS[0])
    aid_idx = int(norm_aid) if (norm_aid and norm_aid.isdigit()) else 0
    auto_rate_delta = (-0.04, 0.0, 0.04, -0.02, 0.03, -0.03, 0.02)[aid_idx % 7] if aid_idx else 0.0
    auto_pitch_delta = (-5, 0, 5, -3, 7, -7, 3)[aid_idx % 7] if aid_idx else 0

    eff_rate = (
        rate
        if rate is not None
        else (char_rate if char_rate is not None else (float(preset["base_rate"]) + auto_rate_delta))
    )
    eff_rate = max(0.7, min(1.45, float(eff_rate)))

    eff_pitch = (
        pitch_hz
        if pitch_hz is not None
        else (char_pitch if char_pitch is not None else (int(preset["base_pitch_hz"]) + auto_pitch_delta))
    )
    eff_pitch = max(-25, min(25, int(eff_pitch)))

    return {
        "preset_id": preset["id"],
        "preset_label": preset["label"],
        "edge_voice": preset["edge_voice"],
        "force_engine": preset.get("force_engine"),
        "rate": round(eff_rate, 2),
        "pitch_hz": eff_pitch,
        "piper_length_scale": round(float(preset["piper_length_scale"]) / eff_rate, 3),
        "piper_pitch_ratio": round(
            float(preset["piper_pitch_ratio"]) * (1.0 + (eff_pitch * 0.006)), 3
        ),
    }


def _synthesize_edge_neural_mp3(text: str, spec: Dict[str, Any]) -> bytes:
    import edge_tts

    rate_pct = int(round((float(spec["rate"]) - 1.0) * 100))
    rate_str = f"{rate_pct:+d}%"
    pitch_val = int(spec["pitch_hz"])
    pitch_str = f"{pitch_val:+d}Hz"

    async def _collect() -> bytes:
        comm = edge_tts.Communicate(
            text=text,
            voice=spec["edge_voice"],
            rate=rate_str,
            pitch=pitch_str,
        )
        buf = bytearray()
        async for chunk in comm.stream():
            if chunk.get("type") == "audio" and chunk.get("data"):
                buf.extend(chunk["data"])
        return bytes(buf)

    data = asyncio.run(_collect())
    if len(data) < 128:
        raise RuntimeError("Edge 신경망 TTS 오디오 스트림이 비어 있습니다.")
    return data


def _apply_wav_sample_rate_shift(wav_bytes: bytes, pitch_ratio: float) -> bytes:
    """Lightweight header sample-rate tweak for subtle speaker tone differentiation in offline WAV."""
    if abs(pitch_ratio - 1.0) < 0.02 or len(wav_bytes) < 44:
        return wav_bytes
    try:
        with wave.open(io.BytesIO(wav_bytes), "rb") as r_wav:
            n_ch = r_wav.getnchannels()
            sampwidth = r_wav.getsampwidth()
            orig_fr = r_wav.getframerate()
            frames = r_wav.readframes(r_wav.getnframes())
        new_fr = max(12000, min(36000, int(round(orig_fr * pitch_ratio))))
        out_io = io.BytesIO()
        with wave.open(out_io, "wb") as w_wav:
            w_wav.setnchannels(n_ch)
            w_wav.setsampwidth(sampwidth)
            w_wav.setframerate(new_fr)
            w_wav.writeframes(frames)
        return out_io.getvalue()
    except Exception:
        return wav_bytes


def _synthesize_piper_local_wav(text: str, spec: Dict[str, Any]) -> bytes:
    global _LOADED_PIPER_VOICE
    with _PIPER_LOCK:
        if _LOADED_PIPER_VOICE is None:
            onnx_p, json_p = ensure_piper_korean_model()
            from piper import PiperVoice

            _LOADED_PIPER_VOICE = PiperVoice.load(str(onnx_p), config_path=str(json_p), use_cuda=False)
        voice = _LOADED_PIPER_VOICE

    from piper import SynthesisConfig

    length_scale = max(0.65, min(1.5, float(spec.get("piper_length_scale", 1.0))))
    syn_cfg = SynthesisConfig(length_scale=length_scale, normalize_audio=True)
    out_io = io.BytesIO()
    with wave.open(out_io, "wb") as wav_writer:
        voice.synthesize_wav(text, wav_writer, syn_config=syn_cfg)
    raw_wav = out_io.getvalue()
    if len(raw_wav) <= 44:
        raise RuntimeError("Piper 로컬 신경망 합성 결과가 비어 있습니다.")
    return _apply_wav_sample_rate_shift(raw_wav, float(spec.get("piper_pitch_ratio", 1.0)))


def _synthesize_windows_sapi_wav(text: str, spec: Dict[str, Any]) -> bytes:
    VOICE_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    fd, wav_path_str = tempfile.mkstemp(prefix="sapi_", suffix=".wav", dir=str(VOICE_CACHE_DIR))
    os.close(fd)
    wav_path = Path(wav_path_str)
    sapi_rate = max(-5, min(5, int(round((float(spec.get("rate", 1.0)) - 1.0) * 10))))
    ps_script = f"""
Add-Type -AssemblyName System.Speech
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$koVoice = $synth.GetInstalledVoices() | Where-Object {{ $_.VoiceInfo.Culture.Name -like 'ko*' }} | Select-Object -First 1
if ($koVoice) {{ $synth.SelectVoice($koVoice.VoiceInfo.Name) }}
$synth.Rate = {sapi_rate}
$synth.SetOutputToWaveFile($env:VINCO_TTS_OUT)
$synth.Speak($env:VINCO_TTS_TEXT)
$synth.Dispose()
"""
    env = os.environ.copy()
    env["VINCO_TTS_OUT"] = str(wav_path)
    env["VINCO_TTS_TEXT"] = text
    try:
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_script],
            env=env,
            capture_output=True,
            timeout=30,
        )
        if proc.returncode != 0 or not wav_path.is_file() or wav_path.stat().st_size <= 44:
            raise RuntimeError("Windows SAPI5 음성 합성 실패")
        return wav_path.read_bytes()
    finally:
        try:
            wav_path.unlink(missing_ok=True)
        except OSError:
            pass


def _prune_voice_cache(max_files: int = 60) -> None:
    try:
        files = [
            p
            for p in VOICE_CACHE_DIR.iterdir()
            if p.is_file() and p.name.startswith("tts_") and p.suffix in (".mp3", ".wav")
        ]
        if len(files) <= max_files:
            return
        files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
        for old_f in files[max_files:]:
            try:
                old_f.unlink(missing_ok=True)
            except OSError:
                pass
    except OSError:
        pass


def synthesize_speech_bytes(
    raw_text: str,
    agent_id: Optional[str] = None,
    voice_preset: Optional[str] = None,
    rate: Optional[float] = None,
    pitch_hz: Optional[int] = None,
    engine_override: Optional[str] = None,
) -> Tuple[bytes, str, str]:
    """Returns `(audio_bytes, content_type, engine_used)`."""
    cleaned = clean_text_for_tts(raw_text)
    if not cleaned:
        raise ValueError("읽어줄 텍스트 내용이 비어 있습니다.")

    settings = load_voice_settings()
    spec = resolve_agent_voice_spec(agent_id=agent_id, voice_preset=voice_preset, rate=rate, pitch_hz=pitch_hz)
    req_engine = str(engine_override or spec.get("force_engine") or settings.get("tts_engine") or "auto").strip().lower()
    if req_engine not in _VALID_TTS_ENGINES:
        req_engine = "auto"

    cache_key_raw = json.dumps(
        {"t": cleaned, "e": req_engine, "s": spec},
        ensure_ascii=False,
        sort_keys=True,
    )
    digest = hashlib.sha256(cache_key_raw.encode("utf-8")).hexdigest()[:24]
    VOICE_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    for ext, mime, eng_tag in (
        (".mp3", "audio/mpeg", "cached_mp3"),
        (".wav", "audio/wav", "cached_wav"),
    ):
        cached_f = VOICE_CACHE_DIR / f"tts_{digest}{ext}"
        if cached_f.is_file() and cached_f.stat().st_size > 128:
            return cached_f.read_bytes(), mime, eng_tag

    if not _ensure_venv_site_packages() and req_engine != "windows_sapi":
        sub_res = _run_venv_subcommand(
            "tts_bytes",
            {
                "text": cleaned,
                "agent_id": agent_id,
                "voice_preset": voice_preset,
                "rate": rate,
                "pitch_hz": pitch_hz,
                "engine_override": req_engine,
            },
        )
        out_p = Path(sub_res["audio_path"])
        data = out_p.read_bytes()
        return data, sub_res["content_type"], sub_res["engine"]

    if req_engine == "windows_sapi":
        order = ["windows_sapi"]
    elif req_engine == "piper_local":
        order = ["piper_local", "windows_sapi"]
    elif req_engine == "edge_neural":
        order = ["edge_neural", "piper_local", "windows_sapi"]
    else:
        order = ["edge_neural", "piper_local", "windows_sapi"]

    last_err: Optional[Exception] = None
    for eng in order:
        try:
            if eng == "edge_neural":
                audio_data = _synthesize_edge_neural_mp3(cleaned, spec)
                mime_type = "audio/mpeg"
                ext_out = ".mp3"
            elif eng == "piper_local":
                audio_data = _synthesize_piper_local_wav(cleaned, spec)
                mime_type = "audio/wav"
                ext_out = ".wav"
            else:
                audio_data = _synthesize_windows_sapi_wav(cleaned, spec)
                mime_type = "audio/wav"
                ext_out = ".wav"

            cache_target = VOICE_CACHE_DIR / f"tts_{digest}{ext_out}"
            try:
                cache_target.write_bytes(audio_data)
                _prune_voice_cache()
            except OSError:
                pass
            return audio_data, mime_type, eng
        except Exception as exc:
            last_err = exc
            continue

    raise RuntimeError(f"음성 합성 실패: {last_err}")


def warmup_voice_models(prepare_stt: bool = True, prepare_piper: bool = False) -> Dict[str, Any]:
    """Downloads/warms ONLY the currently active STT model (`settings['stt_model']`) and optionally local Piper."""
    settings = load_voice_settings()
    active_stt = settings["stt_model"]
    result: Dict[str, Any] = {"ok": True, "stt_model": active_stt}

    if not _ensure_venv_site_packages():
        return _run_venv_subcommand(
            "warmup",
            {"prepare_stt": prepare_stt, "prepare_piper": prepare_piper},
            timeout_sec=300,
        )

    if prepare_stt:
        _, dev = _get_or_load_whisper(active_stt, force_cpu=False)
        result["stt_device"] = dev
        result["stt_installed"] = is_whisper_model_installed(active_stt)

    if prepare_piper or settings.get("tts_engine") == "piper_local":
        ensure_piper_korean_model()
        result["piper_installed"] = is_piper_korean_installed()

    result["status"] = get_voice_service_status()
    return result


def get_voice_service_status() -> Dict[str, Any]:
    settings = load_voice_settings()
    active_stt = settings["stt_model"]
    models_status = []
    for item in WHISPER_MODEL_CATALOG:
        mid = item["id"]
        inst = is_whisper_model_installed(mid)
        models_status.append(
            {
                **item,
                "installed": inst,
                "active": mid == active_stt,
                "loaded_in_memory": (_LOADED_WHISPER_NAME == mid and _LOADED_WHISPER_MODEL is not None),
                "status_label": (
                    "활성 · 설치됨"
                    if (mid == active_stt and inst)
                    else ("설치됨 (대기)" if inst else "미설치 (사용 설정 시 자동 준비)")
                ),
            }
        )

    venv_ready = _IN_PROCESS_AVAILABLE or VENV_PYTHON_EXE.is_file()
    return {
        "ok": True,
        "venv_ready": venv_ready,
        "in_process": _IN_PROCESS_AVAILABLE,
        "settings": settings,
        "stt": {
            "engine": "faster-whisper",
            "active_model": active_stt,
            "active_installed": is_whisper_model_installed(active_stt),
            "loaded_model": _LOADED_WHISPER_NAME,
            "loaded_device": _LOADED_WHISPER_DEVICE,
            "models": models_status,
        },
        "tts": {
            "active_engine": settings["tts_engine"],
            "piper_korean_installed": is_piper_korean_installed(),
            "piper_model_name": PIPER_KO_MODEL_NAME,
            "engines": TTS_ENGINE_CATALOG,
            "presets": VOICE_PRESETS,
        },
    }


def _cli_main() -> int:
    action = sys.argv[1] if len(sys.argv) > 1 else "status"
    raw_in = sys.stdin.buffer.read()
    payload = json.loads(raw_in.decode("utf-8") or "{}") if raw_in else {}
    if action == "status":
        out = get_voice_service_status()
    elif action == "warmup":
        out = warmup_voice_models(
            prepare_stt=bool(payload.get("prepare_stt", True)),
            prepare_piper=bool(payload.get("prepare_piper", False)),
        )
    elif action == "stt_file":
        p = Path(payload["audio_path"])
        out = transcribe_audio_bytes(
            p.read_bytes(),
            filename_ext=p.suffix or ".webm",
            language=payload.get("language"),
            model_override=payload.get("model_size"),
            require_wake_word=bool(payload.get("require_wake_word", False)),
            bypass_wake_once=bool(payload.get("bypass_wake_once", False)),
        )
    elif action == "tts_bytes":
        audio_data, ctype, eng = synthesize_speech_bytes(
            raw_text=str(payload.get("text") or ""),
            agent_id=payload.get("agent_id"),
            voice_preset=payload.get("voice_preset"),
            rate=payload.get("rate"),
            pitch_hz=payload.get("pitch_hz"),
            engine_override=payload.get("engine_override"),
        )
        ext = ".mp3" if ctype == "audio/mpeg" else ".wav"
        VOICE_CACHE_DIR.mkdir(parents=True, exist_ok=True)
        fd, tmp_out = tempfile.mkstemp(prefix="tts_sub_", suffix=ext, dir=str(VOICE_CACHE_DIR))
        os.close(fd)
        Path(tmp_out).write_bytes(audio_data)
        out = {"ok": True, "audio_path": tmp_out, "content_type": ctype, "engine": eng}
    else:
        out = {"ok": False, "error": f"Unknown action: {action}"}
    sys.stdout.buffer.write(json.dumps(out, ensure_ascii=False).encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli_main())
