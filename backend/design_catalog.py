"""
디자인 카탈로그 · 포트폴리오 · 기준 문서 · 에이전시급 디자인 시스템 엔진
- 21종 공식 디자인 테마(.md + 89종 멀티페이지 프리뷰), 아카이브 포트폴리오,
  실제 팀 웹 산출물(deliverables/)의 HTML/CSS Design DNA를 단일 카탈로그로 통합
- WCAG 2.1 sRGB 명도 대비 감사, P1~P12 시그니처 패턴, 4px 간격·모듈러 타이포그래피,
  CSS / Tailwind / W3C DTCG JSON 토큰 내보내기 및 미션 프롬프트 자동 주입 제공
"""
from __future__ import annotations

import html as html_lib
import json
import os
import re
import shutil
import threading
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import quote

from backend.config_paths import (
    DELIVERABLES_DIR,
    DESIGN_CATALOG_CONFIG_FILE,
    DESIGN_CATALOG_DIR,
    ROOT,
)

_CFG_LOCK = threading.Lock()
_DEFAULT_SOURCE_DIR = r"D:\blusterbros\Downloads\my-paly-ground"
_MAX_HTML_READ_BYTES = 153600  # 150 KB
_MIN_DELIVERABLE_HTML_BYTES = 1500

DEFAULT_CATALOG_CONFIG: Dict[str, Any] = {
    "source_dir": _DEFAULT_SOURCE_DIR,
    "selected_theme_id": "soft-app",
    "pinned_theme_ids": ["soft-app", "toss-mobbin-ux", "thehyundaiseoul", "jeju-travel"],
    "auto_inject_design_team": True,
    "auto_inject_core_team": True,
    "last_synced_at": "",
}

_PREVIEW_SUFFIXES: Tuple[Tuple[str, str], ...] = (
    ("main", ""),
    ("category", "-category"),
    ("detail", "-detail"),
    ("company", "-company"),
    ("culture", "-culture"),
    ("editorial", "-editorial"),
    ("compare", "-compare"),
    ("brand", "-brand"),
    ("checkout", "-checkout"),
)

_GUIDE_DOC_SPECS: List[Dict[str, str]] = [
    {"key": "design_md", "label": "공통 디자인 기준 (DESIGN.md)", "rel": "SKILL/DESIGN.md", "icon": "📐"},
    {"key": "playbook", "label": "시안 설계 플레이북 (design-lead-playbook)", "rel": "SKILL/design-lead-playbook/SKILL.md", "icon": "🎯"},
    {"key": "design_review", "label": "자동 검수 · 눈 검수 (ai-design-review)", "rel": "SKILL/ai-design-review/SKILL.md", "icon": "🔍"},
    {"key": "code_artifact", "label": "UI/UX 패턴 · 모션 스펙 (code_artifact.md)", "rel": "SKILL/code_artifact.md", "icon": "🧩"},
    {"key": "ai_checklist", "label": "리서치 · QA 체크리스트 (ai.md)", "rel": "SKILL/ai.md", "icon": "📋"},
]

_GOAL_THEME_HINTS: Tuple[Tuple[Tuple[str, ...], str], ...] = (
    (("토스페이먼츠", "결제위젯", "pg", "tosspayments"), "st-land-tosspayments"),
    (("토스", "toss", "모빈", "mobbin"), "toss-mobbin-ux"),
    (("더현대", "hyundai", "백화점", "전시"), "thehyundaiseoul"),
    (("여기어때", "yeogi"), "kr-mob-yeogi"),
    (("야놀자", "놀", "nol", "인터파크투어", "yanolja"), "kr-mob-yanolja"),
    (("제주", "jeju", "한라산", "성산", "여행 동선"), "jeju-travel"),
    (("wardogs", "워독스", "전술", "슈터", "게임 런칭"), "wardogs"),
    (("업비트", "upbit", "호가창", "가상자산", "암호화폐"), "kr-fin-upbit"),
    (("뱅크샐러드", "banksalad", "마이데이터"), "kr-fin-banksalad"),
    (("핀테크", "자산관리", "뱅킹", "은행", "증권"), "fintech-wealth"),
    (("트레이딩", "터미널", "관제", "모니터링", "로그"), "terminal-lab"),
    (("강남언니", "unni", "피부시술", "성형", "피부과"), "kr-hlth-gangnamunni"),
    (("화해", "hwahae", "전성분"), "kr-hlth-hwahae"),
    (("병원", "클리닉", "의료", "헬스케어", "진료"), "med-clinic"),
    (("럭셔리", "호캉스", "하이엔드", "부티크 호텔"), "luxury-stay"),
    (("scout", "스카우트모터스"), "gl-mob-scout"),
    (("rivian", "리비안"), "gl-mob-rivian"),
    (("모빌리티", "전기차", "차량", "오토모티브"), "ev-mobility"),
    (("모터스포츠", "lando", "레이싱", "f1"), "lando-motorsport"),
    (("peloton", "펠로톤"), "gl-hlth-peloton"),
    (("strava", "스트라바"), "gl-hlth-strava"),
    (("뤼튼", "wrtn"), "kr-saas-wrtn"),
    (("업스테이지", "upstage", "solar"), "kr-saas-upstage"),
    (("고위드", "gowid", "법인카드"), "st-land-fintech-b2b"),
    (("openai", "chatgpt", "sora"), "gl-saas-openai"),
    (("claude", "anthropic", "앤트로픽"), "ai-venture"),
    (("미스트랄", "mistral"), "mistral-ai"),
    (("퍼플렉시티", "perplexity", "검색 답변"), "perplexity-ai"),
    (("네오브루탈", "브루탈", "brutal"), "neo-brutal"),
    (("매거진", "에디토리얼", "잡지", "출판"), "editorial-mag"),
    (("하드웨어", "오팔", "디바이스", "가전"), "opal-hardware"),
    (("이글루", "igloo", "프로스트"), "igloo-glacial"),
    (("simpac", "심팩", "프레스"), "simpac-industrial"),
    (("산업", "제조", "엔지니어링"), "simpac-industrial"),
    (("dfy", "디파이"), "kr-bx-dfy"),
    (("플러스엑스", "plusx", "bx", "브랜드 그리드"), "plusx-bxgrid"),
    (("탬버린즈", "tamburins"), "pdp-beauty-serum"),
    (("리빙", "홈인테리어", "커머스", "쇼핑몰", "unixshop"), "unixshop"),
    (("ai 스타트업", "벤처", "ai-venture"), "ai-venture"),
    (("모바일 앱", "saas", "대시보드", "soft-app"), "soft-app"),
)

_AWARD_THEME_IDS = frozenset({
    "lando-motorsport",
    "igloo-glacial",
    "opal-hardware",
    "plusx-bxgrid",
    "simpac-industrial",
    "toss-mobbin-ux",
    "ai-venture",
    "mistral-ai",
    "perplexity-ai",
})

# P1~P12 시그니처 패턴 카탈로그 (design-lead-playbook + Awwwards/Codrops 문법)
_PATTERN_CATALOG: Dict[str, Dict[str, str]] = {
    "P1": {
        "code": "P1",
        "name": "P1 대형 타이포 + 컷아웃",
        "playbook_title": "거대한 글자와 물체의 깊이",
        "layout_grammar": "풀-블리드 디스플레이 타이포그래피 전경·배경 레이어 교차 및 비대칭 컷아웃",
        "recommended_for": "플래그십 리테일 · 스포츠 · 브랜드 쇼케이스",
    },
    "P2": {
        "code": "P2",
        "name": "P2 수평/매거진 매직 그리드",
        "playbook_title": "에디토리얼 칼럼 및 카탈로그 매직 그리드",
        "layout_grammar": "제호·호수·세리프 지면 비례와 수평 모듈 그리드의 정갈한 리듬",
        "recommended_for": "매거진 · 독립 출판 · 쇼룸 커머스",
    },
    "P3": {
        "code": "P3",
        "name": "P3 벤토 쇼케이스",
        "playbook_title": "아일랜드 벤토 카드 및 모듈러 쇼케이스",
        "layout_grammar": "1px 경계선과 아일랜드 서피스 분리를 통한 고가독성 유틸리티 그리드",
        "recommended_for": "SaaS · 모바일 유틸리티 · 대시보드",
    },
    "P4": {
        "code": "P4",
        "name": "P4 분할 2-컬럼 스크롤",
        "playbook_title": "스티키 지도/뷰어 × 큐레이션 피드 분할 레이아웃",
        "layout_grammar": "좌측 고정 인터랙티브 지도·컨트롤 + 우측 독립 스크롤 피드 2-컬럼 구성",
        "recommended_for": "로컬 여행 · OTA 숙박 · 공간 기반 탐색 앱",
    },
    "P5": {
        "code": "P5",
        "name": "P5 시네마틱 스펙 · 컨피규레이터",
        "playbook_title": "실시간 트림·제원 전환과 히어로 구도",
        "layout_grammar": "원형/히어로 포커스 오브젝트와 하단 즉시 전환 트림·스펙 바",
        "recommended_for": "모빌리티 · EV · 정밀 엔지니어링",
    },
    "P6": {
        "code": "P6",
        "name": "P6 커서/마이크로 인터랙션",
        "playbook_title": "직접 만지는 피드백과 하드 오프셋 반응",
        "layout_grammar": "명확한 테두리·프레스 변위·흐르는 티커 띠 중심의 촉각적 인터랙션",
        "recommended_for": "크리에이티브 스튜디오 · 브랜드 캠페인 · 실험적 웹",
    },
    "P7": {
        "code": "P7",
        "name": "P7 리빌 애퍼처 · 레이어 분해",
        "playbook_title": "구멍으로 엿보기 및 매크로 제품 티어다운",
        "layout_grammar": "중앙 매크로 제품 프레임과 스크롤 연동 구조 분해·스펙 콜아웃",
        "recommended_for": "컨슈머 하드웨어 · 럭셔리 오브제 · 런칭 티저",
    },
    "P8": {
        "code": "P8",
        "name": "P8 실시간 인터랙티브 캔버스",
        "playbook_title": "고밀도 공간/텔레메트리 캔버스 및 좌표 HUD",
        "layout_grammar": "모노스페이스 좌표 HUD와 3D·실시간 데이터 캔버스의 다크 몰입 레이어",
        "recommended_for": "스페이셜 웹 · 관제 터미널 · 실시간 데이터 랩",
    },
    "P9": {
        "code": "P9",
        "name": "P9 인용 포커스 · 탐색 터미널",
        "playbook_title": "근거 인용 배지([1])와 질의응답 집중 스트림",
        "layout_grammar": "단일 컬럼 집중 본문 + 인라인 출처 배지 + 우측/하단 근거 드로어",
        "recommended_for": "AI 리서치 · 검색 에이전트 · 학술 분석",
    },
    "P10": {
        "code": "P10",
        "name": "P10 스크롤 드리븐 내러티브",
        "playbook_title": "풍경·지표 계기판과 장문 논리 흐름",
        "layout_grammar": "신뢰 지표 계기판과 단계별 스크롤 내러티브 섹션의 균형 배치",
        "recommended_for": "프런티어 AI · 핀테크 · 의료 · 리서치 보고서",
    },
    "P11": {
        "code": "P11",
        "name": "P11 에디토리얼 스위스 룰러",
        "playbook_title": "1px 직교 좌표(+) 및 챕터 인덱스 룰러",
        "layout_grammar": "0px 직각 그리드 교차점(+)과 번호 매긴 챕터 룰러의 건축적 비례",
        "recommended_for": "디자인 에이전시 · BX 아카이브 · 비교 분석 보고서",
    },
    "P12": {
        "code": "P12",
        "name": "P12 다크 시네마틱 글래스",
        "playbook_title": "금속 광택·딥 다크 명암 대비 및 절제된 글래스",
        "layout_grammar": "저조도 다크 캔버스 위 고대비 주색 포인트와 얕은 반투명 표면 계층",
        "recommended_for": "하이엔드 산업 · 럭셔리 생추어리 · 전술 게임",
    },
}

_THEME_PATTERN_MAP: Dict[str, str] = {
    "lando-motorsport": "P1",
    "thehyundaiseoul": "P1",
    "editorial-mag": "P2",
    "unixshop": "P2",
    "soft-app": "P3",
    "toss-mobbin-ux": "P3",
    "jeju-travel": "P4",
    "ev-mobility": "P5",
    "neo-brutal": "P6",
    "opal-hardware": "P7",
    "igloo-glacial": "P8",
    "terminal-lab": "P8",
    "perplexity-ai": "P9",
    "ai-venture": "P10",
    "fintech-wealth": "P10",
    "med-clinic": "P10",
    "plusx-bxgrid": "P11",
    "mistral-ai": "P11",
    "simpac-industrial": "P12",
    "luxury-stay": "P12",
    "wardogs": "P12",
    "kr-mob-yanolja": "P3",
    "kr-mob-yeogi": "P3",
    "kr-fin-banksalad": "P3",
    "kr-fin-upbit": "P8",
    "kr-hlth-hwahae": "P9",
    "kr-hlth-gangnamunni": "P3",
    "kr-saas-upstage": "P8",
    "kr-saas-wrtn": "P9",
    "st-land-fintech-b2b": "P10",
    "st-land-tosspayments": "P3",
    "gl-hlth-strava": "P8",
    "gl-hlth-peloton": "P12",
    "gl-mob-rivian": "P5",
    "gl-mob-scout": "P5",
    "gl-saas-openai": "P9",
    "kr-bx-dfy": "P6",
    "pdp-beauty-serum": "P2",
    "pdp-fashion-outer": "P2",
    "pdp-food-gourmet": "P10",
    "pdp-living-furniture": "P5",
    "pdp-tech-audio": "P7",
}

