---
id: kr-hlth-drnow
name: 비대면 진료 · 약국 조제 트래커 (닥터나우 벤치마크)
tagline: 순백 클리니컬 캔버스(#FFFFFF)와 쿨 그레이 카드(#EEF1F4), 트리아지 오렌지(#FD7E14/#F76707)·트러스트 블루(#007AFF), Pretendard Variable과 8px~12px 모서리의 국내 1위 비대면 진료 표준
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "healthcare_lifestyle"
benchmark_brand: "닥터나우 (Dr.Now)"
benchmark_platform: "국내 1위 비대면 진료·헬스케어 앱"
benchmark_rank_note: "닥터나우 공식 웹(doctornow.co.kr) CSS 실측 기반 비대면 진료 UX 표준"
domains:
  - 헬스케어·라이프
  - 비대면 진료
  - 의료·약국 연계
tags:
  - design-theme
  - theme/kr-hlth-drnow
  - region/kr
  - type/brand-app
  - industry/healthcare_lifestyle
default_mode: light
custom_preview: true
version: telemetry-2026
description: "닥터나우 공식 웹사이트(https://doctornow.co.kr) 실측 텔레메트리에 기반한 비대면 진료 및 처방·약국 연계 디자인 시스템. 순백(#FFFFFF) 클리니컬 캔버스와 쿨 그레이(#EEF1F4) 진료 카드 위에 트리아지 오렌지(#FD7E14/#F76707)의 즉각적 접수 행동 유도와 트러스트 블루(#007AFF/#1C7ED6)의 의료 신뢰 체계를 결합하며, Pretendard Variable 타이포그래피와 8px~12px 모서리로 증상 선택부터 전문의 대기열·처방전 전송까지 3단계 원격 진료 흐름을 제공한다."
colors:
  primary: "#FD7E14"
  primary-hover: "#F76707"
  primary-amber: "#FF8D00"
  on-primary: "#FFFFFF"
  trust-blue: "#007AFF"
  trust-blue-deep: "#1C7ED6"
  urgent-red: "#FA5252"
  canvas: "#FFFFFF"
  surface-clinical: "#EEF1F4"
  surface-soft: "#F7F8FA"
  ink: "#23262C"
  ink-muted: "#5A606B"
  ink-subtle: "#9AA0AA"
  ink-disabled: "#A0A0A0"
  hairline: "#E2E6EB"
  dark-canvas: "#14161A"
  dark-surface: "#1E2128"
  dark-surface-elevated: "#262A33"
  dark-ink: "#F4F6F8"
  dark-border: "#2E333D"
typography:
  display-xl:
    fontFamily: "\"Pretendard Variable\", Pretendard, -apple-system, BlinkMacSystemFont, system-ui, sans-serif"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.28
    letterSpacing: -0.025em
  headline:
    fontFamily: "\"Pretendard Variable\", Pretendard, -apple-system, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: -0.02em
  section-title:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: -0.015em
  card-title:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 17px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: -0.01em
  body-md:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: -0.005em
  body-sm:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.45
    letterSpacing: 0
  caption-xs:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  micro:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0
rounded:
  none: 0px
  xs: 4px
  sm: 8px
  md: 10px
  lg: 12px
  xl: 16px
  pill: 100px
  circle: 50%
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 28px
  xxl: 40px
  section: 64px
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline}"
    height: 64px
    padding: "0 24px"
  button-triage:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    height: 48px
    padding: "0 22px"
  button-trust:
    backgroundColor: "{colors.trust-blue}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    height: 44px
  symptom-pill:
    backgroundColor: "{colors.surface-clinical}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.pill}"
    height: 44px
    padding: "0 16px"
  doctor-queue-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "20px"
  triage-step-box:
    backgroundColor: "{colors.surface-clinical}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "16px"
---

# 비대면 진료 · 약국 조제 트래커 (닥터나우 벤치마크) (`kr-hlth-drnow`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P3` (Clinical Action Hero + Symptom Triage Queue)
- **벤치마크 기준 기업:** **닥터나우 (Dr.Now)** — `https://doctornow.co.kr` (`[실측]` HTTP `200` · HTML `164,410 bytes`)
- **실측 페이지 타이틀:** `닥터나우 - 비대면 진료 앱 1위 | 감기몸살·소아과·탈모·여드름 처방까지`
- **실측 상위 내비게이션 (`[실측]` `nav_items`):** `소아청소년과` | `감기/독감` | `인공눈물` | `탈모` | `여드름` (`비만`, `예방접종`, `건강 매거진`, `의약품 사전`, `질환백과`)
- **실측 주요 헤딩 (`[실측]` `headings`):** `대한민국 1위 비대면 진료 어플 닥터나우`, `닥터나우, 어렵지 않아요`, `닥터나우 수많은 분들의 신뢰를 받고 있어요`, `900만 이 선택한 대한민국 1위 비대면 진료 앱`

