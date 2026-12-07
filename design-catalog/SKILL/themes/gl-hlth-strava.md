---
id: gl-hlth-strava
name: Strava — 블레이즈 오렌지 애슬레틱 텔레메트리 (Strava 벤치마크)
tagline: 시그니처 블레이즈 오렌지(#FC5200, 41회 실측)와 고대비 라이트 CTA(#C23E00), 스톤·차콜(#F2F2F0/#21211F/#43423F) 계기판, Noto Sans Condensed 굵은 구간 수치로 설계한 글로벌 스포츠 퍼포먼스 시스템
catalog_track: "benchmark"
region: "global"
page_type: "brand-app"
industry_group: "healthcare_lifestyle"
benchmark_brand: "Strava"
benchmark_platform: "글로벌 러닝·사이클링·하이킹 퍼포먼스 플랫폼"
benchmark_rank_note: "Strava 공식 웹(strava.com, HTTP 200 · 349,261B) CSS 실측 텔레메트리 기반 단일 브랜드 디자인 시스템"
domains:
  - 헬스케어·라이프
  - 러닝·사이클 퍼포먼스
  - 구간 데이터 HUD
tags:
  - design-theme
  - theme/gl-hlth-strava
  - region/global
  - type/brand-app
  - industry/healthcare_lifestyle
default_mode: light
custom_preview: true
version: telemetry-2026
font_display: "\"Noto Sans Condensed\", \"Barlow Condensed\", Pretendard, sans-serif"
font_body: "\"Noto Sans\", Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 8px
radius_btn: 4px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F2F2F0"
light_text_main: "#21211F"
light_text_muted: "#43423F"
light_border: "#E0E0DE"
light_primary: "#C23E00"
dark_bg_base: "#141413"
dark_bg_subtle: "#21211F"
dark_text_main: "#FAFAFA"
dark_text_muted: "#B0AEA8"
dark_border: "#3B3B37"
dark_primary: "#FF8E57"
description: "Strava 공식 웹사이트(https://www.strava.com, 349,261B) 실측 텔레메트리 기반 단일 브랜드 애슬레틱 디자인 시스템. 블레이즈 오렌지(#FC5200, 41회 최다 실측)와 WCAG AA 고대비 오렌지(#C23E00), 차콜(#43423F 29회 / #21211F 23회), 스톤 그레이(#F2F2F0 14회 / #E0E0DE 20회), 루트 블루(#0060D0 6회) 위에 Noto Sans Condensed 굵은 페이스·심박 존(Z1~Z5)·고도 프로파일을 4px~8px 각진 패널로 전개한다."
colors:
  primary: "#FC5200"
  primary-accessible: "#C23E00"
  on-primary-dark: "#181816"
  on-primary-safe: "#FFFFFF"
  canvas: "#FFFFFF"
  canvas-athletic: "#F7F7FA"
  surface-stone: "#F2F2F0"
  surface-subtle: "#FAFAFA"
  ink: "#21211F"
  ink-charcoal: "#43423F"
  ink-muted: "#64635E"
  ink-ash: "#918E89"
  hairline: "#E0E0DE"
  zone-z1: "#918E89"
  zone-z2: "#129398"
  zone-z3: "#68B647"
  zone-z4: "#D99B00"
  zone-z5: "#DF2626"
  route-blue: "#0060D0"
  dark-canvas: "#141413"
  dark-surface: "#21211F"
  dark-elevated: "#2C2C29"
  dark-border: "#3B3B37"
  dark-primary: "#FF8E57"
typography:
  display-metric:
    fontFamily: "\"Noto Sans Condensed\", \"Barlow Condensed\", Pretendard, sans-serif"
    fontSize: 64px
    fontWeight: 800
    lineHeight: 0.95
    letterSpacing: -0.02em
    fontVariantNumeric: tabular-nums
  display-hero:
    fontFamily: "\"Noto Sans Condensed\", \"Barlow Condensed\", Pretendard, sans-serif"
    fontSize: 48px
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: -0.015em
  heading-lg:
    fontFamily: "\"Noto Sans\", Pretendard, sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: -0.015em
  heading-md:
    fontFamily: "\"Noto Sans\", Pretendard, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.01em
  card-title:
    fontFamily: "\"Noto Sans\", Pretendard, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: -0.005em
  body-md:
    fontFamily: "\"Noto Sans\", Pretendard, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  body-sm:
    fontFamily: "\"Noto Sans\", Pretendard, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.45
    letterSpacing: 0
  telemetry-label:
    fontFamily: "\"Noto Sans Condensed\", Pretendard, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0.06em
rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 8px
  lg: 12px
  pill: 9999px
  circle: 50%
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 72px
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline}"
    height: 64px
  button-blaze:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    minHeight: 44px
    padding: "0 20px"
  button-blaze-safe:
    backgroundColor: "{colors.primary-accessible}"
    textColor: "{colors.on-primary-safe}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    minHeight: 44px
    padding: "0 20px"
  telemetry-panel:
    backgroundColor: "{colors.canvas}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.sm}"
    padding: "20px"
  zone-bar:
    backgroundColor: "{colors.surface-stone}"
    rounded: "{rounded.xs}"
    height: 10px