_ARCHIVE_PATTERN_MAP: Dict[str, str] = {
    "jeju-travel": "P4",
    "wardogs": "P12",
}

_CONTAINER_WIDTH_BY_PATTERN: Dict[str, str] = {
    "P1": "1440px",
    "P2": "1200px",
    "P3": "1280px",
    "P4": "1376px",
    "P5": "1440px",
    "P6": "1280px",
    "P7": "1440px",
    "P8": "1440px",
    "P9": "1200px",
    "P10": "1200px",
    "P11": "1440px",
    "P12": "1376px",
}

_COMMON_DONT_RULES: Tuple[str, ...] = (
    "임의 보라-파랑 AI 전형 그라데이션·네온 글로우 및 섹션 제목 이모지 남용 금지",
    "4px 배수 외 임의 여백 및 44×44px 미만 터치·클릭 영역 금지",
    "가짜 후기·허구 통계·Lorem ipsum 더미 문구 및 1440px/390px 가로 overflow 금지",
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _ts_to_utc(ts: float) -> str:
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _encode_url_path(*parts: str) -> str:
    return "/" + "/".join(quote(str(p).strip("/"), safe="") for p in parts if str(p).strip("/"))


# ---------------------------------------------------------------------------
# Color & WCAG 2.1 Contrast Mathematics
# ---------------------------------------------------------------------------

def _normalize_hex(val: Any, default: str = "") -> str:
    s = str(val or "").strip()
    if not s:
        return default
    m_hex = re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})", s)
    if m_hex:
        raw = m_hex.group(1)
        if len(raw) == 3:
            raw = "".join(ch * 2 for ch in raw)
        elif len(raw) == 8:
            raw = raw[:6]
        return f"#{raw.upper()}"
    m_rgb = re.fullmatch(
        r"rgba?\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})(?:\s*,\s*[\d.]+)?\s*\)",
        s,
        re.IGNORECASE,
    )
    if m_rgb:
        r, g, b = (max(0, min(255, int(m_rgb.group(i)))) for i in (1, 2, 3))
        return f"#{r:02X}{g:02X}{b:02X}"
    return default


def _hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    norm = _normalize_hex(hex_color, "#0F172A").lstrip("#")
    return int(norm[0:2], 16), int(norm[2:4], 16), int(norm[4:6], 16)


def _srgb_to_linear(channel: int) -> float:
    s = max(0, min(255, channel)) / 255.0
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def _relative_luminance(hex_color: str) -> float:
    r, g, b = _hex_to_rgb(hex_color)
    return (
        0.2126 * _srgb_to_linear(r)
        + 0.7152 * _srgb_to_linear(g)
        + 0.0722 * _srgb_to_linear(b)
    )


def _contrast_ratio(hex1: str, hex2: str) -> float:
    l1 = _relative_luminance(hex1)
    l2 = _relative_luminance(hex2)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return round((lighter + 0.05) / (darker + 0.05), 2)


def _contrast_status(ratio: float) -> str:
    if ratio >= 7.0:
        return "AAA"
    if ratio >= 4.5:
        return "AA"
    if ratio >= 3.0:
        return "AA Large"
    return "WARN"


def _blend_rgba_to_hex(val: str, bg_hex: str) -> str:
    m = re.fullmatch(
        r"rgba\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*([\d.]+)\s*\)",
        str(val or "").strip(),
        re.IGNORECASE,
    )
    if not m:
        return _normalize_hex(val)
    r, g, b = (max(0, min(255, int(m.group(i)))) for i in (1, 2, 3))
    a = max(0.0, min(1.0, float(m.group(4))))
    br, bg, bb = _hex_to_rgb(bg_hex)
    mr = round(r * a + br * (1.0 - a))
    mg = round(g * a + bg * (1.0 - a))
    mb = round(b * a + bb * (1.0 - a))
    return f"#{mr:02X}{mg:02X}{mb:02X}"


def _adjust_hex_luminance(hex_color: str, target_bg: str, min_ratio: float = 4.5) -> str:
    """Adjusts brightness gently toward white or dark ink when synthesizing complementary mode."""
    norm = _normalize_hex(hex_color, "#2563EB")
    if _contrast_ratio(norm, target_bg) >= min_ratio:
        return norm
    r, g, b = _hex_to_rgb(norm)
    target_lum = _relative_luminance(target_bg)
    toward = (248, 250, 252) if target_lum < 0.25 else (15, 23, 42)
    for step in range(1, 16):
        t = step / 15.0
        nr = round(r + (toward[0] - r) * t)
        ng = round(g + (toward[1] - g) * t)
        nb = round(b + (toward[2] - b) * t)
        cand = f"#{nr:02X}{ng:02X}{nb:02X}"
        if _contrast_ratio(cand, target_bg) >= min_ratio:
            return cand
    return f"#{toward[0]:02X}{toward[1]:02X}{toward[2]:02X}"


def _normalize_palette(raw: Dict[str, Any], is_dark: bool) -> Dict[str, str]:
    defaults = (
        {
            "bg_base": "#0F172A",
            "bg_surface": "#1E293B",
            "bg_subtle": "#1E293B",
            "text_main": "#F8FAFC",
            "text_muted": "#94A3B8",
            "primary": "#3B82F6",
            "accent": "#38BDF8",
            "border": "#334155",
        }
        if is_dark
        else {
            "bg_base": "#FFFFFF",
            "bg_surface": "#F8FAFC",
            "bg_subtle": "#F8FAFC",
            "text_main": "#0F172A",
            "text_muted": "#64748B",
            "primary": "#2563EB",
            "accent": "#1D4ED8",
            "border": "#E2E8F0",
        }
    )
    bg_base = _normalize_hex(raw.get("bg_base"), defaults["bg_base"])
    bg_surface = _normalize_hex(raw.get("bg_surface") or raw.get("bg_subtle"), defaults["bg_surface"])
    bg_subtle = _normalize_hex(raw.get("bg_subtle") or raw.get("bg_surface"), bg_surface)
    text_main = _normalize_hex(raw.get("text_main"), defaults["text_main"])
    text_muted = _normalize_hex(raw.get("text_muted"), defaults["text_muted"])
    primary = _normalize_hex(raw.get("primary"), defaults["primary"])
    accent = _normalize_hex(raw.get("accent"), primary)
    border = _normalize_hex(raw.get("border"), defaults["border"])
    return {
        "bg_base": bg_base,
        "bg_surface": bg_surface,
        "bg_subtle": bg_subtle,
        "text_main": text_main,
        "text_muted": text_muted,
        "primary": primary,
        "accent": accent,
        "border": border,
    }


def _audit_palette(palette: Dict[str, str], prefix: str) -> Dict[str, Any]:
    bg = palette["bg_base"]
    surface = palette["bg_surface"]
    text_main = palette["text_main"]
    text_muted = palette["text_muted"]
    primary = palette["primary"]

    def _pair(fg: str, bg_c: str, threshold: float) -> Dict[str, Any]:
        ratio = _contrast_ratio(fg, bg_c)
        return {
            "fg": fg,
            "bg": bg_c,
            "ratio": ratio,
            "threshold": threshold,
            "pass_aa": ratio >= threshold,
            "pass_aaa": ratio >= (4.5 if threshold < 4.5 else 7.0),
            "status": _contrast_status(ratio),
        }

    text_on_bg = _pair(text_main, bg, 4.5)
    muted_on_bg = _pair(text_muted, bg, 4.5)
    text_on_surface = _pair(text_main, surface, 4.5)
    primary_on_bg = _pair(primary, bg, 3.0)

    white_ratio = _contrast_ratio("#FFFFFF", primary)
    dark_ratio = _contrast_ratio("#0F172A", primary)
    best_color = "#FFFFFF" if white_ratio >= dark_ratio else "#0F172A"
    best_ratio = max(white_ratio, dark_ratio)
    on_primary = {
        "fg": best_color,
        "bg": primary,
        "ratio": best_ratio,
        "white_ratio": white_ratio,
        "dark_ratio": dark_ratio,
        "best_text_color": best_color,
        "threshold": 4.5,
        "pass_aa": best_ratio >= 4.5,
        "pass_aaa": best_ratio >= 7.0,
        "status": _contrast_status(best_ratio),
    }

    pairs = {
        "text_on_bg": text_on_bg,
        "muted_on_bg": muted_on_bg,
        "text_on_surface": text_on_surface,
        "primary_on_bg": primary_on_bg,
        "on_primary": on_primary,
    }
    ratios = [p["ratio"] for p in pairs.values()]
    avg_ratio = round(sum(ratios) / len(ratios), 2)
    pass_count = sum(1 for p in pairs.values() if p["pass_aa"])

    warnings: List[str] = []
    for name, p in pairs.items():
        if not p["pass_aa"]:
            warnings.append(f"{prefix}.{name}: {p['ratio']}:1 < {p['threshold']}:1")

    if (
        text_on_bg["ratio"] >= 7.0
        and text_on_surface["ratio"] >= 7.0
        and muted_on_bg["ratio"] >= 4.5
        and primary_on_bg["ratio"] >= 3.0
        and on_primary["ratio"] >= 4.5
    ):
        grade = "AAA"
    elif pass_count == len(pairs):
        grade = "AA"
    elif text_on_bg["pass_aa"] and text_on_surface["pass_aa"] and on_primary["pass_aa"] and pass_count >= 4:
        grade = "AA"
    else:
        grade = "REVIEW"

    return {
        **pairs,
        "grade": grade,
        "pass_count": pass_count,
        "total_checks": len(pairs),
        "average_ratio": avg_ratio,
        "warnings": warnings,
    }


def _build_wcag_audit(light_pal: Dict[str, str], dark_pal: Dict[str, str], default_mode: str) -> Dict[str, Any]:
    light_res = _audit_palette(light_pal, "light")
    dark_res = _audit_palette(dark_pal, "dark")
    active = dark_res if default_mode == "dark" else light_res
    return {
        "light": light_res,
        "dark": dark_res,
        "active_mode": default_mode,
        "overall_grade": active["grade"],
        "average_ratio": round((light_res["average_ratio"] + dark_res["average_ratio"]) / 2.0, 2),
        "active_average_ratio": active["average_ratio"],
        "warnings": [*active["warnings"]],
    }


# ---------------------------------------------------------------------------
# Config Load / Save
# ---------------------------------------------------------------------------