---

## 1. Visual Theme & Atmosphere

닥터나우(`https://doctornow.co.kr`)의 화면 언어는 **위급하거나 몸이 불편한 환자가 10초 안에 증상과 의사를 찾아 접수할 수 있는 고명료도 클리니컬 트리아지(Clinical Triage) UI**다. 병원의 소독된 백색 공간처럼 **순백(`#FFFFFF`) 캔버스**와 **쿨 그레이 카드(`#EEF1F4`)**를 바탕에 깔고, 행동의 우선순위를 **트리아지 오렌지(`#FD7E14` / `#F76707`)**와 **트러스트 블루(`#007AFF` / `#1C7ED6`)** 두 가지 명확한 신호등으로 분리한다.

`[실측]` CSS 번들과 변수(`CSS 5블록, 변수 22개, hex 10종 실측`)를 살펴보면, `#FD7E14`(3회 최다 출현)와 `#F76707`, `#FF8D00`의 따뜻한 오렌지 계열이 "지금 바로 비대면 진료 신청"이라는 즉각적 행동 전환을 이끌고, `#007AFF`(`--swiper-theme-color`)와 `#1C7ED6` 블루 계열이 "실시간 진료 가능 · 처방전 약국 전송 · 900만 사용자 신뢰" 같은 의료 검증 배지를 담당한다. 응급·알림 경고는 `#FA5252` 레드가 맡는다.

타이포그래피는 **`Pretendard Variable`**(`[실측]` 37회 압도적 1위)과 `Material Symbols Rounded`(2회) 아이콘을 중심으로 `15px`(7회), `13px`(6회), `17px`(5회)의 컴팩트하면서도 가독성이 높은 모바일-퍼스트 의료 스케일을 형성한다. 모서리는 `--radius: .5rem` (`8px`, 3회)과 `12px`(2회)가 중심이 되어 친근하면서도 신뢰감 있는 의료 카드 구조를 완성한다.

**핵심 디자인 특징 (`[실측]` 근거):**
- **화이트 & `#EEF1F4` 클리니컬 클린 레이어:** 순백 배경 위 옅은 블루-그레이 카드(`#EEF1F4`)로 병원 진료실 같은 청결감과 시각적 안정을 준다.
- **오렌지(행동) vs 블루(신뢰) 이원 신호 체계 (`[실측]`):** `#FD7E14`/`#F76707`는 예약·진료 신청 CTA, `#007AFF`/`#1C7ED6`는 전문의 인증·약국 재고 확인·보험 청구 배지에만 분리 배치한다.
- **증상 중심 즉시 내비게이션 (`[실측]`):** `소아청소년과 | 감기/독감 | 인공눈물 | 탈모 | 여드름`처럼 진료과목·증상 단위로 상단 메뉴를 직관화한다.
- **Pretendard Variable + `8px~12px` 표준 (`[실측]`):** 한국어 의학 용어·복약 지도의 판독성을 극대화하고 대기 시간·진료비 수치를 정확히 정렬한다.

---

## 2. Color Palette & Roles

> `[실측]` 출처: `https://doctornow.co.kr` (`top_hexes` 10종 · CSS 변수 22개 실측)

### Clinical Neutral Canvas
- **Pure Clinical White (`#FFFFFF` / `{colors.canvas}`):** 기본 페이지 캔버스, 전문의 카드, 처방전 요약 모달 배경.
- **Clinical Slate Gray (`#EEF1F4` / `{colors.surface-clinical}`):** `[실측]` 주요 표면 그레이. 증상 선택 칩, 진료 3단계 프로세스 박스, 비활성 배지 배경.
- **Clinical Ink (`#23262C` / `{colors.ink}`):** `[실측]` 헤드라인·진료과목·의사 성명 텍스트. 순흑(`#000`)보다 미세하게 부드러워 장시간 진료 안내문 판독에 피로가 적다. (`#FFFFFF` 대비 `15.1:1` AAA)
- **Muted Clinical Gray (`#5A606B`, `#9AA0AA`, `#A0A0A0`):** `[실측]` 병원 주소, 대기 인원 보조 라벨, 비활성 아이콘.

### Triage Orange & Medical Trust Blue (`[실측]` `top_hexes` 핵심)
- **Triage Orange (`#FD7E14` / `{colors.primary}`, Deep `#F76707`, Bright `#FF8D00`):** `[실측]` `#FD7E14` 3회 최다 출현. `비대면 진료 접수`, `즉시 화상 진료 신청`, `최저가 약국 찾기` 핵심 버튼. (고대비 텍스트 확보를 위해 굵은 흰색 텍스트 또는 `#23262C` 잉크 조합 기준 준수 — 18px Bold 화이트 또는 다크 텍스트 대비 확인)
- **Trust Blue (`#007AFF` / `{colors.trust-blue}`, Deep `#1C7ED6`):** `[실측]` `--swiper-theme-color: #007aff`. 전문의 면허 인증 마크, `처방전 즉시 전송 가능`, `야간/일요일 진료` 신뢰 배지.
- **Urgent Alert Red (`#FA5252`):** `[실측]` 1회. `대기 혼잡`, `처방 제한 의약품 주의` 알림에만 제한 사용.