---

# Strava — 블레이즈 오렌지 애슬레틱 텔레메트리 (`gl-hlth-strava`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P8` (Athletic Telemetry HUD + Activity Zone & Elevation Profile)
- **권역 · 유형:** 해외 (Global) · 스포츠 피트니스 플랫폼 · 단일 브랜드 퍼포먼스 텔레메트리
- **벤치마크 기준 기업:** **Strava** — `https://www.strava.com` (`[실측]` HTTP `200` · HTML `349,261 bytes`)
- **실측 네비게이션 (`[실측]` `nav_items`):** `Running` · `Cycling` · `Walking` · `Features` · `Maps` · `Challenges` · `Subscription`
- **실측 주요 헤딩 (`[실측]` `headings`):** `Top Sports` · `Community-Powered Motivation` · `Join for the tracking, stay for the community.` · `Explore our features.` · `Feature highlight: Beacon.`

---

## 1. Visual Theme & Atmosphere

Strava(`https://www.strava.com`)의 디자인 언어는 장식적인 그라데이션이나 과도한 라운드 카드를 덜어내고 **기록·페이스·고도·심박 존(Zone 1~5) 데이터를 즉각 판독하게 만드는 고대비 애슬레틱 계기판(Athletic Telemetry Canvas)**이다. `[실측]` CSS 분석에서 **`#FC5200` Strava Blaze Orange가 41회로 압도적 1위**를 기록했으며, **`#43423F`(29회)**, **`#FFFFFF`(27회)**, **`#21211F`(23회)**, **`#E0E0DE`(20회)**, **`#F2F2F0`(14회)**의 단단한 스톤·차콜 무채색과 **`#0060D0` Route Blue(6회)**가 계기판의 위계를 완성한다.

타이포그래피는 **`Noto Sans Condensed`**와 **`Noto Sans`** 스택이 주도한다. 응축형(Condensed) 볼드 메트릭은 러너와 사이클리스트가 이동하는 순간에도 거리(`78.4 km`)와 페이스(`4:12 /km`)를 0.3초 안에 읽을 수 있게 설계되었다. 모서리는 `4px`과 `8px` 위주의 단단하고 각진 패널을 채택해 스포츠 기어의 정밀한 기계적 감각을 전달한다.

**핵심 디자인 특징 (`[실측]` 근거):**
- **Blaze Orange (`#FC5200`) + WCAG AA 고대비 오렌지 (`#C23E00`):** `#FC5200`(41회)이 고도 곡선, KOM/PR 구간 마커, 활성 챌린지 바를 지배하며, 흰색 텍스트가 올라가는 `light_primary` CTA 버튼과 소형 텍스트에는 `#C23E00`(`#FFFFFF` 대비 `5.27:1` AA)을 적용한다.
- **Condensed Bold Telemetry (`[실측]`):** `Noto Sans Condensed` 계열의 좁고 높은 숫자 조형과 `tabular-nums` 정렬로 분/km 페이스, 상승 고도(`+1,420m`), 심박 존 백분율을 일렬로 고정한다.
- **`4px ~ 8px` 각진 패널 체계 (`[실측]`):** `--border-radius-sm: 4px`, `--border-radius-md: 8px` 중심의 타이트한 계기판 프레임으로 불필요한 여백 낭비 없이 텔레메트리 밀도를 높인다.
- **루트 블루(`#0060D0`, 6회) & 심박 존 컬러:** Beacon 실시간 위치 공유와 지도 루트 경로에 `#0060D0`을, 심박 존(Z1~Z5) 인디케이터에 시맨틱 5단 컬러를 사용한다.