def load_design_catalog_config() -> Dict[str, Any]:
    with _CFG_LOCK:
        cfg = dict(DEFAULT_CATALOG_CONFIG)
        if DESIGN_CATALOG_CONFIG_FILE.is_file():
            try:
                raw = json.loads(DESIGN_CATALOG_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    for k in DEFAULT_CATALOG_CONFIG:
                        if k in raw and raw[k] is not None:
                            cfg[k] = raw[k]
            except Exception:
                pass
        if not isinstance(cfg.get("pinned_theme_ids"), list):
            cfg["pinned_theme_ids"] = list(DEFAULT_CATALOG_CONFIG["pinned_theme_ids"])
        cfg["auto_inject_design_team"] = bool(cfg.get("auto_inject_design_team", True))
        cfg["auto_inject_core_team"] = bool(cfg.get("auto_inject_core_team", True))
        cfg["selected_theme_id"] = str(cfg.get("selected_theme_id") or "soft-app").strip() or "soft-app"
        return cfg


def save_design_catalog_config(updates: Dict[str, Any]) -> Dict[str, Any]:
    with _CFG_LOCK:
        cfg = dict(DEFAULT_CATALOG_CONFIG)
        if DESIGN_CATALOG_CONFIG_FILE.is_file():
            try:
                raw = json.loads(DESIGN_CATALOG_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    cfg.update({k: v for k, v in raw.items() if k in DEFAULT_CATALOG_CONFIG})
            except Exception:
                pass

        for k in (
            "source_dir",
            "selected_theme_id",
            "pinned_theme_ids",
            "auto_inject_design_team",
            "auto_inject_core_team",
            "last_synced_at",
        ):
            if k in updates and updates[k] is not None:
                cfg[k] = updates[k]

        cfg["source_dir"] = str(cfg.get("source_dir") or _DEFAULT_SOURCE_DIR).strip() or _DEFAULT_SOURCE_DIR
        cfg["selected_theme_id"] = str(cfg.get("selected_theme_id") or "soft-app").strip() or "soft-app"
        cfg["auto_inject_design_team"] = bool(cfg.get("auto_inject_design_team", True))
        cfg["auto_inject_core_team"] = bool(cfg.get("auto_inject_core_team", True))
        if not isinstance(cfg.get("pinned_theme_ids"), list):
            cfg["pinned_theme_ids"] = list(DEFAULT_CATALOG_CONFIG["pinned_theme_ids"])

        DESIGN_CATALOG_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = DESIGN_CATALOG_CONFIG_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, DESIGN_CATALOG_CONFIG_FILE)
        return cfg


# ---------------------------------------------------------------------------
# Agency Design System Enrichment (Type Scale, Spacing, Pattern, Motion, Exports)
# ---------------------------------------------------------------------------

def _detect_mono_font(font_display: str, font_body: str, tid: str) -> str:
    combined = f"{font_display} {font_body} {tid}".lower()
    if "jetbrains mono" in combined:
        return '"JetBrains Mono", ui-monospace, SFMono-Regular, monospace'
    if "ibm plex mono" in combined:
        return '"IBM Plex Mono", ui-monospace, SFMono-Regular, monospace'
    if "space mono" in combined:
        return '"Space Mono", ui-monospace, SFMono-Regular, monospace'
    if tid in ("plusx-bxgrid", "terminal-lab", "perplexity-ai", "igloo-glacial", "simpac-industrial"):
        return '"JetBrains Mono", "Fira Code", ui-monospace, monospace'
    return '"JetBrains Mono", ui-monospace, SFMono-Regular, Consolas, monospace'


def _resolve_signature_pattern(item: Dict[str, Any]) -> Dict[str, str]:
    tid = str(item.get("id") or "")
    entry_kind = str(item.get("entry_kind") or "theme")
    slug = str(item.get("slug") or "").lower()
    if entry_kind == "theme" and tid in _THEME_PATTERN_MAP:
        code = _THEME_PATTERN_MAP[tid]
    elif entry_kind == "archive" and slug in _ARCHIVE_PATTERN_MAP:
        code = _ARCHIVE_PATTERN_MAP[slug]
    else:
        hay = " ".join([
            tid,
            str(item.get("name") or ""),
            str(item.get("tagline") or ""),
            str(item.get("domains") or ""),
        ]).lower()
        if any(k in hay for k in ("지도", "숙박", "여행", "동선", "스테이", "map", "leaflet")):
            code = "P4"
        elif any(k in hay for k in ("비교 보고서", "시안 20종", "전수 조사", "bx", "그리드")):
            code = "P11"
        elif any(k in hay for k in ("주식", "전망", "금융", "시장 동향", "리포트", "보고서")):
            code = "P10"
        elif any(k in hay for k in ("차트", "top 100", "순위", "매거진")):
            code = "P2"
        elif str(item.get("default_mode") or "") == "dark":
            code = "P12"
        else:
            code = "P3"
    return dict(_PATTERN_CATALOG[code])


def _build_motion_spec(item: Dict[str, Any], pattern_code: str) -> Dict[str, Any]:
    raw_ease = str(item.get("_extracted_ease") or "").strip()
    if raw_ease:
        curve = raw_ease
    elif pattern_code in ("P1", "P11", "P12"):
        curve = "cubic-bezier(0.16, 1, 0.3, 1)"
    else:
        curve = "cubic-bezier(0.22, 1, 0.36, 1)"

    if pattern_code in ("P3", "P6", "P11"):
        dur_micro, dur_trans = "120ms", "180ms"
    elif pattern_code in ("P1", "P7", "P12"):
        dur_micro, dur_trans = "150ms", "320ms"
    else:
        dur_micro, dur_trans = "150ms", "260ms"

    return {
        "curve": curve,
        "duration_micro": dur_micro,
        "duration_transition": dur_trans,
        "max_animations": 5,
        "max_duration_ms": 600,
        "reduced_motion": (
            "@media (prefers-reduced-motion: reduce) { "
            "*, *::before, *::after { animation-duration: 0.01ms !important; "
            "transition-duration: 0.01ms !important; scroll-behavior: auto !important; } }"
        ),
        "principle": "단일 시그니처 장치만 움직이고 전경 본문·목차는 정적 가독성을 유지합니다.",
    }


def _build_do_dont_rules(item: Dict[str, Any], wcag: Dict[str, Any], pattern: Dict[str, str]) -> Tuple[List[str], List[str]]:
    active_mode = wcag["active_mode"]
    active_pal = item["dark_palette"] if active_mode == "dark" else item["light_palette"]
    on_pri = wcag[active_mode]["on_primary"]
    do_rules = [
        f"기본 {active_mode.upper()} 캔버스({active_pal['bg_base']}) + 포인트({active_pal['primary']}) 위 텍스트는 {on_pri['best_text_color']}({on_pri['ratio']}:1) 사용",
        f"시그니처 패턴 '{pattern['name']}' 구조를 화면 첫 3초 핵심 장치 1개로 일관 변주",
        f"4px 배수 여백(4~96px), Display '{item['font_display'].split(',')[0].strip('\" ')}', 최소 터치 영역 44×44px 준수",
        "뷰포트당 Primary CTA 버튼 최대 1개 배치 및 prefers-reduced-motion 대응 필수",
    ]
    dont_rules = list(_COMMON_DONT_RULES)
    if wcag["warnings"]:
        dont_rules.append(f"WCAG 대비 주의 구간 방치 금지 ({'; '.join(wcag['warnings'][:2])})")
    else:
        dont_rules.append("카드 모서리·그림자 일괄 남용 및 01/02/03 무의미 번호 붙이기 금지")
    return do_rules, dont_rules


def _compute_agency_score(item: Dict[str, Any], wcag: Dict[str, Any]) -> Dict[str, Any]:
    active = wcag[wcag["active_mode"]]
    avg_r = active["average_ratio"]
    # 1) Contrast (0-25)
    contrast_pts = min(25, round((active["pass_count"] / active["total_checks"]) * 18 + min(7.0, avg_r * 0.65)))
    # 2) Hierarchy (0-25)
    fd = str(item.get("font_display") or "").lower()
    fb = str(item.get("font_body") or "").lower()
    distinct_display = fd and fb and fd.split(",")[0].strip() != fb.split(",")[0].strip()
    has_tagline = len(str(item.get("tagline") or "").strip()) >= 12
    hierarchy_pts = 16 + (5 if distinct_display else 3) + (4 if has_tagline else 1)
    # 3) Craft (0-25)
    entry_kind = item.get("entry_kind")
    if entry_kind == "theme":
        prev_cnt = int(item.get("preview_count") or 0)
        craft_pts = 18 + (5 if prev_cnt >= 5 else (3 if prev_cnt >= 1 else 1)) + (2 if item.get("has_thumb") else 0)
    elif entry_kind == "archive":
        passed = "통과" in str(item.get("status") or "") or "PASS" in str(item.get("review_excerpt") or "")
        craft_pts = 17 + (5 if passed else 2) + (3 if item.get("has_thumb") else 0)
    else:
        has_css_vars = len(item.get("_extracted_css_vars") or {}) >= 4
        size_kb = float(item.get("file_size_kb") or 0)
        craft_pts = 16 + (5 if has_css_vars else 2) + (4 if size_kb >= 20 else 2)
    craft_pts = min(25, craft_pts)
    # 4) Responsive (0-25)
    if entry_kind == "theme":
        responsive_pts = 24 if int(item.get("preview_count") or 0) >= 3 else 22
    elif entry_kind == "archive":
        responsive_pts = 24 if item.get("has_thumb") else 21
    else:
        responsive_pts = 23 if item.get("_has_responsive_css") else 19

    total = max(0, min(100, contrast_pts + hierarchy_pts + craft_pts + responsive_pts))
    if entry_kind == "theme" and (item.get("id") in _AWARD_THEME_IDS or total >= 92):
        grade_label = "AGENCY REFERENCE"
    elif entry_kind in ("theme", "archive"):
        grade_label = "AGENCY REFERENCE" if (entry_kind == "archive" and "통과" in str(item.get("status") or "") and total >= 90) else "STUDIO SYSTEM"
    else:
        grade_label = "LIVE DELIVERABLE"

    return {
        "contrast": contrast_pts,
        "hierarchy": hierarchy_pts,
        "craft": craft_pts,
        "responsive": responsive_pts,
        "total": total,
        "grade_label": grade_label,
    }


def _build_token_exports(
    item: Dict[str, Any],
    type_scale: Dict[str, Any],
    spacing_matrix: Dict[str, Any],
    motion_spec: Dict[str, Any],
) -> Dict[str, str]:
    lp = item["light_palette"]
    dp = item["dark_palette"]
    r_card = item["radius_card"]
    r_btn = item["radius_btn"]
    r_pill = spacing_matrix["radius_pill"]

    css_lines = [
        ":root {",
        f"  --color-bg: {lp['bg_base']};",
        f"  --color-bg-surface: {lp['bg_surface']};",
        f"  --color-bg-subtle: {lp['bg_subtle']};",
        f"  --color-text: {lp['text_main']};",
        f"  --color-text-muted: {lp['text_muted']};",
        f"  --color-border: {lp['border']};",
        f"  --color-primary: {lp['primary']};",
        f"  --color-accent: {lp['accent']};",
        f"  --font-display: {item['font_display']};",
        f"  --font-body: {item['font_body']};",
        f"  --font-mono: {type_scale['mono']['font']};",
        f"  --type-display: {type_scale['display']['size']};",
        f"  --type-h1: {type_scale['h1']['size']};",
        f"  --type-h2: {type_scale['h2']['size']};",
        f"  --type-body: {type_scale['body']['size']};",
        f"  --container-max: {spacing_matrix['container_max']};",
        "  --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px;",
        "  --space-6: 24px; --space-8: 32px; --space-12: 48px; --space-16: 64px; --space-24: 96px;",
        f"  --radius-card: {r_card};",
        f"  --radius-btn: {r_btn};",
        f"  --radius-pill: {r_pill};",
        f"  --ease-agency: {motion_spec['curve']};",
        f"  --duration-micro: {motion_spec['duration_micro']};",
        f"  --duration-transition: {motion_spec['duration_transition']};",
        "}",
        '[data-theme="dark"] {',
        f"  --color-bg: {dp['bg_base']};",
        f"  --color-bg-surface: {dp['bg_surface']};",
        f"  --color-bg-subtle: {dp['bg_subtle']};",
        f"  --color-text: {dp['text_main']};",
        f"  --color-text-muted: {dp['text_muted']};",
        f"  --color-border: {dp['border']};",
        f"  --color-primary: {dp['primary']};",
        f"  --color-accent: {dp['accent']};",
        "}",
        motion_spec["reduced_motion"],
    ]
    css_str = "\n".join(css_lines)

    tw_obj = {
        "darkMode": "class",
        "theme": {
            "extend": {
                "colors": {
                    "surface": {
                        "base": "var(--color-bg)",
                        "card": "var(--color-bg-surface)",
                        "subtle": "var(--color-bg-subtle)",
                    },
                    "ink": {
                        "DEFAULT": "var(--color-text)",
                        "muted": "var(--color-text-muted)",
                    },
                    "brand": {
                        "primary": "var(--color-primary)",
                        "accent": "var(--color-accent)",
                    },
                    "line": "var(--color-border)",
                },
                "fontFamily": {
                    "display": [p.strip().strip('"').strip("'") for p in item["font_display"].split(",") if p.strip()],
                    "sans": [p.strip().strip('"').strip("'") for p in item["font_body"].split(",") if p.strip()],
                    "mono": [p.strip().strip('"').strip("'") for p in type_scale["mono"]["font"].split(",") if p.strip()],
                },
                "borderRadius": {
                    "card": r_card,
                    "btn": r_btn,
                    "pill": r_pill,
                },
                "maxWidth": {
                    "container": spacing_matrix["container_max"],
                },
                "transitionTimingFunction": {
                    "agency": motion_spec["curve"],
                },
            }
        },
    }
    tailwind_str = "module.exports = " + json.dumps(tw_obj, ensure_ascii=False, indent=2) + ";"

    dtcg_obj = {
        "$schema": "https://tr.designtokens.org/format/",
        "$metadata": {
            "id": item.get("id"),
            "name": item.get("name"),
            "entryKind": item.get("entry_kind"),
            "defaultMode": item.get("default_mode"),
        },
        "color": {
            "light": {k: {"$type": "color", "$value": v} for k, v in lp.items()},
            "dark": {k: {"$type": "color", "$value": v} for k, v in dp.items()},
        },
        "typography": {
            "fontDisplay": {"$type": "fontFamily", "$value": item["font_display"]},
            "fontBody": {"$type": "fontFamily", "$value": item["font_body"]},
            "fontMono": {"$type": "fontFamily", "$value": type_scale["mono"]["font"]},
            "scale": {
                k: {"$type": "dimension", "$value": v["size"]}
                for k, v in type_scale.items()
            },
        },
        "spacing": {
            f"space-{v}": {"$type": "dimension", "$value": f"{v}px"}
            for v in spacing_matrix["scale"]
        },
        "radius": {
            "card": {"$type": "dimension", "$value": r_card},
            "btn": {"$type": "dimension", "$value": r_btn},
            "pill": {"$type": "dimension", "$value": r_pill},
        },
        "motion": {
            "curve": {"$type": "cubicBezier", "$value": motion_spec["curve"]},
            "durationMicro": {"$type": "duration", "$value": motion_spec["duration_micro"]},
            "durationTransition": {"$type": "duration", "$value": motion_spec["duration_transition"]},
        },
    }
    dtcg_json = json.dumps(dtcg_obj, ensure_ascii=False, indent=2)

    return {
        "css": css_str,
        "tailwind": tailwind_str,
        "dtcg_json": dtcg_json,
    }


def _enrich_agency_metadata(item: Dict[str, Any]) -> Dict[str, Any]:
    """Enriches any theme, archive, or deliverable entry with agency-grade design tokens & audits."""
    default_mode = str(item.get("default_mode") or "light").lower().strip()
    if default_mode not in ("light", "dark"):
        default_mode = "light"

    light_pal = _normalize_palette(item.get("light_palette") or {}, is_dark=False)
    dark_pal = _normalize_palette(item.get("dark_palette") or {}, is_dark=True)
    item["light_palette"] = light_pal
    item["dark_palette"] = dark_pal
    item["default_mode"] = default_mode
    item["modeLabel"] = "다크 기본" if default_mode == "dark" else "라이트 기본"

    font_display = str(item.get("font_display") or "Pretendard, -apple-system, sans-serif").strip()
    font_body = str(item.get("font_body") or "Pretendard, -apple-system, sans-serif").strip()
    item["font_display"] = font_display
    item["font_body"] = font_body
    item["radius_card"] = str(item.get("radius_card") or "16px").strip()
    item["radius_btn"] = str(item.get("radius_btn") or "10px").strip()

    wcag_audit = _build_wcag_audit(light_pal, dark_pal, default_mode)
    pattern = _resolve_signature_pattern(item)
    motion_spec = _build_motion_spec(item, pattern["code"])
    font_mono = _detect_mono_font(font_display, font_body, str(item.get("id") or ""))
    is_serif_display = any(k in font_display.lower() for k in ("serif", "garamond", "playfair", "newsreader", "myeongjo"))

    type_scale = {
        "display": {
            "size": "clamp(2.25rem, 4.2vw, 3.75rem)",
            "weight": 700 if is_serif_display else 800,
            "line_height": 1.08,
            "letter_spacing": "-0.03em",
            "font": font_display,
        },
        "h1": {
            "size": "clamp(1.75rem, 2.8vw, 2.5rem)",
            "weight": 700,
            "line_height": 1.15,
            "letter_spacing": "-0.025em",
            "font": font_display,
        },
        "h2": {
            "size": "1.5rem",
            "weight": 700,
            "line_height": 1.25,
            "letter_spacing": "-0.02em",
            "font": font_display,
        },
        "h3": {
            "size": "1.125rem",
            "weight": 600,
            "line_height": 1.35,
            "letter_spacing": "-0.015em",
            "font": font_body,
        },
        "body": {
            "size": "1rem",
            "weight": 400,
            "line_height": 1.65,
            "letter_spacing": "-0.01em",
            "font": font_body,
        },
        "caption": {
            "size": "0.8125rem",
            "weight": 500,
            "line_height": 1.45,
            "letter_spacing": "0em",
            "font": font_body,
        },
        "mono": {
            "size": "0.8125rem",
            "weight": 500,
            "line_height": 1.5,
            "letter_spacing": "0.02em",
            "font": font_mono,
            "tabular_nums": True,
        },
    }

    r_card_num = re.match(r"^0(?:px|rem|em)?$", item["radius_card"].strip().lower())
    spacing_matrix = {
        "unit": "4px",
        "scale": [4, 8, 12, 16, 24, 32, 48, 64, 96],
        "scale_tokens": {
            "xs": "4px",
            "sm": "8px",
            "md": "12px",
            "base": "16px",
            "lg": "24px",
            "xl": "32px",
            "2xl": "48px",
            "3xl": "64px",
            "4xl": "96px",
        },
        "container_max": _CONTAINER_WIDTH_BY_PATTERN.get(pattern["code"], "1280px"),
        "touch_target_min": "44px",
        "radius_card": item["radius_card"],
        "radius_btn": item["radius_btn"],
        "radius_pill": "0px" if (r_card_num and item.get("id") in ("plusx-bxgrid", "mistral-ai", "editorial-mag")) else "9999px",
    }

    do_rules, dont_rules = _build_do_dont_rules(item, wcag_audit, pattern)
    agency_score = _compute_agency_score(item, wcag_audit)
    token_exports = _build_token_exports(item, type_scale, spacing_matrix, motion_spec)

    enriched = dict(item)
    # Remove internal scratch flags before exposing payload
    for private_key in ("_extracted_ease", "_extracted_css_vars", "_has_responsive_css"):
        enriched.pop(private_key, None)

    enriched.update(
        {
            "css_tokens": item.get("css_tokens") or token_exports["css"],
            "wcag_audit": wcag_audit,
            "type_scale": type_scale,
            "spacing_matrix": spacing_matrix,
            "signature_pattern": pattern,
            "motion_spec": motion_spec,
            "do_rules": do_rules,
            "dont_rules": dont_rules,
            "agency_score": agency_score,
            "token_exports": token_exports,
        }
    )
    return enriched


# ---------------------------------------------------------------------------
# 21 Official Themes Scanner
# ---------------------------------------------------------------------------

def _parse_yaml_frontmatter(text: str) -> Tuple[Dict[str, Any], str]:
    fm: Dict[str, Any] = {}
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return fm, text.strip()

    end_idx = 0
    for idx, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            end_idx = idx + 1
            break
    if not end_idx:
        return fm, text.strip()

    yaml_blob = "\n".join(lines[1 : end_idx - 1])
    body = "\n".join(lines[end_idx:]).strip()
    try:
        import yaml  # type: ignore
        parsed = yaml.safe_load(yaml_blob)
        if isinstance(parsed, dict):
            return parsed, body
    except Exception:
        pass

    cur_list: Optional[str] = None
    for line in lines[1 : end_idx - 1]:
        s = line.strip()
        if cur_list and s.startswith("- "):
            fm[cur_list].append(s[2:].strip().strip("'\""))
            continue
        cur_list = None
        if ":" in line:
            k, v = line.split(":", 1)
            k, v = k.strip(), v.strip()
            if not v:
                fm[k] = []
                cur_list = k
            else:
                if (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")):
                    v = v[1:-1].replace('\\"', '"')
                elif " #" in v:
                    v = v.split(" #", 1)[0].strip()
                fm[k] = v
    return fm, body


def _pick_nested_hex(colors_map: Dict[str, Any], keys: Tuple[str, ...], bg_ref: str = "#FFFFFF") -> str:
    if not isinstance(colors_map, dict):
        return ""
    lower_map = {str(k).lower(): str(v).strip() for k, v in colors_map.items() if v is not None}
    for k in keys:
        raw = lower_map.get(k.lower(), "")
        if not raw:
            continue
        if raw.lower().startswith(("rgba(", "rgb(")):
            hx = _blend_rgba_to_hex(raw, bg_ref)
            if hx:
                return hx
        hx = _normalize_hex(raw)
        if hx:
            return hx
    return ""


def _resolve_nested_design_fields(fm: Dict[str, Any], body: str) -> Dict[str, Any]:
    """Resolves flat OR awesome-design-md nested YAML (colors/typography/rounded) without altering original brand hex values."""
    colors_map = fm.get("colors") if isinstance(fm.get("colors"), dict) else {}
    typo_map = fm.get("typography") if isinstance(fm.get("typography"), dict) else {}
    rounded_map = fm.get("rounded") if isinstance(fm.get("rounded"), dict) else {}

    canvas_main = _pick_nested_hex(colors_map, ("canvas", "surface", "canvas-light", "bg_base"))
    canvas_is_dark = bool(canvas_main and _relative_luminance(canvas_main) < 0.25)

    # Light palette resolution (exact original tokens preferred, no forced distortion)
    l_bg = (
        _normalize_hex(fm.get("light_bg_base"))
        or _pick_nested_hex(colors_map, ("canvas-light",))
        or (canvas_main if (canvas_main and not canvas_is_dark) else "")
        or _pick_nested_hex(colors_map, ("inverse-canvas", "surface-card"))
        or "#FFFFFF"
    )
    l_sub = (
        _normalize_hex(fm.get("light_bg_subtle"))
        or _pick_nested_hex(colors_map, ("canvas-parchment", "surface-soft", "canvas-soft", "canvas-cream", "surface-pearl", "surface-grey", "surface-tint", "surface-card", "inverse-surface-1"), l_bg)
        or "#F5F5F7"
    )
    l_txt = (
        _normalize_hex(fm.get("light_text_main"))
        or ("" if canvas_is_dark else _pick_nested_hex(colors_map, ("ink", "body-strong", "on-light", "inverse-ink"), l_bg))
        or _pick_nested_hex(colors_map, ("on-light", "inverse-ink"), l_bg)
        or "#111111"
    )
    l_mut = (
        _normalize_hex(fm.get("light_text_muted"))
        or _pick_nested_hex(colors_map, ("mute", "muted", "ink-mute", "ink-muted-48", "ash", "body", "charcoal", "ink-secondary"), l_bg)
        or "#555555"
    )
    l_brd = (
        _normalize_hex(fm.get("light_border"))
        or _pick_nested_hex(colors_map, ("hairline-light", "hairline", "hairline-soft", "divider-soft"), l_bg)
        or "#E2E2E7"
    )
    l_pri = (
        _normalize_hex(fm.get("light_primary"))
        or _pick_nested_hex(colors_map, ("primary", "accent", "link"), l_bg)
        or "#111111"
    )
    l_acc = (
        _normalize_hex(fm.get("light_accent"))
        or _pick_nested_hex(colors_map, ("accent-teal", "accent-orange", "accent-blue", "info", "link"), l_bg)
        or l_pri
    )

    # Dark palette resolution
    d_bg = (
        _normalize_hex(fm.get("dark_bg_base"))
        or _pick_nested_hex(colors_map, ("canvas-dark", "canvas-night", "night", "surface-dark", "surface-black", "ink-band"))
        or (canvas_main if canvas_is_dark else "")
        or "#0A0A0C"
    )
    d_sub = (
        _normalize_hex(fm.get("dark_bg_subtle"))
        or _pick_nested_hex(colors_map, ("surface-elevated", "surface-1", "surface-dark-elevated", "night-raised", "surface-elevated-dark", "canvas-night-soft", "surface-tile-1", "black-elevated"), d_bg)
        or "#16181A"
    )
    d_txt = (
        _normalize_hex(fm.get("dark_text_main"))
        or _pick_nested_hex(colors_map, ("on-dark", "body-on-dark"), d_bg)
        or (_pick_nested_hex(colors_map, ("ink",), d_bg) if canvas_is_dark else "")
        or "#FFFFFF"
    )
    d_mut = (
        _normalize_hex(fm.get("dark_text_muted"))
        or _pick_nested_hex(colors_map, ("on-dark-mute", "on-dark-soft", "ink-subtle", "ink-muted", "body-muted", "fog", "mute"), d_bg)
        or "#A1A1AA"
    )
    d_brd = (
        _normalize_hex(fm.get("dark_border"))
        or _pick_nested_hex(colors_map, ("hairline-dark", "hairline-strong", "hairline"), d_bg)
        or "#27272A"
    )
    d_pri = (
        _normalize_hex(fm.get("dark_primary"))
        or _pick_nested_hex(colors_map, ("primary-on-dark", "primary-bright", "primary-hover", "primary"), d_bg)
        or l_pri
    )
    d_acc = (
        _normalize_hex(fm.get("dark_accent"))
        or _pick_nested_hex(colors_map, ("accent-blue", "accent-teal", "accent-orange", "accent"), d_bg)
        or d_pri
    )

    # Default mode
    def_mode = str(fm.get("default_mode") or "").lower().strip()
    if def_mode not in ("light", "dark"):
        def_mode = "dark" if canvas_is_dark or ("canvas-dark" in colors_map and "canvas-light" not in colors_map) else "light"

    # Typography
    font_display = str(fm.get("font_display") or "").strip()
    font_body = str(fm.get("font_body") or "").strip()
    if not font_display and typo_map:
        for k in ("display-xxl", "display-xl", "hero-display", "display-mega", "display-campaign", "display", "heading-1", "h1"):
            blk = typo_map.get(k)
            if isinstance(blk, dict) and blk.get("fontFamily"):
                font_display = str(blk["fontFamily"]).strip()
                break
    if not font_body and typo_map:
        for k in ("body-md", "body-lg", "body", "body-sm", "ui"):
            blk = typo_map.get(k)
            if isinstance(blk, dict) and blk.get("fontFamily"):
                font_body = str(blk["fontFamily"]).strip()
                break

    # Radius
    radius_card = str(fm.get("radius_card") or "").strip()
    radius_btn = str(fm.get("radius_btn") or "").strip()
    if not radius_card and rounded_map:
        for k in ("lg", "md", "card", "sm", "none"):
            if rounded_map.get(k) is not None:
                radius_card = str(rounded_map[k]).strip()
                break
    if not radius_btn and rounded_map:
        for k in ("full", "sm", "md", "btn", "pill"):
            if rounded_map.get(k) is not None:
                radius_btn = str(rounded_map[k]).strip()
                break

    # Tagline / Name fallback from awesome-design-md header or Overview
    desc = str(fm.get("tagline") or fm.get("description") or "").strip()
    if len(desc) > 165:
        desc = desc[:162].rstrip() + "…"

    return {
        "default_mode": def_mode,
        "tagline": desc,
        "font_display": font_display or "Pretendard, -apple-system, sans-serif",
        "font_body": font_body or "Pretendard, -apple-system, sans-serif",
        "radius_card": radius_card or "12px",
        "radius_btn": radius_btn or "8px",
        "light_palette": {
            "bg_base": l_bg,
            "bg_surface": l_sub,
            "bg_subtle": l_sub,
            "text_main": l_txt,
            "text_muted": l_mut,
            "border": l_brd,
            "primary": l_pri,
            "accent": l_acc,
        },
        "dark_palette": {
            "bg_base": d_bg,
            "bg_surface": d_sub,
            "bg_subtle": d_sub,
            "text_main": d_txt,
            "text_muted": d_mut,
            "border": d_brd,
            "primary": d_pri,
            "accent": d_acc,
        },
    }


def _classify_domain_group(tid: str, domain_str: str, industry_group: str = "") -> str:
    ig = str(industry_group or "").strip().lower()
    if ig == "fintech":
        return "finance"
    if ig in ("commerce", "commerce_detail"):
        return "retail"
    if ig in ("ai_saas", "startup_landing"):
        return "award"
    if ig == "mobility_travel":
        if any(k in domain_str for k in ("여행", "스테이", "호텔", "리조트", "항공", "숙박")):
            return "hospitality"
        return "mobility"
    if ig == "healthcare_lifestyle":
        if any(k in domain_str for k in ("의료", "진료", "헬스케어", "성분")):
            return "medical"
        return "editorial"
    if tid in _AWARD_THEME_IDS:
        return "award"
    if tid in ("thehyundaiseoul", "unixshop"):
        return "retail"
    if tid in ("jeju-travel", "luxury-stay"):
        return "hospitality"
    if tid in ("fintech-wealth", "terminal-lab"):
        return "finance"
    if tid == "med-clinic":
        return "medical"
    if tid in ("ev-mobility", "soft-app"):
        return "mobility"
    if tid in ("editorial-mag", "neo-brutal"):
        return "editorial"
    if tid == "wardogs":
        return "game"
    if any(k in domain_str for k in ("백화점", "커머스", "공식몰", "리테일", "상세페이지", "pdp", "전통시장", "상권", "상점가")):
        return "retail"
    if any(k in domain_str for k in ("게임", "이스포츠", "fps", "차트", "엔터테인먼트", "걸그룹", "아이돌", "음원")):
        return "game"
    if any(k in domain_str for k in ("매거진", "출판", "아티스트", "에이전시", "인테리어")):
        return "editorial"
    if any(k in domain_str for k in ("여행", "리조트", "호텔", "다이닝", "숙박", "ota", "스테이", "항공")):
        return "hospitality"
    if any(k in domain_str for k in ("금융", "뱅킹", "자산관리", "관제", "트레이딩", "주식", "코스피", "핀테크")):
        return "finance"
    if any(k in domain_str for k in ("병원", "헬스케어", "클리닉", "의료", "웰니스", "진료")):
        return "medical"
    if any(k in domain_str for k in ("브라우저", "리서치", "ai", "벤치마크", "비교", "saas", "랜딩", "테크")):
        return "award"
    return "mobility"


_DEFAULT_ARCHETYPE_INDUSTRY: Dict[str, str] = {
    "fintech-wealth": "fintech",
    "terminal-lab": "fintech",
    "unixshop": "commerce",
    "soft-app": "ai_saas",
    "ev-mobility": "mobility_travel",
    "jeju-travel": "mobility_travel",
    "luxury-stay": "mobility_travel",
    "lando-motorsport": "mobility_travel",
    "med-clinic": "healthcare_lifestyle",
    "editorial-mag": "healthcare_lifestyle",
    "neo-brutal": "healthcare_lifestyle",
    "simpac-industrial": "healthcare_lifestyle",
    "igloo-glacial": "ai_saas",
    "wardogs": "game",
}


def _build_theme_css_tokens(resolved: Dict[str, Any]) -> str:
    lp = resolved["light_palette"]
    dp = resolved["dark_palette"]
    return "\n".join(
        [
            ":root {",
            f"  --color-bg: {lp['bg_base']};",
            f"  --color-bg-subtle: {lp['bg_subtle']};",
            f"  --color-text: {lp['text_main']};",
            f"  --color-text-muted: {lp['text_muted']};",
            f"  --color-border: {lp['border']};",
            f"  --color-primary: {lp['primary']};",
            f"  --font-display: {resolved['font_display']};",
            f"  --font-body: {resolved['font_body']};",
            f"  --radius-card: {resolved['radius_card']};",
            f"  --radius-btn: {resolved['radius_btn']};",
            "}",
            "@media (prefers-color-scheme: dark) {",
            "  :root {",
            f"    --color-bg: {dp['bg_base']};",
            f"    --color-bg-subtle: {dp['bg_subtle']};",
            f"    --color-text: {dp['text_main']};",
            f"    --color-text-muted: {dp['text_muted']};",
            f"    --color-border: {dp['border']};",
            f"    --color-primary: {dp['primary']};",
            "  }",
            "}",
        ]
    )


def scan_design_themes() -> List[Dict[str, Any]]:
    themes_dir = DESIGN_CATALOG_DIR / "SKILL" / "themes"
    if not themes_dir.is_dir():
        return []
    thumbs_dir = themes_dir / "thumbs"
    previews_dir = themes_dir / "previews"
    cfg = load_design_catalog_config()
    pinned_set = set(cfg.get("pinned_theme_ids") or [])
    items: List[Dict[str, Any]] = []

    for md_path in sorted(themes_dir.glob("*.md"), key=lambda p: p.name.lower()):
        if md_path.name.startswith("_"):
            continue
        raw_txt = md_path.read_text(encoding="utf-8", errors="replace")
        fm, body = _parse_yaml_frontmatter(raw_txt)
        resolved = _resolve_nested_design_fields(fm, body)
        tid = str(fm.get("id") or md_path.stem).strip()
        domains_raw = fm.get("domains") or []
        domain_list = [str(x) for x in (domains_raw if isinstance(domains_raw, list) else [domains_raw]) if x]
        tags_raw = fm.get("tags") or []
        tag_list = [str(x) for x in (tags_raw if isinstance(tags_raw, list) else [tags_raw]) if x]
        domain_str = " · ".join(domain_list[:4])
        catalog_track = str(fm.get("catalog_track") or "archetype").strip().lower()
        region = str(fm.get("region") or ("kr" if tid in ("jeju-travel", "unixshop", "soft-app") else "global")).strip().lower()
        page_type = str(fm.get("page_type") or "system-theme").strip().lower()
        industry_group = str(fm.get("industry_group") or _DEFAULT_ARCHETYPE_INDUSTRY.get(tid, "ai_saas")).strip().lower()
        benchmark_brand = str(fm.get("benchmark_brand") or "").strip()
        benchmark_platform = str(fm.get("benchmark_platform") or "").strip()
        benchmark_rank_note = str(fm.get("benchmark_rank_note") or "").strip()
        domain_group = _classify_domain_group(tid, domain_str, industry_group)

        thumb_file = thumbs_dir / f"{tid}.png"
        thumb_url = f"/design-catalog/SKILL/themes/thumbs/{tid}.png" if thumb_file.is_file() else ""

        previews: Dict[str, str] = {}
        for p_key, suffix in _PREVIEW_SUFFIXES:
            fname = f"{tid}{suffix}.html"
            if (previews_dir / fname).is_file():
                previews[p_key] = f"/design-catalog/SKILL/themes/previews/{fname}"

        light_palette = resolved["light_palette"]
        dark_palette = resolved["dark_palette"]
        def_mode = resolved["default_mode"]
        st = md_path.stat()
        base_item: Dict[str, Any] = {
            "id": tid,
            "slug": tid,
            "name": str(fm.get("name") or tid),
            "title": str(fm.get("name") or tid),
            "tagline": resolved["tagline"],
            "entry_kind": "theme",
            "source_type": "theme",
            "category_label": "공식 벤치마크 테마" if catalog_track == "benchmark" else "공식 디자인 테마",
            "catalog_track": catalog_track,
            "region": region,
            "page_type": page_type,
            "industry_group": industry_group,
            "benchmark_brand": benchmark_brand,
            "benchmark_platform": benchmark_platform,
            "benchmark_rank_note": benchmark_rank_note,
            "domains": domain_str,
            "domainList": domain_list,
            "domainGroup": domain_group,
            "tags": tag_list,
            "default_mode": def_mode,
            "modeLabel": "다크 기본" if def_mode == "dark" else "라이트 기본",
            "font_display": resolved["font_display"],
            "font_body": resolved["font_body"],
            "radius_card": resolved["radius_card"],
            "radius_btn": resolved["radius_btn"],
            "border_width": str(fm.get("border_width") or "1px"),
            "shadow_card": str(fm.get("shadow_card") or "none"),
            "light_palette": light_palette,
            "dark_palette": dark_palette,
            "css_tokens": _build_theme_css_tokens(resolved),
            "thumb": thumb_url,
            "thumb_url": thumb_url,
            "has_thumb": bool(thumb_url),
            "preview_url": previews.get("main", ""),
            "previews": previews,
            "preview_count": len(previews),
            "pinned": tid in pinned_set,
            "file_size_kb": round(st.st_size / 1024.0, 1),
            "updated_at": _ts_to_utc(st.st_mtime),
            "created_at": _ts_to_utc(st.st_ctime),
            "md_path": f"design-catalog/SKILL/themes/{md_path.name}",
        }
        items.append(_enrich_agency_metadata(base_item))
    return items


# ---------------------------------------------------------------------------
# HTML/CSS Design DNA Extractor & Portfolio/Deliverable Scanner
# ---------------------------------------------------------------------------

def _strip_html(text: str) -> str:
    cleaned = re.sub(r"<[^>]+>", " ", text or "")
    cleaned = html_lib.unescape(cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def _extract_first_title(md_path: Path, fallback: str) -> str:
    try:
        for ln in md_path.read_text(encoding="utf-8", errors="replace").splitlines():
            s = ln.strip()
            if s.startswith("# "):
                return re.sub(r"^\[(?:확실|추정|불확실|모름)\]\s*", "", s[2:].strip()).strip()
    except Exception:
        pass
    return fallback


def _extract_md_excerpt(md_path: Path, max_chars: int = 240) -> str:
    if not md_path.is_file():
        return ""
    try:
        lines = md_path.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return ""
    kept: List[str] = []
    for ln in lines:
        s = ln.strip()
        if not s or s.startswith("#") or s == "---":
            continue
        s = re.sub(r"^[-*]\s*\*\*[^*]+\*\*\s*:\s*", "", s)
        s = s.lstrip("-* ").strip()
        if s:
            kept.append(s)
        if sum(len(x) for x in kept) >= max_chars:
            break
    joined = " · ".join(kept)
    return (joined[: max_chars - 1].rstrip() + "…") if len(joined) > max_chars else joined


def _read_bounded_text(path: Path, limit_bytes: int = _MAX_HTML_READ_BYTES) -> str:
    try:
        with path.open("rb") as fh:
            return fh.read(limit_bytes).decode("utf-8", errors="replace")
    except Exception:
        return ""


def _parse_css_blocks(css_text: str) -> Tuple[Dict[str, str], Dict[str, str]]:
    """Extracts base (:root / global) and dark-theme CSS custom properties."""
    clean_css = re.sub(r"/\*.*?\*/", " ", css_text, flags=re.DOTALL)
    base_vars: Dict[str, str] = {}
    dark_vars: Dict[str, str] = {}

    # Capture dark selector blocks first so we don't confuse dark tokens with :root light tokens
    dark_spans: List[Tuple[int, int]] = []
    for m in re.finditer(
        r'(?:(?:html|body|\*)\s*)?(?:\[data-theme\s*=\s*["\']dark["\']\]|\.dark\b)[^{]*\{([^{}]+)\}',
        clean_css,
        re.IGNORECASE,
    ):
        dark_spans.append(m.span())
        for k, v in re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;}\n]+)", m.group(1)):
            dark_vars[k.strip().lower()] = v.strip()

    for m in re.finditer(
        r"@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)\s*\{((?:[^{}]*\{[^{}]*\})+[^{}]*)\}",
        clean_css,
        re.IGNORECASE,
    ):
        dark_spans.append(m.span())
        for k, v in re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;}\n]+)", m.group(1)):
            dark_vars[k.strip().lower()] = v.strip()

    # Remaining CSS outside explicit dark blocks -> base_vars
    masked = list(clean_css)
    for start, end in dark_spans:
        for i in range(start, min(end, len(masked))):
            masked[i] = " "
    base_css = "".join(masked)
    for k, v in re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;}\n]+)", base_css):
        base_vars.setdefault(k.strip().lower(), v.strip())

    return base_vars, dark_vars