### Dark Mode Adaptation (Night Telehealth Mode)
- 야간/소아 응급 진료 환경을 고려한 다크 모드에서는 `#14161A` 캔버스와 `#1E2128` 카드, `#2E333D` 보더를 적용하고 `#FD7E14` 오렌지와 `#339AF0` 블루의 채도를 보정해 어두운 침실에서도 눈부심 없이 접수할 수 있게 한다.

---

## 3. Typography Rules

### Font Family (`[실측]` `font_families`)
- **Primary UI & Medical Copy:** `"Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont, system-ui, sans-serif` (`[실측]` 37회 + 8회 = 45회). 의학 용어·용량(mg, mL)·복약 안내 문장의 균일한 자간과 가독성을 보장한다.
- **Iconography:** `Material Symbols Rounded` (`[실측]` 2회). 청진기, 약국, 시계, 체크 배지에 둥근 선형 아이콘을 사용한다.

### Type Scale (`[실측]` `font_sizes` 기반)

| Token | 실측 크기 (`[실측]` 빈도) | Weight | Line Height | 용도 |
|---|---|---|---|---|
| `{typography.display-xl}` | `36px` | `700` | `1.28` | 히어로 핵심 메시지(`대한민국 1위 비대면 진료`) |
| `{typography.headline}` | `24px` (2회) | `700` | `1.35` | 섹션 헤더(`900만이 선택한 비대면 진료`) |
| `{typography.section-title}` | `20px` (3회) | `700` | `1.40` | 진료 대기열·약국 비교 타이틀 |
| `{typography.card-title}` | `17px` (5회) | `700` | `1.40` | 전문의 이름·진료과목 카드 타이틀 |
| `{typography.body-md}` | `15px` (7회, 최다) | `400` | `1.55` | 증상 설명, 3단계 진료 안내 본문 |
| `{typography.body-sm}` | `13px` (6회) | `500` | `1.45` | 상단 증상 필(`소아청소년과`, `감기/독감`), 병원명 |
| `{typography.caption-xs}` | `12px` (5회) | `500` | `1.40` | 예상 대기시간(`3분`), 본인부담 진료비(`4,900원`) |
| `{typography.micro}` | `11px` (2회) | `600` | `1.30` | `일요일 진료`, `전문의` 상태 배지 |

### Principles
- **진료비·대기시간 정렬 (`tabular-nums`):** 대기 인원(`대기 2명`), 예상 시간(`약 4분`), 진료비(`4,900원`), 리뷰 평점(`4.9`)은 모두 `tabular-nums`로 고정해 필터 전환 시 레이아웃 점프를 막는다.
- **의학 문구 어절 보호:** `word-break: keep-all`을 적용해 병명이나 복약 주의사항이 어색하게 끊기지 않게 한다.

---

## 4. Component Stylings

### Top Navigation (`top-nav`)
- 좌측 `닥터나우 (Dr.Now)` 심볼 및 워드마크, 중앙 `[실측]` 증상 카테고리(`소아청소년과` | `감기/독감` | `인공눈물` | `탈모` | `여드름`), 우측 `비대면 진료 접수` 오렌지 CTA(`#FD7E14` / `#F76707`).

### Symptom Pill Selector & Telehealth Doctor Queue (`예시 데이터`)
- 사용자가 상단 또는 콘솔 내 **증상 필(`소아청소년과`, `감기/독감`, `인공눈물`, `탈모`, `여드름`)**을 클릭하면:
  - 해당 증상에 매칭되는 1~2명의 대기 전문의 카드(`전문의 인증 배지 #007AFF`, `예상 대기 시간`, `진료 방식: 화상/전화`, `예상 진료비 tabular-nums`, `근처 제휴 약국 조제 가능 여부`)가 실시간 필터링된다.
  - 각 카드는 `12px` 모서리(`#FFFFFF` + `1px solid #E2E6EB`), 내부 상태 박스는 `#EEF1F4`(`8px` 모서리)로 구성된다.
  - 접수 버튼을 누르면 3단계 트리아지 트래커(`① 증상 접수 → ② 전문의 진료 중 → ③ 약국 처방전 전송`)가 즉시 진행 상태를 시뮬레이션한다(`예시 데이터` 표기).