---

## 2. Color Palette & Roles

> `[실측]` 출처: `https://www.strava.com` (`349,261B` 실측 컬러 분포 기반)

### Blaze Orange & Contrast Discipline
- **Blaze Orange (`#FC5200` / `{colors.primary}`):** `[실측]` 41회(1위). Strava 고유의 브랜드 에너지를 상징하며 고도 그래프 라인, PR/KOM 배지, 강조 테두리에 사용한다.
  - **WCAG AA 대비 설계 주의:** `#FC5200` 위에 흰색(`#FFFFFF`)을 올리면 명도 대비가 `3.32:1`로 대형 제목이나 그래픽 요소에만 적합하다. 따라서 본 시스템에서는 **`#FC5200` 배지 위에 `#181816` 딥 차콜 텍스트(`5.37:1` AA)**를 쓰거나, 흰색 텍스트가 필요한 `light_primary` CTA·소형 라벨에는 **`#C23E00` (`{colors.primary-accessible}`, `#FFFFFF` 대비 `5.27:1` AA)**을 사용한다.
- **Route & Beacon Blue (`#0060D0`):** `[실측]` 6회. 지도 루트 트랙(`Maps`), 실시간 안전 위치 공유(`Feature highlight: Beacon.`)와 보조 액션에 사용한다. (`#FFFFFF` 대비 `5.86:1` AA)

### Charcoal, Stone & Telemetry Zones (`[실측]` `top_hexes`)
| 토큰 | HEX | 실측 빈도 (`[실측]`) | 역할 |
|---|---|---|---|
| `{colors.ink}` | `#21211F` | 23회 | 헤드라인, 주요 수치(`78.4 km`), 다크 텔레메트리 패널 배경 |
| `{colors.ink-charcoal}` | `#43423F` | 29회 | 내비게이션 링크(`Running`, `Cycling`), 본문 텍스트, 구간 테이블 데이터 (`#FFFFFF` 대비 `10.05:1` AAA) |
| `{colors.ink-muted}` | `#64635E` | 12회 | 단위 표기(`/km`, `bpm`, `m`), 보조 설명 (`#FFFFFF` 대비 `6.04:1` AA) |
| `{colors.hairline}` | `#E0E0DE` | 20회 | 1px 계기판 그리드 보더, 스플릿 테이블 구분선 |
| `{colors.surface-stone}` | `#F2F2F0` | 14회 | 비활성 탭, 존 바 트랙, KPI 타일 배경 |
| `{colors.canvas}` | `#FFFFFF` | 27회 | 데이터 패널 및 상단 내비게이션 표면 |
| `{colors.route-blue}` | `#0060D0` | 6회 | 루트 맵 경로선, Beacon 안전 위치 추적 링크 |

### Dark Mode Adaptation (`Night Track HUD`)
- 다크 모드 전환 시 `#141413` 캔버스와 `#21211F` 패널, `#3B3B37` 보더를 적용하고 `#FF8E57`(`#141413` 대비 `8.13:1` AAA) 하이라이트와 `#FC5200` 그래프 라인으로 야간 러닝·트랙 모드 시인성을 확보한다.

---

## 3. Typography Rules

### Font Family (`[실측]` `font_families`)
- **Metric & Display (`[실측]`):** `"Noto Sans Condensed"`, `"Barlow Condensed"`, `"Pretendard"`, sans-serif.
- **Body & Korean UI (`[실측]`):** `"Noto Sans"`, `"Pretendard"`, `-apple-system, BlinkMacSystemFont, sans-serif`. (로컬 프리뷰 환경에서는 `./_local-fonts.css` 단일 폰트 매핑을 준수한다.)