def _resolve_var_ref(val: str, var_map: Dict[str, str]) -> str:
    s = str(val or "").strip()
    for _ in range(3):
        m = re.match(r"var\(\s*(--[a-zA-Z0-9_-]+)(?:\s*,\s*([^)]+))?\s*\)", s, re.IGNORECASE)
        if not m:
            break
        ref = m.group(1).lower()
        s = var_map.get(ref) or (m.group(2).strip() if m.group(2) else "")
    return s


def _pick_var_color(var_map: Dict[str, str], candidates: Tuple[str, ...], bg_ref: str = "#FFFFFF") -> str:
    for key in candidates:
        if key in var_map:
            raw = _resolve_var_ref(var_map[key], var_map)
            hx = _blend_rgba_to_hex(raw, bg_ref) if raw.lower().startswith("rgba(") else _normalize_hex(raw)
            if hx:
                return hx
    return ""


def _pick_rule_prop(css_text: str, selector_pat: str, prop_pat: str, var_map: Dict[str, str], bg_ref: str = "#FFFFFF") -> str:
    for m in re.finditer(rf"(?:^|[}}\s]){selector_pat}\s*\{{([^}}]+)\}}", css_text, re.IGNORECASE | re.MULTILINE):
        body = m.group(1)
        pm = re.search(rf"(?:^|;)\s*(?:{prop_pat})\s*:\s*([^;\n}}]+)", body, re.IGNORECASE)
        if pm:
            val = _resolve_var_ref(pm.group(1).strip(), var_map)
            if "color" in prop_pat or "background" in prop_pat:
                hx = _blend_rgba_to_hex(val, bg_ref) if val.lower().startswith("rgba(") else _normalize_hex(val)
                if hx:
                    return hx
                # Support `background: #fff ...` or `border: 1px solid #cbd5e1`
                hm = re.search(r"#[0-9a-fA-F]{3,8}\b", val)
                if hm:
                    return _normalize_hex(hm.group(0))
            else:
                return val
    return ""