### Clinical Trust Showcase
- `./img/gen-telemed-tablet.jpg`(`AI 생성 이미지` 표기)로 비대면 원격 진료 태블릿 상담 장면을, `./img/med-clinic-lobby.jpg`로 오프라인 제휴 의료기관 및 약국 네트워크 신뢰 섹션을 뒷받침한다.

---

## 5. Layout Principles

### Spacing & Grid
- **Container Max Width:** `1240px`, 데스크톱 좌우 패딩 `24px`, 모바일 `16px`.
- **Hero + Live Queue Split:** 상단 히어로(`1.05fr : 0.95fr`)에서 바로 태블릿 비대면 진료 비주얼과 3단계 접수 요약을 보여주고, 중단 `1.2fr : 0.8fr` 영역에서 증상 필 필터 + 실시간 의사 대기열 + 처방전 트래커를 연결한다.

### Border Radius Scale (`[실측]` `border_radii`)
| 값 | 빈도 (`[실측]`) | 적용 대상 |
|---|---|---|
| `8px` (`--radius: .5rem`) | 3회 (최다) | 주요 CTA 버튼, 내부 상태 박스, 입력창 |
| `12px` | 2회 | 전문의 대기열 카드, 약국 안내 카드 |
| `10px / 16px` | 각 1회 | 미디어 프레임, 히어로 배너 |
| `100px` | 1회 | 증상 선택 필(Pill), 진료 상태 칩 |

---

## 6. Depth & Elevation

- **Clinical Flatness:** 과장된 다중 그림자 대신 `#FFFFFF` 카드와 `#EEF1F4` 트리아지 패널의 명도 대비, `1px solid #E2E6EB` 테두리로 청결한 위계를 잡는다.
- **Active Ring Focus:** 선택된 증상 필이나 전문의 카드는 `1.5px solid #FD7E14` 또는 `#007AFF` 포커스 링으로 시선 집중도를 높인다.

---

## 7. Do's and Don'ts

### Do
- `#FFFFFF` + `#EEF1F4` 클리니컬 베이스 위에 `#FD7E14`(행동)와 `#007AFF`(신뢰)의 역할 분담을 엄격히 지켜라.
- 증상 카테고리(`소아청소년과`, `감기/독감`, `인공눈물`, `탈모`, `여드름`)를 사용자가 1클릭으로 탐색할 수 있게 유지하라.
- 모든 진료 대기열·금액·약국 수치는 `예시 데이터(Sample dataset)`임을 명시하고 `tabular-nums`로 정렬하라.

### Don't
- 의료 플랫폼에 어두운 네온 그라데이션이나 과도한 장식 배지를 넣어 가벼운 쇼핑몰처럼 보이게 하지 마라.
- 오렌지(`#FD7E14`)와 빨강(`#FA5252`)을 한 카드 안에 마구 섞어 환자에게 불필요한 긴급 공포를 주지 마라.
- `gen-telemed-tablet.jpg` 이미지에 `AI 생성 이미지` 안내를 빠뜨리지 마라.

---

## 8. Responsive Behavior

| Breakpoint | Width | Key Changes |
|---|---|---|
| Desktop | `>= 1024px` | 히어로 2단 + 증상 필/의사 대기열·트래커 2열 분할 |
| Tablet | `768px ~ 1023px` | 대기열/트래커 1열 스택 전환, 3단계 프로세스 3열 유지 |
| Mobile | `<= 767px` (`390px` 검증) | 상단 증상 네비 가로 스크롤 또는 칩 랩핑, 증상 필 터치 영역 `>= 44px`, 의사 카드 내 CTA 전체 너비(`100%`) 확장 |

---

## 9. Agent Prompt Guide

### Quick Color Reference
- **Clinical Canvas:** `Pure White (#FFFFFF)`, `Clinical Gray (#EEF1F4)`, `Soft Surface (#F7F8FA)`
- **Ink & Border:** `Clinical Ink (#23262C)`, `Muted Gray (#5A606B)`, `Hairline (#E2E6EB)`
- **Triage & Trust:** `Triage Orange (#FD7E14 / #F76707)`, `Trust Blue (#007AFF / #1C7ED6)`, `Alert Red (#FA5252)`

### Example Component Prompts
- "Design a Dr.Now telehealth header on `#FFFFFF` with `1px solid #E2E6EB`, symptom nav links (`소아청소년과 | 감기/독감 | 인공눈물 | 탈모 | 여드름`) in `13px` Pretendard Variable, and a `#FD7E14` primary intake CTA (`8px` radius)."
- "Build an interactive Symptom Pill Selector (`100px` pill radius) filtering a live telehealth doctor queue (`예시 데이터`) with `#007AFF` board-certified badges, `#EEF1F4` wait-time blocks, and `tabular-nums` pricing."
- "Create a 3-step prescription fulfillment tracker (`진료 접수 → 전문의 연결 → 약국 처방전 전송`) using `#F76707` active indicators and `12px` rounded clinical cards."
