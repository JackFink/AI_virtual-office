---
id: kr-mob-kakaot
name: 스마트 배차 · 통합 이동 HUD (카카오 T 벤치마크)
tagline: 미드나잇 네이비(#202237) HUD와 카카오 옐로우(#FFCD00) 배차 액션, 액티브 루트 블루(#2C6EDB), 8px 크리스프 카드의 국내 MaaS 모빌리티 표준
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "mobility_travel"
benchmark_brand: "카카오 T (Kakao T)"
benchmark_platform: "국내 1위 MaaS 모빌리티 슈퍼앱"
benchmark_rank_note: "카카오모빌리티 공식 웹(kakaomobility.com) CSS 실측 및 카카오 T 앱 통합 이동 HUD UX 벤치마크"
domains:
  - 모빌리티·여행
  - MaaS 모빌리티
  - 배차·경로 HUD
tags:
  - design-theme
  - theme/kr-mob-kakaot
  - region/kr
  - type/brand-app
  - industry/mobility_travel
default_mode: light
custom_preview: true
font_display: "\"KakaoBig\", Pretendard, \"Noto Sans KR\", -apple-system, sans-serif"
font_body: "\"KakaoSmall\", Pretendard, \"Noto Sans KR\", -apple-system, sans-serif"
radius_card: 8px
radius_btn: 8px
border_width: 1px
shadow_card: "0 4px 16px rgba(32, 34, 55, 0.06)"
light_bg_base: "#F5F6F7"
light_bg_subtle: "#FFFFFF"
light_text_main: "#202237"
light_text_muted: "#5C6075"
light_border: "#E5E5E5"
light_primary: "#202237"
dark_bg_base: "#131524"
dark_bg_subtle: "#1C1F33"
dark_text_main: "#F8FAFC"
dark_text_muted: "#B4BCD0"
dark_border: "#2E3350"
dark_primary: "#FFCD00"
description: "카카오모빌리티(kakaomobility.com) 공식 CSS 실측 데이터와 카카오 T 앱의 실시간 배차 HUD 패턴을 통합한 MaaS 모빌리티 디자인 시스템. 미드나잇 네이비(#202237)의 탄탄한 도시 계기판 프레임 위에 카카오 옐로우(#FFCD00) 호출 버튼(어두운 네이비 잉크와 11.2:1 고대비)과 액티브 루트 블루(#2C6EDB) 경로 하이라이트, 그리고 라이트 그레이(#F5F6F7) 캔버스와 8px 크리스프 카드가 결합한다. 택시·대리·주차·KTX·셔틀을 하나의 목적지 플래너 안에서 원탭 전환하며 ETA, 거리, 예상 요금을 즉시 산출한다."
colors:
  midnight-navy: "#202237"
  kakao-yellow: "#FFCD00"
  kakao-yellow-hover: "#F2C200"
  route-blue: "#2C6EDB"
  route-blue-soft: "#EBF2FD"
  surface-canvas: "#F5F6F7"
  surface-card: "#FFFFFF"
  ink: "#202237"
  body: "#373A52"
  muted: "#5C6075"
  muted-gray: "#808080"
  hairline: "#E5E5E5"
  on-yellow: "#202237"
  on-navy: "#FFFFFF"
  on-blue: "#FFFFFF"
  eta-green: "#0F8F63"
  surge-coral: "#DC3545"
  canvas-dark: "#131524"
  surface-dark: "#1C1F33"
typography:
  eta-display:
    fontFamily: "\"KakaoBig\", Pretendard, \"Noto Sans KR\", sans-serif"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.025em"
  hud-title:
    fontFamily: "\"KakaoBig\", Pretendard, \"Noto Sans KR\", sans-serif"
    fontSize: 26px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.02em"
  section-title:
    fontFamily: "\"KakaoBig\", Pretendard, \"Noto Sans KR\", sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: "-0.015em"
  card-title:
    fontFamily: "\"KakaoBig\", Pretendard, \"Noto Sans KR\", sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "-0.01em"
  body-md:
    fontFamily: "\"KakaoSmall\", Pretendard, \"Noto Sans KR\", sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: "0"
  body-sm:
    fontFamily: "\"KakaoSmall\", Pretendard, \"Noto Sans KR\", sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.45
    letterSpacing: "0"
  micro-meta:
    fontFamily: "\"KakaoSmall\", Pretendard, \"Noto Sans KR\", sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: "0"
rounded:
  none: 0px
  xs: 4px
  sm: 8px
  md: 12px
  full: 50%
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  section: 48px
components:
  hud-header:
    backgroundColor: "{colors.midnight-navy}"
    textColor: "{colors.on-navy}"
    height: 64px
  mode-tab-chip:
    backgroundColor: "{colors.surface-card}"
    activeBackground: "{colors.midnight-navy}"
    activeText: "{colors.kakao-yellow}"
    rounded: "{rounded.sm}"
    height: 44px
  crisp-service-card:
    backgroundColor: "{colors.surface-card}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.sm}"
    padding: 16px
  btn-kakao-call:
    backgroundColor: "{colors.kakao-yellow}"
    textColor: "{colors.on-yellow}"
    rounded: "{rounded.sm}"
    height: 48px
  route-polyline:
    strokeColor: "{colors.route-blue}"
    strokeWidth: 4px
---

# 스마트 배차 · 통합 이동 HUD (`kr-mob-kakaot`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P2 (Multi-Modal Mobility HUD + Live Route Planner)`
- **벤치마크 원본:** **카카오 T (Kakao T)** (`[실측]` `https://www.kakaomobility.com`, HTTP `200`, `85,720 bytes`)
- **서체 자산 실측 (`[실측]`):** `https://t1.kakaocdn.net/kakaomobility/fonts/kakao.css` (`KakaoBig`, `KakaoSmall`, `Kakao`, fallback `Noto Sans KR`)

---

## 1. Visual Theme & Atmosphere

카카오모빌리티 및 카카오 T의 디자인 시스템은 **"복잡한 도시 이동 데이터를 즉각 행동 가능한 계기판(HUD)으로 압축하는 명쾌함"**을 지향한다. `[실측]` `kakaomobility.com` CSS 추출 결과, 전체 팔레트가 단 6종의 핵심 Hex(`#FFCD00`, `#E5E5E5`, `#808080`, `#2C6EDB`, `#F5F6F7`, `#202237`)로 극도로 단정하게 정제되어 있으며, 모서리 반경 역시 `8px`(4회)과 `4px`(1회), `50%`(1회) 중심으로 직선적이고 실용적인 **크리스프 카드(Crisp Card)** 문법을 사용한다.

이 시스템의 힘은 3가지 색의 명확한 직무 분담에 있다:
1. **미드나잇 네이비(`#202237`):** 내비게이션 HUD, 지도 패널 프레임, 최상위 숫자 타이포의 뼈대를 잡는다.
2. **카카오 옐로우(`#FFCD00`):** 호출 확정, 빠른 배차 시작 등 사용자가 누를 최종 행동 버튼에만 점등한다(글자는 반드시 `#202237` 어두운 네이비를 사용해 `11.2:1`의 고대비를 확보한다).
3. **액티브 루트 블루(`#2C6EDB`):** 지도 위 이동 경로선, 출발·도착 연결 궤적, 현재 선택된 차량/열차 옵션을 실시간으로 지시한다.

**Key Characteristics:**
- **초압축 6색 팔레트 (`[실측]`):** `#FFCD00`(8회), `#E5E5E5`(8회), `#808080`(5회), `#2C6EDB`(1회), `#F5F6F7`(1회), `#202237`(1회). 불필요한 장식색이 없다.
- **8px 크리스프 지오메트리 (`[실측]`):** 과도한 24px 둥근 모서리를 쓰지 않고 `8px` 모서리로 지도·리스트·요금 카드가 자로 잰 듯 맞물린다.
- **대형 ETA & 요금 계기판 (`[실측]` `40px` / `30px` / `26px`):** 주행 중이나 보행 중에도 1초 만에 파악할 수 있도록 도착 예정 시각(ETA)과 거리를 대형 수치로 키운다.
- **원탭 멀티모달 전환:** `택시 | 대리 | 주차 | KTX | 셔틀` 5개 이동 수단을 동일 출발·도착지 상태 그대로 즉시 전환해 비교한다.

---

## 2. Color Palette & Roles

### Core MaaS Palette (`[실측]` `top_hexes`)
- **Kakao Yellow (`#FFCD00`, 8회 실측):** 호출하기/예약하기 메인 CTA 버튼, 활성 HUD 아이콘 배지. 절대 흰 글씨를 올리지 않고 `#202237` 잉크와 조합한다(`11.2:1` WCAG AAA).
- **Midnight Navy (`#202237`, 1회 실측):** 상단 이동 HUD 헤더, 주요 헤드라인, 옐로우 버튼 위 텍스트, 선택된 모드 탭 배경.
- **Active Route Blue (`#2C6EDB`, 1회 실측):** 지도 위 주행 경로(Polyline), 실시간 이동 거리·소요시간 배지, 선택된 호출 옵션 테두리(`#FFFFFF` 텍스트 대비 `5.1:1`).
- **HUD Surface Gray (`#F5F6F7`, 1회 실측):** 기본 페이지 캔버스 및 경로 입력창 배경.
- **Crisp Hairline (`#E5E5E5`, 8회 실측):** `1px` 카드 외곽선, 요금·옵션 구분선.
- **Neutral Meta (`#808080`, 5회 실측 / 보정 본문 보조 `#5C6075`):** 부가 안내, 거리·시간 서브 텍스트(`#FFFFFF` 대비 `5.9:1` 확보를 위해 텍스트에는 `#5C6075` 권장, `#808080`은 아이콘·비활성 표식 위주).

### Semantic Indicators
- **Route Soft Tint (`#EBF2FD`):** 선택된 호출 수단 카드 배경 틴트.
- **Dispatch Fast Green (`#0F8F63`):** 빠른 배차 가능, 주차장 여유(`여유 42면`).
- **Peak Surge Coral (`#DC3545`):** 출퇴근 피크 할증, KTX 매진 임박 배지.

### Dark Mode Adaptation (Night Driving HUD)
- 야간 주행 및 저조도 환경에서는 `#131524` 딥 캔버스 + `#1C1F33` 카드 + `#202237` 지도 패널 위에 `#FFCD00` 호출 버튼(`#202237` 텍스트)과 `#60A5FA` 야간 경로선을 배치해 눈부심을 차단한다.

---

## 3. Typography Rules

### Font Family (`[실측]` `font_families`)
- **Display & Headings:** `"KakaoBig", Pretendard, "Noto Sans KR", -apple-system, sans-serif` (3회 실측 — 굵은 수치와 이동 수단명 전달).
- **Body & Micro UI:** `"KakaoSmall", Pretendard, "Noto Sans KR", -apple-system, sans-serif` (3회 실측 — 요금 내역, 정류장/출구명 가독성 최적화).

### Hierarchy (`[실측]` `font_sizes` 기반)

| 역할 | 크기 | 굵기 | 행간 | 용도 |
|---|---|---|---|---|
| ETA Display | `30px`~`40px` | `700` | `1.15` | `[실측]` 40px/30px — 예상 도착 시간(`14:28 도착`, `24분`) |
| Route Header | `22px`~`26px` | `700` | `1.30` | `[실측]` 26px/22px — 출발지 → 도착지 요약 타이틀 |
| Vehicle / Fare | `18px` | `600` | `1.35` | `[실측]` 18px(5회) — `카카오 T 블루`, `₩21,400` |
| Body & Tab | `16px` | `500` | `1.50` | `[실측]` 최다 빈도(17회) — 이동 수단 탭, 입력 필드 |
| Option Detail | `14px` | `400` | `1.45` | `[실측]` 14px(9회) — 차량 설명, 예상 배차 시간 |
| Badge / Sub-meta | `12px` | `500` | `1.35` | `[실측]` 12px(9회) — 거리(`14.8km`), 톨게이트 안내 |

### Principles
- **실시간 계기판 숫자(`tabular-nums`):** ETA, 남은 분(`4분 후 도착`), 거리(`14.8 km`), 예상 요금(`₩21,400`)에 모두 `tabular-nums`를 적용해 탭 전환 시 레이아웃 흔들림이 없게 한다.

---

## 4. Component Stylings

### Multi-Modal Mode Switcher (`택시 | 대리 | 주차 | KTX | 셔틀`)
- 수평 5분할(모바일 가로 스크롤) 탭으로 구성하며, 높이 `44px` 이상, 모서리 `8px` (`{rounded.sm}`).
- 활성 탭은 `#202237` 배경에 `#FFCD00` 아이콘·포인트 또는 `#2C6EDB` 2px 하단 액티브 바로 즉각 식별된다.

### Live Route & ETA Map Canvas
- `#202237` 다크 네이비 도시 그리드 배경(또는 라이트 모드 소프트 지도 캔버스) 위에 `#2C6EDB` 4px 경로 라인과 출발(`S`)·도착(`E`) 핀을 SVG로 구현하고, 우측 또는 하단에 ETA·거리·통행료 요약 HUD 배지를 띄운다.

### Vehicle / Service Option Cards (`8px` Crisp Cards)
- 흰색(`#FFFFFF`) 바탕, `1px solid #E5E5E5` 테두리, `8px` 모서리. 선택된 옵션은 `1.5px solid #2C6EDB` 테두리와 `#EBF2FD` 배경으로 강조되며, 하단 고정 바의 `#FFCD00` 호출 버튼 텍스트(`카카오 T 블루 호출하기` / `KTX 좌석 예매하기`)가 선택 수단에 맞춰 동적으로 바뀐다.

---

## 5. Layout Principles

### Spacing & Grid
- **Max Width:** `1200px` 중앙 HUD 레이아웃. 데스크톱에서는 좌측 **경로 지도 & 실시간 HUD(7fr)** + 우측 **멀티모달 플래너 & 옵션 선택 패널(5fr)** 2단 스플릿, 모바일에서는 상단 지도 HUD → 하단 이동 수단·옵션 시트 순서의 앱 네이티브 흐름을 따른다.
- **Padding:** 카드 내부 `16px` (`--spacing-md`), 요소 간격 `8px`~`12px`.

### Border Radius Scale (`[실측]` `border_radii`)
| 값 | 빈도 (`[실측]`) | 적용 대상 |
|---|---|---|
| `8px` | 4회 | 모든 서비스 카드, 호출 버튼, 경로 입력 박스, 모드 탭 |
| `4px` | 1회 | 피크 할증/배차 빠름 마이크로 배지 |
| `50%` | 1회 | 출발·도착 지도 핀, 차량 위치 마커 |

---

## 6. Depth & Elevation

- **Crisp Border over Heavy Blur:** 카드들은 `#F5F6F7` 바닥 위 `#FFFFFF` + `1px solid #E5E5E5`로 깔끔하게 분리되며, 지도 위 부유하는 ETA 배지와 하단 호출 액션 바에만 `0 6px 20px rgba(32, 34, 55, 0.14)` 그림자를 사용한다.

---

## 7. Do's and Don'ts

### Do
- **옐로우 위 다크 잉크 고수:** `#FFCD00` 버튼 텍스트는 항상 `#202237`로 지정해 `11.2:1` 가독성을 확보하라.
- **경로 색상 일관성:** 지도 경로선과 선택된 호출 옵션의 활성 테두리를 `#2C6EDB`로 통일해 공간과 조작을 시각적으로 연결하라.
- **즉시 비교 가능한 ETA·거리·요금:** `택시 | 대리 | 주차 | KTX | 셔틀` 전환 시 매번 동일한 위치에 ETA와 예상 요금이 갱신되도록 고정 슬롯을 유지하라.

### Don't
- **옐로우 위 흰 글씨 사용 금지:** `#FFFFFF` on `#FFCD00`은 대비가 `1.5:1` 미만으로 심각한 접근성 결함이다.
- **과도한 둥근 모서리 금지:** 카카오모빌리티 실측 토큰인 `8px`의 단정한 크리스프 감각을 `24px` 둥근 버블로 흐리지 않는다.

---

## 8. Responsive Behavior

| 브레이크포인트 | 폭 | 레이아웃 변화 |
|---|---|---|
| Mobile | `< 768px` | 상단 컴팩트 출발·도착 바 → `220px` 높이 인터랙티브 경로 SVG HUD → 5종 이동 수단 가로 탭 → 옵션 리스트 & 하단 고정 `#FFCD00` 호출 바. |
| Tablet | `768px ~ 1040px` | 지도 HUD와 플래너 패널 비율 `1:1` 조정. |
| Desktop | `>= 1041px` | `1200px` 컨테이너 내 좌측 경로 HUD(58%) + 우측 멀티모달 플래너(42%) 대시보드. |

- **터치 타겟:** 모드 탭, 프리셋 경로 버튼, 차량 옵션 행, 최종 호출 버튼 모두 `44px`~`52px` 높이로 원핸드 엄지 조작에 최적화한다.

---

## 9. Agent Prompt Guide

### Quick Color Reference
- **HUD & Primary:** `Midnight Navy (#202237)`, `Kakao Yellow (#FFCD00)`
- **Route & Active:** `Active Route Blue (#2C6EDB)`, `Soft Route Tint (#EBF2FD)`
- **Surface & Border:** `Canvas Gray (#F5F6F7)`, `Card White (#FFFFFF)`, `Hairline (#E5E5E5)`, `Muted Meta (#5C6075)`

### Example Component Prompts
- "Create a multi-modal MaaS trip planner with a `#202237` Midnight Navy HUD header, a `#F5F6F7` canvas, and 5 crisp `8px`-radius mode tabs (`택시 | 대리 | 주차 | KTX | 셔틀`) that dynamically update an interactive `#2C6EDB` SVG route map, `40px` `tabular-nums` ETA readout, distance, and estimated fare."
- "Design crisp `8px`-radius dispatch option cards on `#FFFFFF` with `1px solid #E5E5E5` borders (highlighted with `#2C6EDB` when selected) and a full-width `#FFCD00` Kakao Yellow CTA button using `#202237` text for maximum contrast."