def _synthesize_complementary_palette(src: Dict[str, str], target_is_dark: bool) -> Dict[str, str]:
    """Synthesizes a balanced dark or light palette preserving primary/accent hue."""
    if target_is_dark:
        r, g, b = _hex_to_rgb(src["bg_base"])
        warm = (r - b) >= 6
        bg_base = "#141210" if warm else "#0B1120"
        bg_surface = "#1F1B17" if warm else "#161E2E"
        text_main = "#F7F4EE" if warm else "#F8FAFC"
        text_muted = "#B8AFA4" if warm else "#94A3B8"
        border = "#3A332C" if warm else "#334155"
        primary = _adjust_hex_luminance(src["primary"], bg_base, 4.5)
        accent = _adjust_hex_luminance(src["accent"], bg_base, 4.5)
    else:
        bg_base = "#FFFFFF"
        bg_surface = "#F8FAFC"
        text_main = "#0F172A"
        text_muted = "#475569"
        border = "#E2E8F0"
        primary = _adjust_hex_luminance(src["primary"], bg_base, 3.2)
        accent = _adjust_hex_luminance(src["accent"], bg_base, 3.2)

    return {
        "bg_base": bg_base,
        "bg_surface": bg_surface,
        "bg_subtle": bg_surface,
        "text_main": text_main,
        "text_muted": text_muted,
        "primary": primary,
        "accent": accent,
        "border": border,
    }


