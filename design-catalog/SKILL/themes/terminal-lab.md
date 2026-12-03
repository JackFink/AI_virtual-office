---
id: terminal-lab
name: 터미널 · 데이터 랩
tagline: 고정폭 글꼴, 촘촘한 계기판 그리드, 딥 슬레이트·앰버 포인트의 공학·금융·전술 스타일
domains:
  - 게임 전술
  - 주식·금융
  - 개발 도구
  - 데이터 관제
tags:
  - design-theme
  - theme/terminal-lab
custom_preview: true
default_mode: dark
font_display: "\"JetBrains Mono\", \"Archivo Black\", monospace"
font_body: Pretendard, -apple-system, sans-serif
radius_card: 4px
radius_btn: 4px
border_width: 1px
shadow_card: none
light_bg_base: "#F8FAFC"
light_bg_subtle: "#F1F5F9"
light_text_main: "#0F172A"
light_text_muted: "#475569"
light_border: "#CBD5E1"
light_primary: "#B45309"
dark_bg_base: "#0B1120"
dark_bg_subtle: "#131C31"
dark_text_main: "#F8FAFC"
dark_text_muted: "#94A3B8"
dark_border: "#26334D"
dark_primary: "#F59E0B"
---

# 터미널 · 데이터 랩 (`terminal-lab`)

1층 공통 기준: [SKILL/DESIGN.md](../DESIGN.md)

## 핵심 분위기
항공 계기판, 군사 전술 지도, 금융 트레이딩 터미널처럼 **정밀한 수치 정렬과 고밀도 정보 파악**에 최적화된 스타일입니다.

## 6가지 디자인 축
1. **색과 질감:** 다크 모드 기본(`#0B1120` / `#131C31`) + 앰버 경고/강조 포인트(`#F59E0B`, 버튼 바탕은 대비 확보용 `#B45309`), 상승/정상 `#34D399`, 하락/경고 `#F87171`.
2. **글꼴:** 수치·좌표·상태 라벨·코드에 고정폭 `JetBrains Mono`(`font-variant-numeric: tabular-nums`), 한글 설명에 `Pretendard`.
3. **모서리와 테두리:** 기계식 `4px` 모서리, `1px solid var(--color-border)` 격자 패널, 섹션 헤더에 미세한 좌표·상태 코드 표기.
4. **여백과 배치:** 촘촘한 정보 밀도(컴팩트 표·스플릿 뷰·실시간 계기판), 불필요한 장식 여백 최소화.
5. **입체감:** 완전 평면(Flat). 배경 명도 단계(2단계)와 1px 격자선으로만 계층 구분.
6. **모션 성격:** 감성적 바운스 금지. `80ms ~ 120ms` 즉각적인 스냅 피드백과 상태 전환.