### Type Scale (`[실측]` 기반)
| Token | 크기 | Weight | Line Height | 용도 |
|---|---|---|---|---|
| `{typography.display-metric}` | `64px` | `800` | `0.95` | 주간 총 거리(`78.4 km`), 히어로 핵심 기록 |
| `{typography.display-hero}` | `48px` | `800` | `1.05` | 페이지 메인 슬로건, 섹션 대제목 |
| `{typography.heading-lg}` | `32px` | `700` | `1.18` | 액티비티 리포트 헤더(`Top Sports`, `Weekly Zone`) |
| `{typography.heading-md}` | `24px` | `700` | `1.25` | 페이스/고도 카드 수치(`4:12 /km`), Beacon 강조 |
| `{typography.card-title}` | `18px` | `700` | `1.35` | 챌린지 카드 제목, 구간별 스플릿 헤더 |
| `{typography.body-md}` | `16px` | `400` | `1.55` | 피드 설명, 기능 소개 본문 |
| `{typography.body-sm}` | `14px` | `500` | `1.45` | GNB 메뉴(`Running`, `Cycling`, `Walking`), 탭 버튼 |
| `{typography.telemetry-label}` | `12px` | `700` | `1.25` | `AVG PACE`, `ELEV GAIN`, `ZONE 1~5` 대문자 라벨 |

### Numeric & Alignment Discipline
- 모든 거리·페이스·고도·심박수 수치는 `font-variant-numeric: tabular-nums`로 고정해 스포츠 종목(`Running` ↔ `Cycling` ↔ `Walking`)을 전환해도 컬럼 폭이 흔들리지 않는다.

---

## 4. Layout & Spacing System

- **Container Max Width:** `1280px`, 좌우 패딩 `24px`(데스크톱) / `16px`(모바일).
- **Athletic HUD Split:** 히어로는 좌측 텔레메트리 요약(`1.1fr`) + 우측 퍼포먼스 액션 포토(`./img/gen-endurance-cyclist-dawn.jpg`, `"AI 생성 이미지"`, `0.9fr`)로 배치해 현장감과 데이터를 동시에 전달한다.
- **Route & Trail Map Strip:** `./img/jeju-seongsan.jpg`와 `./img/jeju-forest.jpg`를 루트 히트맵·챌린지 프리뷰로 병치해 지역 코스와 고도 상승량을 직관적으로 탐색한다.
- **KPI Strip:** 4열(`repeat(4, minmax(0, 1fr))`) 균등 그리드로 주간 거리, 상승 고도, 이동 시간, 평균 심박을 조망한다(`768px` 이하에서는 2×2 그리드).
- **Breakpoints:** Desktop `>= 1200px` · Tablet `768px ~ 1199px` · Mobile `<= 767px`. 모바일에서도 모든 스포츠 탭과 스플릿 행 선택 버튼은 최소 `44px` 높이를 유지한다.

---

## 5. Elevation, Depth & Surface Worlds

- **Level 0 (Canvas):** `#F7F7FA` / `#FFFFFF` 배경 위에 여백과 `1px solid #E0E0DE` 실선으로 구획.
- **Level 1 (Data Panel):** `#FFFFFF` 순백 패널 (`border-radius: 4px ~ 8px`, `1px solid #E0E0DE`). 차트, 스플릿 테이블, 챌린지 카드에 적용.
- **Level 2 (Charcoal Telemetry Strip):** `#21211F` 다크 블록을 Beacon 안전 섹션이나 실시간 페이스 요약 바에 교차 배치해 시각적 집중도를 높인다.

---

## 6. Shapes & Border Radius Scale

| Token | 값 | 적용 대상 |
|---|---|---|
| `{rounded.xs}` | `2px` | 심박 존(Z1~Z5) 세그먼트 막대, 스플릿 인디케이터 |
| `{rounded.sm}` | `4px` | 기본 버튼(`Subscription`), 스포츠 필터 탭, 텔레메트리 패널 |
| `{rounded.md}` | `8px` | 피처 카드(`Beacon`), 히어로 이미지 컨테이너 |
| `{rounded.circle}` | `50%` | 선수 아바타, 고도 그래프 인터랙티브 포인트 마커 |