def _infer_domains_and_tags(title: str, tagline: str, slug: str, css_links: List[str], brief_txt: str) -> Tuple[List[str], List[str]]:
    hay = f"{title} {tagline} {slug} {' '.join(css_links)} {brief_txt[:600]}".lower()
    domains: List[str] = []
    tags: List[str] = []

    if any(k in hay for k in ("여행", "숙박", "야놀자", "스테이", "제주", "오름", "숙소")):
        domains.extend(["여행 · OTA", "로컬 큐레이션"])
        tags.extend(["travel", "ota"])
    if any(k in hay for k in ("전통시장", "상점가", "상권", "중랑구")):
        domains.extend(["로컬 상권 리서치", "전통시장"])
        tags.extend(["local-data", "research"])
    if "leaflet" in hay or any(k in hay for k in ("지도", "동선", "마커", "권역")):
        domains.append("인터랙티브 지도")
        tags.append("interactive-map")
    if any(k in hay for k in ("주식", "코스피", "코스닥", "전망", "증권", "금통위")):
        domains.extend(["금융 · 시장 분석", "데이터 리포트"])
        tags.extend(["finance", "market-report"])
    if any(k in hay for k in ("브라우저", "비교 보고서", "시안 20종", "명단")):
        domains.extend(["테크 리서치", "비교 분석"])
        tags.extend(["tech-research", "comparison"])
    if any(k in hay for k in ("걸그룹", "인기차트", "top 100", "음원")):
        domains.extend(["엔터테인먼트", "차트 데이터"])
        tags.extend(["charts", "media"])
    if any(k in hay for k in ("wardogs", "fps", "전술", "게임")):
        domains.extend(["전술 FPS 게임", "브랜드 쇼케이스"])
        tags.extend(["gaming", "tactical-fps"])

    if not domains:
        domains = ["AI 웹 산출물", "리서치 · UI"]
    if not tags:
        tags = ["web-deliverable"]

    # Deduplicate while preserving order
    dedup_domains = list(dict.fromkeys(domains))[:4]
    dedup_tags = list(dict.fromkeys(tags))[:5]
    return dedup_domains, dedup_tags


def _extract_html_design_dna(html_path: Path) -> Dict[str, Any]:
    """Extracts HTML meta/copy and CSS design tokens from an HTML deliverable and sibling CSS."""
    html_text = _read_bounded_text(html_path, _MAX_HTML_READ_BYTES)
    proj_dir = html_path.parent
    proj_resolved = proj_dir.resolve()

    # 1. Copy & Meta Extraction
    m_title = re.search(r"<title[^>]*>(.*?)</title>", html_text, re.IGNORECASE | re.DOTALL)
    raw_title = _strip_html(m_title.group(1)) if m_title else ""

    m_meta = re.search(
        r'<meta\b[^>]*name\s*=\s*["\']description["\'][^>]*content\s*=\s*["\']([^"\']+)["\']',
        html_text,
        re.IGNORECASE,
    )
    if not m_meta:
        m_meta = re.search(
            r'<meta\b[^>]*content\s*=\s*["\']([^"\']+)["\'][^>]*name\s*=\s*["\']description["\']',
            html_text,
            re.IGNORECASE,
        )
    meta_desc = _strip_html(m_meta.group(1)) if m_meta else ""

    m_h1 = re.search(r"<h1\b[^>]*>(.*?)</h1>", html_text, re.IGNORECASE | re.DOTALL)
    h1_text = _strip_html(m_h1.group(1)) if m_h1 else ""

    hero_p = ""
    for pm in re.finditer(r"<p\b([^>]*)>(.*?)</p>", html_text, re.IGNORECASE | re.DOTALL):
        attrs, inner = pm.group(1), _strip_html(pm.group(2))
        if len(inner) < 14:
            continue
        if any(skip in inner for skip in ("JavaScript가 필요합니다", "모의 처리되며")):
            continue
        if re.search(r'class\s*=\s*["\'][^"\']*(?:sub|lead|desc|hero|summary)', attrs, re.IGNORECASE):
            hero_p = inner
            break
        if not hero_p:
            hero_p = inner

    # Clean display name
    display_name = raw_title or h1_text or proj_dir.name
    if len(display_name) > 76:
        display_name = display_name[:74].rstrip() + "…"

    tagline = re.sub(r"\s*\[(?:확실|추정|불확실|모름)\]\s*$", "", meta_desc or hero_p or h1_text or display_name).strip()
    if len(tagline) > 150:
        tagline = tagline[:147].rstrip() + "…"

    # 2. CSS Collection (inline <style> + linked/sibling local .css, traversal-safe)
    css_links = re.findall(r'<link[^>]+href\s*=\s*["\']([^"\']+\.css(?:\?[^"\']*)?)["\']', html_text, re.IGNORECASE)
    css_chunks: List[str] = re.findall(r"<style[^>]*>(.*?)</style>", html_text, re.IGNORECASE | re.DOTALL)

    candidate_css_rels = ["styles.css", "style.css"] + [lnk.split("?", 1)[0] for lnk in css_links]
    seen_css: set[Path] = set()
    for rel in candidate_css_rels:
        rel_clean = rel.strip()
        if not rel_clean or rel_clean.startswith(("http://", "https://", "//", "data:")):
            continue
        try:
            cand = (proj_dir / rel_clean).resolve()
            if not cand.is_relative_to(proj_resolved) or not cand.is_file() or cand in seen_css:
                continue
            seen_css.add(cand)
            css_chunks.append(_read_bounded_text(cand, _MAX_HTML_READ_BYTES))
        except Exception:
            continue

    css_blob = "\n".join(css_chunks)
    base_vars, dark_vars = _parse_css_blocks(css_blob)

    # 3. Default Mode Detection
    m_html_tag = re.search(r"<html\b([^>]*)>", html_text, re.IGNORECASE)
    html_attrs = m_html_tag.group(1) if m_html_tag else ""
    explicit_dark_attr = bool(
        re.search(r'data-theme\s*=\s*["\']dark["\']', html_attrs, re.IGNORECASE)
        or re.search(r'class\s*=\s*["\'][^"\']*\bdark\b', html_attrs, re.IGNORECASE)
    )

    # 4. Palette Extraction from Base CSS Vars -> Rule Fallbacks -> Frequent Hexes
    bg_keys = (
        "--color-bg-base", "--bg-page", "--bg-paper", "--bg-gray", "--bg-base", "--color-bg", "--bg",
    )
    surface_keys = (
        "--bg-surface", "--color-bg-subtle", "--bg-card", "--card-bg", "--surface", "--card",
        "--bg-subtle", "--bg-surface-warm", "--surface-alt", "--bg-raised",
    )
    text_keys = (
        "--color-text-main", "--text-primary", "--text-main", "--ink-primary", "--ink", "--text-dark", "--text",
    )
    muted_keys = (
        "--color-text-muted", "--text-muted", "--ink-tertiary", "--ink-secondary", "--text-secondary", "--mut", "--text-light",
    )
    primary_keys = (
        "--color-primary", "--primary-color", "--primary", "--pri", "--color-accent", "--terracotta", "--navy",
    )
    accent_keys = (
        "--accent", "--color-accent", "--secondary", "--secondary-color", "--terracotta-dark",
        "--color-primary-hover", "--color-accent-hover", "--est", "--ok-ink",
    )
    border_keys = (
        "--color-border", "--border-color", "--border", "--border-soft", "--line", "--border-control", "--border-subtle",
    )

    base_bg = (
        _pick_var_color(base_vars, bg_keys)
        or _pick_rule_prop(css_blob, "body", r"background(?:-color)?", base_vars)
        or "#FFFFFF"
    )
    base_surface = (
        _pick_var_color(base_vars, surface_keys, base_bg)
        or _pick_rule_prop(css_blob, r"\.(?:wrap|card|panel|summary|surface)", r"background(?:-color)?", base_vars, base_bg)
        or ("#1E293B" if _relative_luminance(base_bg) < 0.25 else "#FFFFFF")
    )
    base_text = (
        _pick_var_color(base_vars, text_keys, base_bg)
        or _pick_rule_prop(css_blob, "body", r"color", base_vars, base_bg)
        or _pick_rule_prop(css_blob, "h1", r"color", base_vars, base_bg)
        or ("#F8FAFC" if _relative_luminance(base_bg) < 0.25 else "#0F172A")
    )
    base_muted = (
        _pick_var_color(base_vars, muted_keys, base_bg)
        or _pick_rule_prop(css_blob, r"\.(?:muted|sub|meta|caption)", r"color", base_vars, base_bg)
        or ("#94A3B8" if _relative_luminance(base_bg) < 0.25 else "#475569")
    )
    base_primary = (
        _pick_var_color(base_vars, primary_keys, base_bg)
        or _pick_rule_prop(css_blob, r"\.btn\.primary", r"background(?:-color)?", base_vars, base_bg)
        or _pick_rule_prop(css_blob, r"a", r"color", base_vars, base_bg)
        or _pick_rule_prop(css_blob, r"\.tag", r"background(?:-color)?", base_vars, base_bg)
        or "#2563EB"
    )
    if base_primary in (base_bg, base_surface):
        base_primary = "#2563EB"

    raw_accent = (
        _pick_var_color(base_vars, accent_keys, base_bg)
        or _pick_rule_prop(css_blob, r"\.(?:def|badge|accent)", r"(?:border-left(?:-color)?|color)", base_vars, base_bg)
        or ""
    )
    base_accent = raw_accent if (raw_accent and raw_accent not in (base_bg, base_surface)) else base_primary
    base_border = (
        _pick_var_color(base_vars, border_keys, base_bg)
        or _pick_rule_prop(css_blob, r"(?:\.wrap|\.card|\.panel|td)", r"border(?:-color)?", base_vars, base_bg)
        or ("#334155" if _relative_luminance(base_bg) < 0.25 else "#CBD5E1")
    )

    hex_counts = Counter(
        _normalize_hex(m.group(0))
        for m in re.finditer(r"#[0-9a-fA-F]{3,6}\b", css_blob)
    )
    frequent_hexes = [hx for hx, _ in hex_counts.most_common(16) if hx]
    # Pick a distinct chromatic accent if primary == accent and another chromatic color exists
    if base_accent == base_primary:
        for hx in frequent_hexes:
            if hx not in (base_bg, base_surface, base_text, base_muted, base_border, base_primary):
                r, g, b = _hex_to_rgb(hx)
                if max(r, g, b) - min(r, g, b) >= 28:
                    base_accent = hx
                    break

    base_is_dark = _relative_luminance(base_bg) < 0.25
    default_mode = "dark" if (explicit_dark_attr or base_is_dark) else "light"

    base_palette = _normalize_palette(
        {
            "bg_base": base_bg,
            "bg_surface": base_surface,
            "bg_subtle": base_surface,
            "text_main": base_text,
            "text_muted": base_muted,
            "primary": base_primary,
            "accent": base_accent,
            "border": base_border,
        },
        is_dark=base_is_dark,
    )

    if dark_vars:
        merged_dark = {**base_vars, **dark_vars}
        d_bg = _pick_var_color(merged_dark, bg_keys) or "#0F172A"
        dark_palette = _normalize_palette(
            {
                "bg_base": d_bg,
                "bg_surface": _pick_var_color(merged_dark, surface_keys, d_bg) or "#1E293B",
                "bg_subtle": _pick_var_color(merged_dark, surface_keys, d_bg) or "#1E293B",
                "text_main": _pick_var_color(merged_dark, text_keys, d_bg) or "#F8FAFC",
                "text_muted": _pick_var_color(merged_dark, muted_keys, d_bg) or "#94A3B8",
                "primary": _pick_var_color(merged_dark, primary_keys, d_bg) or "#3B82F6",
                "accent": _pick_var_color(merged_dark, accent_keys, d_bg) or "#3B82F6",
                "border": _pick_var_color(merged_dark, border_keys, d_bg) or "#334155",
            },
            is_dark=True,
        )
        light_palette = (
            _synthesize_complementary_palette(dark_palette, target_is_dark=False)
            if base_is_dark
            else base_palette
        )
    elif base_is_dark:
        dark_palette = base_palette
        light_palette = _synthesize_complementary_palette(dark_palette, target_is_dark=False)
    else:
        light_palette = base_palette
        dark_palette = _synthesize_complementary_palette(light_palette, target_is_dark=True)

    # 5. Typography, Radius, Motion, Responsive Detection
    font_display = (
        _resolve_var_ref(
            base_vars.get("--font-display") or base_vars.get("--font-heading") or base_vars.get("--font-title") or "",
            base_vars,
        )
        or _pick_rule_prop(css_blob, r"(?:h1|\.brand|\.hero-title)", "font-family", base_vars)
    )
    font_body = (
        _resolve_var_ref(
            base_vars.get("--font-body") or base_vars.get("--font-sans") or base_vars.get("--font") or "",
            base_vars,
        )
        or _pick_rule_prop(css_blob, r"(?:html|body)", "font-family", base_vars)
    )
    if not font_body or font_body == "inherit":
        font_body = "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    if not font_display or font_display == "inherit":
        font_display = font_body

    radius_card = (
        _resolve_var_ref(
            base_vars.get("--radius-card") or base_vars.get("--radius-lg") or base_vars.get("--r3") or base_vars.get("--radius") or "",
            base_vars,
        )
        or _pick_rule_prop(css_blob, r"\.(?:card|panel|wrap|summary)", "border-radius", base_vars)
        or "12px"
    )
    radius_btn = (
        _resolve_var_ref(
            base_vars.get("--radius-btn") or base_vars.get("--radius-md") or base_vars.get("--r2") or "",
            base_vars,
        )
        or _pick_rule_prop(css_blob, r"(?:\.btn|button)", "border-radius", base_vars)
        or "8px"
    )
    extracted_ease = _resolve_var_ref(base_vars.get("--ease") or base_vars.get("--transition") or "", base_vars)
    if "cubic-bezier" not in extracted_ease:
        m_cb = re.search(r"cubic-bezier\([^)]+\)", css_blob, re.IGNORECASE)
        extracted_ease = m_cb.group(0) if m_cb else ""

    has_responsive = bool(
        re.search(r"@media\b", css_blob, re.IGNORECASE)
        or re.search(r'name\s*=\s*["\']viewport["\']', html_text, re.IGNORECASE)
    )

    return {
        "raw_title": raw_title,
        "display_name": display_name,
        "tagline": tagline,
        "default_mode": default_mode,
        "light_palette": light_palette,
        "dark_palette": dark_palette,
        "font_display": font_display,
        "font_body": font_body,
        "radius_card": radius_card.split()[0],
        "radius_btn": radius_btn.split()[0],
        "css_links": css_links,
        "extracted_hexes": frequent_hexes,
        "extracted_css_vars": {**base_vars, **{f"dark:{k}": v for k, v in dark_vars.items()}},
        "_extracted_ease": extracted_ease,
        "_has_responsive_css": has_responsive,
    }