---

## 7. Component Specifications

### Navigation (`top-nav`)
- 좌측 `STRAVA` 볼드 워드마크, 중앙 실측 GNB(`Running`, `Cycling`, `Walking`, `Features`, `Maps`, `Challenges`, `Subscription` 기반 4개 프리뷰 뷰포트 전환 포함), 우측 `Subscription` 보조 버튼과 `Challenges` 고대비 CTA(`#C23E00`, `4px` 곡률).

### Interactive Weekly Activity Zone / Pace & Elevation Profile (`Sample dataset`)
- **종목 전환 탭:** `Running (18.2 km)` / `Cycling (64.5 km)` / `Walking (12.8 km)` 전환 시 전체 텔레메트리 수치가 즉시 재계산된다.
- **SVG 고도 & 페이스 프로파일:** X축 거리 구간(`KM 1` ~ `KM 5`)별 고도 영역(`#FC5200` 16% 채움 + `3px` `#FC5200` 스트로크)과 페이스 추이를 그린다. 사용자가 구간 마커를 클릭하면 해당 구간의 `페이스(/km)`, `고도(m)`, `심박(bpm)`이 상단 인스펙터에 즉시 고정 표시된다.
- **Heart Rate Zones (Zone 1 ~ Zone 5):** 각 심박 존의 체류 시간(`min`)과 비중(`%`)을 수평 막대로 시각화하고, 특정 존을 클릭하면 해당 구간에 해당하는 스플릿이 강조된다.

### Feature Highlight & Route Maps
- `Feature highlight: Beacon.` 다크 차콜(`#21211F`) 배너와 `#0060D0` 루트 블루 링크, `Top Sports` 3열 챌린지 카드 및 `./img/jeju-seongsan.jpg` · `./img/jeju-forest.jpg` 코스 프리뷰로 공동체 동기부여를 완결한다.

---

## 8. Interactive Patterns & Motion

- **Crisp Telemetry Snap:** 탭 전환 및 구간 마커 클릭 시 `140ms cubic-bezier(0.2, 0, 0, 1)`의 빠르고 절도 있는 전환을 적용한다.
- **Chart Point Focus:** SVG 고도 마커에 `44×44px` 투명 히트 영역을 두어 모바일 터치로도 특정 km 구간을 오차 없이 선택할 수 있다.
- **Reduced Motion:** `prefers-reduced-motion: reduce` 설정 시 차트 경로 트랜지션을 즉시 스냅 처리한다.

---

## 9. Do's and Don'ts (Implementation Guardrails)

### Do
- `#FC5200` 블레이즈 오렌지, `#C23E00` 고대비 오렌지, `#FFFFFF`/`#F2F2F0` 캔버스, `#21211F`/`#43423F` 차콜, `#0060D0` 루트 블루, `4px~8px` 각진 패널 원칙을 지킨다.
- 모든 소형 버튼·링크 텍스트는 `4.5:1` 이상의 명도 대비(`#181816` on `#FC5200` 또는 `#FFFFFF` on `#C23E00`)를 확보한다.
- `gen-endurance-cyclist-dawn.jpg` 등 AI 생성 이미지에는 `"AI 생성 이미지"` 라벨을 명시하고 모든 활동 수치에 `tabular-nums`와 `Sample dataset` / `예시 데이터` 라벨을 병기한다.

### Don't
- `24px~100px` 둥근 버블 카드나 파스텔 그라데이션을 써서 웰니스/명상 앱처럼 보이게 만들지 않는다.
- 가짜 선수 후기나 타 브랜드(실내 사이클 스튜디오 등) 혼합 카피를 혼입하지 않는다.
- 가로 스크롤이 발생하는 와이드 스플릿 테이블을 모바일(`390px`)에 그대로 방치하지 않고 `overflow-x: auto` 또는 컴팩트 2열 그리드로 재배치한다.