def _find_deliverable_html(sub_dir: Path) -> Optional[Path]:
    for cand in ("index.html", "research_report.html"):
        p = sub_dir / cand
        if p.is_file():
            return p
    htmls = sorted(sub_dir.glob("*.html"), key=lambda p: p.stat().st_size, reverse=True)
    return htmls[0] if htmls else None


def _is_stub_deliverable(proj_dir: Path, html_path: Path) -> bool:
    size = html_path.stat().st_size
    if size >= _MIN_DELIVERABLE_HTML_BYTES:
        return False
    shots_dir = proj_dir / "review_shots"
    has_shot_png = shots_dir.is_dir() and any(shots_dir.glob("*.png"))
    brief_file = proj_dir / "brief.md"
    has_brief = brief_file.is_file() and brief_file.stat().st_size > 0
    return not has_shot_png and not has_brief


def _build_portfolio_entry(
    entry_kind: str,
    proj_dir: Path,
    html_path: Path,
    base_url_parts: Tuple[str, ...],
) -> Dict[str, Any]:
    dna = _extract_html_design_dna(html_path)
    brief_md = proj_dir / "brief.md"
    readme_md = proj_dir / "README.md"
    review_md = proj_dir / "review_sheet.md"
    doc_md = brief_md if brief_md.is_file() else readme_md

    brief_excerpt = _extract_md_excerpt(doc_md, 240)
    review_excerpt = _extract_md_excerpt(review_md, 240)
    brief_raw = doc_md.read_text(encoding="utf-8", errors="replace")[:1000] if doc_md.is_file() else ""

    display_name = dna["display_name"]
    if not display_name or display_name == proj_dir.name:
        display_name = _extract_first_title(doc_md, proj_dir.name) if doc_md.is_file() else proj_dir.name

    domain_list, tags = _infer_domains_and_tags(
        display_name,
        dna["tagline"],
        proj_dir.name,
        dna["css_links"],
        brief_raw,
    )
    domain_str = " · ".join(domain_list)
    domain_group = _classify_domain_group(proj_dir.name, domain_str)
    _dg_to_ig = {
        "finance": "fintech",
        "retail": "commerce",
        "award": "ai_saas",
        "hospitality": "mobility_travel",
        "mobility": "mobility_travel",
        "medical": "healthcare_lifestyle",
        "editorial": "healthcare_lifestyle",
        "game": "game",
    }
    industry_group = _dg_to_ig.get(domain_group, "ai_saas")

    # Thumbnail discovery
    thumb_url = ""
    shot_candidates = [
        proj_dir / "review_shots" / "shot_desktop_top.png",
        proj_dir / "review_shots" / "desktop_top.png",
    ]
    if (proj_dir / "review_shots").is_dir():
        shot_candidates.extend(sorted((proj_dir / "review_shots").glob("*.png")))
    for sc in shot_candidates:
        if sc.is_file():
            rel_parts = sc.relative_to(proj_dir).parts
            thumb_url = _encode_url_path(*base_url_parts, *rel_parts)
            break

    preview_url = _encode_url_path(*base_url_parts, html_path.name)
    brief_url = _encode_url_path(*base_url_parts, doc_md.name) if doc_md.is_file() else ""
    review_url = _encode_url_path(*base_url_parts, review_md.name) if review_md.is_file() else ""

    passed = False
    if review_md.is_file():
        r_txt = review_md.read_text(encoding="utf-8", errors="replace")
        passed = ("통과" in r_txt) or ("PASS" in r_txt)

    st = html_path.stat()
    is_archive = entry_kind == "archive"
    item_id = f"{'archive' if is_archive else 'deliverable'}:{proj_dir.name}"
    category_label = "아카이브 시안" if is_archive else "AI 팀 웹 산출물"
    source_label = "포트폴리오 아카이브" if is_archive else "VINCO 팀 산출물"
    status_label = ("검수 통과" if passed else "아카이브 시안") if is_archive else "완료 산출물"

    base_item: Dict[str, Any] = {
        "id": item_id,
        "slug": proj_dir.name,
        "name": display_name,
        "title": display_name,
        "tagline": dna["tagline"],
        "entry_kind": entry_kind,
        "source_type": entry_kind,
        "source": "archive" if is_archive else "vinco_deliverable",
        "category_label": category_label,
        "source_label": source_label,
        "preview_url": preview_url,
        "entry_url": preview_url,
        "thumb": thumb_url,
        "thumb_url": thumb_url,
        "has_thumb": bool(thumb_url),
        "brief_url": brief_url,
        "review_url": review_url,
        "brief_excerpt": brief_excerpt,
        "review_excerpt": review_excerpt,
        "status": status_label,
        "domains": domain_str,
        "domainList": domain_list,
        "domainGroup": domain_group,
        "industry_group": industry_group,
        "tags": tags,
        "default_mode": dna["default_mode"],
        "font_display": dna["font_display"],
        "font_body": dna["font_body"],
        "radius_card": dna["radius_card"],
        "radius_btn": dna["radius_btn"],
        "border_width": "1px",
        "shadow_card": "none",
        "light_palette": dna["light_palette"],
        "dark_palette": dna["dark_palette"],
        "extracted_hexes": dna["extracted_hexes"],
        "file_size_kb": round(st.st_size / 1024.0, 1),
        "updated_at": _ts_to_utc(st.st_mtime),
        "created_at": _ts_to_utc(st.st_ctime),
        "mtime": st.st_mtime,
        "_extracted_ease": dna["_extracted_ease"],
        "_extracted_css_vars": dna["extracted_css_vars"],
        "_has_responsive_css": dna["_has_responsive_css"],
        "_html_rel_path": str(html_path.relative_to(ROOT)).replace("\\", "/"),
    }
    return _enrich_agency_metadata(base_item)


def scan_portfolio_projects(limit: int = 40) -> List[Dict[str, Any]]:
    portfolios: List[Dict[str, Any]] = []

    # 1) Archive projects imported from my-paly-ground/.archive_projects
    arch_dir = DESIGN_CATALOG_DIR / "archive_projects"
    if arch_dir.is_dir():
        for proj in sorted(arch_dir.iterdir(), key=lambda p: p.name.lower()):
            if not proj.is_dir():
                continue
            idx_html = proj / "index.html"
            if not idx_html.is_file() or _is_stub_deliverable(proj, idx_html):
                continue
            portfolios.append(
                _build_portfolio_entry(
                    "archive",
                    proj,
                    idx_html,
                    ("design-catalog", "archive_projects", proj.name),
                )
            )

    # 2) Completed non-stub HTML deliverables in deliverables/
    if DELIVERABLES_DIR.is_dir():
        deliv_items: List[Dict[str, Any]] = []
        for sub in DELIVERABLES_DIR.iterdir():
            if not sub.is_dir() or sub.name.startswith("."):
                continue
            entry = _find_deliverable_html(sub)
            if not entry or _is_stub_deliverable(sub, entry):
                continue
            deliv_items.append(
                _build_portfolio_entry(
                    "deliverable",
                    sub,
                    entry,
                    ("deliverables", sub.name),
                )
            )
        deliv_items.sort(key=lambda x: x["mtime"], reverse=True)
        portfolios.extend(deliv_items[: max(0, limit - len(portfolios))])

    return portfolios[:limit]


# ---------------------------------------------------------------------------
# Detail View, Guide Docs & Source Sync
# ---------------------------------------------------------------------------

def _safe_resolve_under(rel_or_path: str, allowed_roots: Tuple[Path, ...]) -> Optional[Path]:
    if not rel_or_path:
        return None
    try:
        cand = (ROOT / rel_or_path).resolve()
        if any(cand.is_relative_to(r.resolve()) for r in allowed_roots) and cand.is_file():
            return cand
    except Exception:
        return None
    return None


def get_design_theme_detail(theme_id: str) -> Optional[Dict[str, Any]]:
    raw_id = str(theme_id or "").strip()
    if not raw_id:
        return None

    # Support legacy "deliv:<name>" alias cleanly
    normalized_id = f"deliverable:{raw_id[6:]}" if raw_id.startswith("deliv:") else raw_id

    # 1) Official .md theme match
    themes = scan_design_themes()
    found_theme = next((t for t in themes if t["id"] == normalized_id.lower()), None)
    if found_theme:
        md_file = _safe_resolve_under(found_theme["md_path"], (DESIGN_CATALOG_DIR,))
        raw_txt = md_file.read_text(encoding="utf-8", errors="replace") if md_file else ""
        _, body = _parse_yaml_frontmatter(raw_txt)
        return {
            **found_theme,
            "markdown": body,
            "raw_markdown": raw_txt,
        }

    # 2) Archive or Deliverable portfolio item match (validated against scanned IDs; no path injection)
    portfolios = scan_portfolio_projects(limit=200)
    found_port = next((p for p in portfolios if p["id"] == normalized_id), None)
    if not found_port:
        return None

    html_file = _safe_resolve_under(
        str(found_port.get("_html_rel_path") or ""),
        (DESIGN_CATALOG_DIR, DELIVERABLES_DIR),
    )
    extracted_vars: Dict[str, str] = {}
    if html_file:
        dna = _extract_html_design_dna(html_file)
        extracted_vars = dna.get("extracted_css_vars") or {}

    proj_dir = html_file.parent if html_file else None
    brief_md_txt = ""
    review_md_txt = ""
    if proj_dir and proj_dir.is_dir():
        for cand_name in ("brief.md", "README.md"):
            bf = proj_dir / cand_name
            if bf.is_file() and bf.resolve().is_relative_to(proj_dir.resolve()):
                brief_md_txt = bf.read_text(encoding="utf-8", errors="replace")
                break
        rf = proj_dir / "review_sheet.md"
        if rf.is_file() and rf.resolve().is_relative_to(proj_dir.resolve()):
            review_md_txt = rf.read_text(encoding="utf-8", errors="replace")

    wcag = found_port["wcag_audit"]
    active_wcag = wcag[wcag["active_mode"]]
    pattern = found_port["signature_pattern"]
    score = found_port["agency_score"]
    summary_lines = [
        f"# {found_port['name']} (`{found_port['id']}`)",
        "",
        f"- **분류:** {found_port['category_label']} · **도메인:** {found_port['domains']}",
        f"- **에이전시 등급:** {score['grade_label']} ({score['total']}/100) · **WCAG 2.1:** {wcag['overall_grade']} (평균 {wcag['active_average_ratio']}:1)",
        f"- **시그니처 패턴:** {pattern['name']} — {pattern['layout_grammar']}",
        f"- **실제 화면:** {found_port['preview_url']} ({found_port['file_size_kb']} KB)",
        "",
        "## WCAG 2.1 대비 실측 요약",
        f"- 본문/바탕: `{active_wcag['text_on_bg']['ratio']}:1` ({active_wcag['text_on_bg']['status']}) | 보조/바탕: `{active_wcag['muted_on_bg']['ratio']}:1` ({active_wcag['muted_on_bg']['status']})",
        f"- 주색/바탕: `{active_wcag['primary_on_bg']['ratio']}:1` ({active_wcag['primary_on_bg']['status']}) | 주색 위 텍스트 권장: `{active_wcag['on_primary']['best_text_color']}` (`{active_wcag['on_primary']['ratio']}:1`)",
    ]
    if brief_md_txt:
        summary_lines.extend(["", "## 프로젝트 브리프 · README", brief_md_txt[:2200].strip()])
    if review_md_txt:
        summary_lines.extend(["", "## 검수 판정표 (review_sheet.md)", review_md_txt[:1500].strip()])
    summary_md = "\n".join(summary_lines).strip()

    detail = {k: v for k, v in found_port.items() if k != "_html_rel_path"}
    detail.update(
        {
            "brief_markdown": brief_md_txt,
            "review_markdown": review_md_txt,
            "extracted_css_vars": extracted_vars,
            "html_summary": {
                "title": found_port["name"],
                "tagline": found_port["tagline"],
                "file_size_kb": found_port["file_size_kb"],
                "default_mode": found_port["default_mode"],
                "extracted_var_count": len(extracted_vars),
                "extracted_hexes": found_port.get("extracted_hexes") or [],
            },
            "markdown": summary_md,
            "raw_markdown": brief_md_txt or summary_md,
        }
    )
    return detail


def list_design_guide_docs() -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for spec in _GUIDE_DOC_SPECS:
        p = DESIGN_CATALOG_DIR / spec["rel"]
        out.append(
            {
                "key": spec["key"],
                "label": spec["label"],
                "icon": spec["icon"],
                "exists": p.is_file(),
                "char_count": len(p.read_text(encoding="utf-8", errors="replace")) if p.is_file() else 0,
            }
        )
    return out


def read_design_guide_doc(doc_key: str) -> Optional[Dict[str, Any]]:
    k = str(doc_key or "").strip()
    spec = next((s for s in _GUIDE_DOC_SPECS if s["key"] == k), None)
    if not spec:
        return None
    p = DESIGN_CATALOG_DIR / spec["rel"]
    if not p.is_file():
        return None
    txt = p.read_text(encoding="utf-8", errors="replace")
    return {
        "key": spec["key"],
        "label": spec["label"],
        "icon": spec["icon"],
        "path": str(p),
        "content": txt,
    }


_DOCK_PRELOAD_STYLE = (
    '<style id="vincoDockPreload">'
    '[role="group"][aria-label*="화면 보기"],#modeToggleBtn,#themeToggle,#modeBtn,#dashBackBtn{display:none!important}'
    '</style>'
)
_DOCK_SCRIPT_VERSION = "triad5"
_DOCK_SCRIPT_TAG = f'<script src="./_preview-dock.js?v={_DOCK_SCRIPT_VERSION}"></script>'


def ensure_floating_dock_on_previews(themes_dir: Optional[Path] = None) -> int:
    """프리뷰 HTML 상단의 인라인 뷰/모드 제어바를 숨기고 플로팅 아이콘 독 스크립트를 일괄 연결합니다."""
    base_dir = themes_dir or (DESIGN_CATALOG_DIR / "SKILL" / "themes")
    previews_dir = base_dir / "previews"
    updated = 0

    targets: List[Tuple[Path, str]] = []
    if previews_dir.is_dir():
        for html_f in sorted(previews_dir.glob("*.html")):
            targets.append((html_f, _DOCK_SCRIPT_TAG))
    preview_base = base_dir / "_preview_base.html"
    if preview_base.is_file():
        targets.append((preview_base, f'<script src="./previews/_preview-dock.js?v={_DOCK_SCRIPT_VERSION}"></script>'))

    for html_path, script_tag in targets:
        try:
            text = html_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if "data-view-target" not in text and "화면 보기" not in text:
            continue

        orig = text
        if 'id="vincoDockPreload"' not in text:
            if "</head>" in text:
                text = text.replace("</head>", f"  {_DOCK_PRELOAD_STYLE}\n</head>", 1)
            elif "</HEAD>" in text:
                text = text.replace("</HEAD>", f"  {_DOCK_PRELOAD_STYLE}\n</HEAD>", 1)

        if "_preview-dock.js" not in text:
            if "</body>" in text:
                text = text.replace("</body>", f"  {script_tag}\n</body>", 1)
            elif "</BODY>" in text:
                text = text.replace("</BODY>", f"  {script_tag}\n</BODY>", 1)
        elif f"_preview-dock.js?v={_DOCK_SCRIPT_VERSION}" not in text:
            text = re.sub(r'_preview-dock\.js(?:\?v=[^"\'\s<>]+)?', f"_preview-dock.js?v={_DOCK_SCRIPT_VERSION}", text)

        if text != orig:
            html_path.write_text(text, encoding="utf-8")
            updated += 1
    return updated


def sync_catalog_from_source(source_dir: str = "") -> Dict[str, Any]:
    cfg = load_design_catalog_config()
    eff_src = Path((source_dir or cfg.get("source_dir") or _DEFAULT_SOURCE_DIR).strip())
    if not eff_src.is_dir():
        return {"ok": False, "error": f"원본 디자인 프로젝트 폴더를 찾을 수 없습니다: {eff_src}"}

    src_skill = eff_src / "SKILL"
    if not src_skill.is_dir():
        return {"ok": False, "error": f"원본 폴더 내에 SKILL 디렉터리가 없습니다: {src_skill}"}

    ignore_pat = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")
    DESIGN_CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src_skill, DESIGN_CATALOG_DIR / "SKILL", dirs_exist_ok=True, ignore=ignore_pat)
    ensure_floating_dock_on_previews(DESIGN_CATALOG_DIR / "SKILL" / "themes")

    src_arch = eff_src / ".archive_projects"
    if src_arch.is_dir():
        shutil.copytree(src_arch, DESIGN_CATALOG_DIR / "archive_projects", dirs_exist_ok=True, ignore=ignore_pat)

    skills_root = ROOT / ".agents" / "skills"
    skills_root.mkdir(parents=True, exist_ok=True)
    for sk_name in ("design-lead-playbook", "ai-design-review"):
        sk_src = DESIGN_CATALOG_DIR / "SKILL" / sk_name
        if sk_src.is_dir():
            shutil.copytree(sk_src, skills_root / sk_name, dirs_exist_ok=True, ignore=ignore_pat)

    saved_cfg = save_design_catalog_config({"source_dir": str(eff_src), "last_synced_at": _utc_now()})
    themes = scan_design_themes()
    portfolios = scan_portfolio_projects()
    return {
        "ok": True,
        "source_dir": str(eff_src),
        "themes_count": len(themes),
        "portfolios_count": len(portfolios),
        "last_synced_at": saved_cfg["last_synced_at"],
        "message": f"원본 프로젝트 동기화 완료: 테마 {len(themes)}종 · 포트폴리오 {len(portfolios)}건",
    }


# ---------------------------------------------------------------------------
# Unified Catalog Payload & Prompt Context Injection
# ---------------------------------------------------------------------------

def _resolve_theme_for_goal(goal: str, items: List[Dict[str, Any]], fallback_id: str) -> Optional[Dict[str, Any]]:
    if not items:
        return None
    norm_fallback = f"deliverable:{fallback_id[6:]}" if fallback_id.startswith("deliv:") else fallback_id
    by_id = {t["id"]: t for t in items}
    g_low = re.sub(r"\s+", " ", str(goal or "").lower()).strip()

    if g_low:
        for tid, th in by_id.items():
            name_low = str(th.get("name") or "").lower()
            slug_low = str(th.get("slug") or "").lower()
            if tid.lower() in g_low or (slug_low and slug_low in g_low) or (name_low and name_low in g_low):
                return th
        for keywords, tid in _GOAL_THEME_HINTS:
            if any(kw in g_low for kw in keywords) and tid in by_id:
                return by_id[tid]

    return by_id.get(norm_fallback) or items[0]


def build_design_catalog_prompt_context(
    goal: str = "",
    team_id: str = "team-design",
    theme_id_override: str = "",
    max_chars: int = 3600,
) -> str:
    """Builds agency-grade catalog specs (WCAG ratios, P1~P12 pattern, 4px spacing, Do/Don't, CSS tokens) for prompt injection."""
    cfg = load_design_catalog_config()
    if team_id == "team-design" and not cfg.get("auto_inject_design_team", True) and not theme_id_override:
        return ""
    if team_id == "team-core" and not cfg.get("auto_inject_core_team", True) and not theme_id_override:
        return ""

    themes = scan_design_themes()
    portfolios = scan_portfolio_projects(limit=40)
    all_items = [*themes, *portfolios]
    if not all_items:
        return ""

    if theme_id_override:
        ov = f"deliverable:{theme_id_override[6:]}" if theme_id_override.startswith("deliv:") else theme_id_override
        chosen = next((t for t in all_items if t["id"] == ov), None) or all_items[0]
    else:
        chosen = _resolve_theme_for_goal(goal, all_items, str(cfg.get("selected_theme_id") or "soft-app"))
    if not chosen:
        return ""

    detail = get_design_theme_detail(chosen["id"]) or chosen
    body_md = str(detail.get("markdown") or "").strip()

    design_md_file = DESIGN_CATALOG_DIR / "SKILL" / "DESIGN.md"
    design_core_summary = ""
    if design_md_file.is_file():
        design_core_summary = design_md_file.read_text(encoding="utf-8", errors="replace").strip()[:750].rstrip()

    lp = chosen["light_palette"]
    dp = chosen["dark_palette"]
    wcag = chosen["wcag_audit"]
    act_w = wcag[wcag["active_mode"]]
    pat = chosen["signature_pattern"]
    mot = chosen["motion_spec"]
    sp = chosen["spacing_matrix"]
    sc = chosen["agency_score"]

    bench_meta = ""
    if chosen.get("benchmark_brand"):
        bench_meta = f" | 벤치마크: {chosen['benchmark_brand']} ({chosen.get('region', '').upper()} · {chosen.get('page_type', '')})"

    lines = [
        f"\n\n[🎨 디자인팀 공식 카탈로그 에이전시 기준 명세 — '{chosen['name']}' (`{chosen['id']}` | {sc['grade_label']} {sc['total']}/100{bench_meta})]:",
        f"- 적용 도메인: {chosen['domains']} | 기본 모드: {chosen['modeLabel']} | 폰트: Display `{chosen['font_display']}` / Body `{chosen['font_body']}`",
        f"- 시그니처 패턴: **{pat['name']}** ({pat['layout_grammar']})",
        f"- 모션 스펙: `{mot['curve']}` · Micro `{mot['duration_micro']}` / Transition `{mot['duration_transition']}` · 최대 {mot['max_animations']}개 (≤{mot['max_duration_ms']}ms) + reduced-motion 필수",
        f"- 4px 그리드 & 모서리: Scale `{sp['scale']}` · Container `{sp['container_max']}` · Touch `{sp['touch_target_min']}` · Card `{chosen['radius_card']}` / Btn `{chosen['radius_btn']}`",
        f"- WCAG 2.1 대비 감사 ({wcag['active_mode'].upper()} · 등급 {wcag['overall_grade']}): 본문/바탕 `{act_w['text_on_bg']['ratio']}:1`, 보조/바탕 `{act_w['muted_on_bg']['ratio']}:1`, 주색/바탕 `{act_w['primary_on_bg']['ratio']}:1`, Primary 위 텍스트 `{act_w['on_primary']['best_text_color']}` (`{act_w['on_primary']['ratio']}:1`)",
        f"- 라이트 팔레트: bg={lp['bg_base']}, surface={lp['bg_surface']}, text={lp['text_main']}, muted={lp['text_muted']}, border={lp['border']}, primary={lp['primary']}, accent={lp['accent']}",
        f"- 다크 팔레트: bg={dp['bg_base']}, surface={dp['bg_surface']}, text={dp['text_main']}, muted={dp['text_muted']}, border={dp['border']}, primary={dp['primary']}, accent={dp['accent']}",
        "- DO 규칙: " + " | ".join(chosen["do_rules"][:3]),
        "- DON'T 규칙: " + " | ".join(chosen["dont_rules"][:3]),
        f"- 권장 CSS 토큰:\n```css\n{chosen['css_tokens']}\n```",
    ]
    if body_md:
        lines.append(f"- 상세 설계·6축 지침:\n{body_md[:900]}")
    if design_core_summary:
        lines.append(f"- 공통 DESIGN.md 핵심 원칙 ({design_md_file.name}):\n{design_core_summary}")

    out = "\n".join(lines)
    if len(out) > max_chars:
        out = out[: max_chars - 32].rstrip() + "\n...(디자인 카탈로그 명세 요약됨)"
    return out


def get_design_catalog_payload() -> Dict[str, Any]:
    cfg = load_design_catalog_config()
    themes = scan_design_themes()
    portfolios = scan_portfolio_projects(limit=40)
    docs = list_design_guide_docs()

    # Strip internal path tracking field from external payload
    clean_portfolios: List[Dict[str, Any]] = []
    archive_count = 0
    deliverable_count = 0
    for p in portfolios:
        item = {k: v for k, v in p.items() if k != "_html_rel_path"}
        clean_portfolios.append(item)
        if item.get("entry_kind") == "archive":
            archive_count += 1
        elif item.get("entry_kind") == "deliverable":
            deliverable_count += 1

    catalog_items = [*themes, *clean_portfolios]

    domain_counts: Dict[str, int] = {"all": len(themes)}
    preview_total = 0
    for th in themes:
        dg = th.get("domainGroup") or "other"
        domain_counts[dg] = domain_counts.get(dg, 0) + 1
        preview_total += int(th.get("preview_count") or 0)

    sel_id = str(cfg.get("selected_theme_id") or "soft-app")
    if sel_id.startswith("deliv:"):
        sel_id = f"deliverable:{sel_id[6:]}"
    selected_theme = next(
        (item for item in catalog_items if item["id"] == sel_id),
        themes[0] if themes else (clean_portfolios[0] if clean_portfolios else None),
    )

    bench_themes = [th for th in themes if th.get("catalog_track") == "benchmark"]
    kr_brand_apps = sum(1 for th in bench_themes if th.get("region") == "kr" and th.get("page_type") == "brand-app")
    global_brand_apps = sum(1 for th in bench_themes if th.get("region") == "global" and th.get("page_type") == "brand-app")
    startup_landings = sum(1 for th in bench_themes if th.get("page_type") == "startup-landing")
    commerce_details = sum(1 for th in bench_themes if th.get("page_type") == "commerce-detail")

    return {
        "ok": True,
        "config": cfg,
        "themes": themes,
        "portfolio_projects": clean_portfolios,
        "portfolios": clean_portfolios,
        "catalog_items": catalog_items,
        "counts": {
            "total": len(catalog_items),
            "themes": len(themes),
            "benchmarks": len(bench_themes),
            "kr_brand_apps": kr_brand_apps,
            "global_brand_apps": global_brand_apps,
            "startup_landings": startup_landings,
            "commerce_details": commerce_details,
            "archetypes": len(themes) - len(bench_themes),
            "archives": archive_count,
            "deliverables": deliverable_count,
        },
        "active_theme_id": sel_id,
        "default_mode": selected_theme.get("default_mode", "light") if selected_theme else "light",
        "domain_counts": domain_counts,
        "preview_total": preview_total,
        "guide_docs": docs,
        "selected_theme": selected_theme,
    }
