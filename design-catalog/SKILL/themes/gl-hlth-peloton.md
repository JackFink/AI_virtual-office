---
id: gl-hlth-peloton
name: Peloton — 옵시디언 스튜디오 · 카넬리안 레드 커넥티드 피트니스 (Peloton 벤치마크)
tagline: 스튜디오 옵시디언(#181A1D, 25회 실측)과 카넬리안 레드(#DF1C2F), 케이던스·아웃풋 스카이(#84B6E1, 14회), Inter·Barlow 타이포그래피로 구현한 실시간 스튜디오 리더보드 및 커넥티드 하드웨어 시스템
catalog_track: "benchmark"
region: "global"
page_type: "brand-app"
industry_group: "healthcare_lifestyle"
benchmark_brand: "Peloton"
benchmark_platform: "글로벌 커넥티드 피트니스 하드웨어 · 라이브 클래스 스튜디오"
benchmark_rank_note: "Peloton 공식 웹(onepeloton.com, HTTP 200 · 349,870B) CSS 실측 텔레메트리 기반 단일 브랜드 디자인 시스템"
domains:
  - 헬스케어·라이프
  - 커넥티드 피트니스
  - 라이브 스튜디오 HUD
tags:
  - design-theme
  - theme/gl-hlth-peloton
  - region/global
  - type/brand-app
  - industry/healthcare_lifestyle
default_mode: dark
custom_preview: true
version: telemetry-2026
font_display: "\"Inter\", \"Barlow\", \"Brandon Grotesque\", Pretendard, sans-serif"
font_body: "\"Inter\", Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 12px
radius_btn: 6px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F5F7F9"
light_text_main: "#181A1D"
light_text_muted: "#65666A"
light_border: "#DFE3E8"
light_primary: "#DF1C2F"
dark_bg_base: "#181A1D"
dark_bg_subtle: "#222529"
dark_text_main: "#FFFFFF"
dark_text_muted: "#B2B6BE"
dark_border: "#34383F"
dark_primary: "#FF5C6C"
description: "Peloton 공식 웹사이트(https://www.onepeloton.com, 349,870B) 실측 텔레메트리 기반 단일 브랜드 커넥티드 피트니스 디자인 시스템. 옵시디언 스튜디오(#181A1D 25회)와 서피스 차콜(#222529 5회) 다크 캔버스를 기본 모드로 채택하고, Peloton 카넬리안 레드(#DF1C2F, #FFFFFF 대비 4.83:1 AA / 다크 하이라이트 #FF5C6C, 5.81:1 AA)와 케이던스·아웃풋 스카이(#84B6E1 14회)를 통해 Bike+, Tread, Tread+ 하드웨어 라인업과 라이브 클래스 리더보드 계기판을 정밀하게 설계한다."
colors:
  primary: "#DF1C2F"
  primary-dark-text: "#FF5C6C"
  on-primary: "#FFFFFF"
  on-primary-dark: "#181A1D"
  studio-obsidian: "#181A1D"
  studio-surface: "#222529"
  studio-elevated: "#2C3036"
  cadence-sky: "#84B6E1"
  cadence-sky-light: "#1D5B94"
  canvas-light: "#FFFFFF"
  card-light: "#F5F7F9"
  ink-light: "#181A1D"
  ink-muted-light: "#65666A"
  border-light: "#DFE3E8"
  ink-dark: "#FFFFFF"
  ink-muted-dark: "#B2B6BE"
  border-dark: "#34383F"
typography:
  display-hero:
    fontFamily: "\"Inter\", \"Barlow\", \"Brandon Grotesque\", Pretendard, sans-serif"
    fontSize: 52px
    fontWeight: 700
    lineHeight: 1.06
    letterSpacing: -0.03em
  display-metric:
    fontFamily: "\"Inter\", \"Barlow\", Pretendard, sans-serif"
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: -0.02em
    fontVariantNumeric: tabular-nums
  heading-lg:
    fontFamily: "\"Inter\", \"Barlow\", Pretendard, sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: -0.02em
  heading-md:
    fontFamily: "\"Inter\", \"Barlow\", Pretendard, sans-serif"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.26
    letterSpacing: -0.015em
  body-md:
    fontFamily: "\"Inter\", Pretendard, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
  body-sm:
    fontFamily: "\"Inter\", Pretendard, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.45
  telemetry-label:
    fontFamily: "\"Inter\", Pretendard, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0.08em
rounded:
  xs: 4px
  sm: 6px
  md: 12px
  lg: 16px
  pill: 9999px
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
    backgroundColor: "#181A1D"
    textColor: "#FFFFFF"
    borderBottom: "1px solid #34383F"
    height: 64px
  button-carnelian:
    backgroundColor: "#DF1C2F"
    textColor: "#FFFFFF"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    minHeight: 44px
    padding: "0 20px"
  studio-panel:
    backgroundColor: "#222529"
    borderColor: "#34383F"
    rounded: "{rounded.md}"
    padding: "24px"
  leaderboard-row:
    backgroundColor: "#181A1D"
    borderColor: "#34383F"
    rounded: "{rounded.sm}"
    minHeight: 52px
---

# Peloton — 옵시디언 스튜디오 · 카넬리안 레드 커넥티드 피트니스 (`gl-hlth-peloton`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P8` (Studio Dark Hardware Lineup + Live Cadence/Resistance Leaderboard HUD)
- **권역 · 유형:** 해외 (Global) · 커넥티드 피트니스 플랫폼 · 스튜디오 라이브 텔레메트리
- **벤치마크 기준 기업:** **Peloton** — `https://www.onepeloton.com` (`[실측]` HTTP `200` · HTML `349,870 bytes`)
- **실측 주요 헤딩 (`[실측]` `headings`):** `The Peloton lineup` · `Bike+` · `Tread` · `Tread+`

---

## 1. Visual Theme & Atmosphere

Peloton(`https://www.onepeloton.com`)의 디지털 경험은 실제 뉴욕·런던 라이브 스튜디오의 암전된 조명과 무대 위의 붉은 플라이휠 광택을 화면에 그대로 이식한 **옵시디언 스튜디오(Obsidian Studio) 다크 UI**가 핵심이다. `[실측]` CSS 분석에서 **`#181A1D` Studio Obsidian이 25회**, **`#65666A` 스틸 그레이가 25회**, **`#FFFFFF`가 20회**, **`#84B6E1` Cadence/Output Sky가 14회**, **`#F5F7F9` 라이트 카드가 14회**, **`#222529` 다크 서피스가 5회** 관측되었으며, 시그니처 브랜드 포인트로 **Peloton Carnelian Red(`#DF1C2F`)**가 전체 액션과 플라이휠 저항 포인트를 지배한다.

**핵심 디자인 특징 (`[실측]` 근거):**
- **Obsidian Studio (`#181A1D` · `#222529`) 기본 다크 캔버스:** 스튜디오 화면과 하드웨어 24인치 HD 터치스크린 콕핏의 시각적 연속성을 위해 `default_mode: dark`를 기본값으로 사용한다.
- **Carnelian Red (`#DF1C2F`) + Dark Safe Coral (`#FF5C6C`):** 라이트 모드 버튼과 다크 모드 솔리드 CTA에서 `#DF1C2F` 배경 위 `#FFFFFF` 텍스트(`4.83:1` AA)를 확보하며, 어두운 `#181A1D` / `#222529` 배경 위 텍스트 강조에는 `#FF5C6C`(`5.81:1` / `5.13:1` AA)를 사용한다.
- **Cadence & Output Sky (`#84B6E1`, 14회):** 실시간 케이던스(RPM), 저항(%), 출력(Watts / kJ) 텔레메트리 게이지와 목표 존 범위를 표시해 카넬리안 레드와 차가운 계측 대비를 이룬다.
- **하드웨어 + 라이브 리더보드 결합:** `Bike+`, `Tread`, `Tread+` 라인업 탐색과 함께 라이브 클래스 필터 및 실시간 Output/Cadence/Resistance 리더보드 위젯을 제공한다.

---

## 2. Color Palette & Roles

> `[실측]` 출처: `https://www.onepeloton.com` (`349,870B` 실측 컬러 분포 기반)

| 토큰 | HEX | 실측 빈도 (`[실측]`) | 역할 & WCAG 검증 |
|---|---|---|---|
| `{colors.studio-obsidian}` | `#181A1D` | 25회 | 다크 기본 캔버스, 스튜디오 헤더·리더보드 행 배경 |
| `{colors.studio-surface}` | `#222529` | 5회 | 다크 모드 하드웨어 카드·텔레메트리 패널 배경 |
| `{colors.cadence-sky}` | `#84B6E1` | 14회 | 다크 모드 Output(W) / Cadence(RPM) 수치 (`#181A1D` 대비 `8.10:1` AAA) |
| `{colors.primary}` | `#DF1C2F` | 브랜드 핵심 | 라이트/다크 솔리드 CTA 배경 (`#FFFFFF` 대비 `4.83:1` AA) |
| `{colors.primary-dark-text}` | `#FF5C6C` | 다크 AA | 다크 배경(`#181A1D`) 위 텍스트·활성 태그 (`5.81:1` AA) |
| `{colors.canvas-light}` | `#FFFFFF` | 20회 | 라이트 모드 캔버스, 다크 모드 기본 본문 텍스트 |
| `{colors.card-light}` | `#F5F7F9` | 14회 | 라이트 모드 하드웨어·클래스 카드 표면 |
| `{colors.ink-muted-light}` | `#65666A` | 25회 | 라이트 모드 보조 메타데이터 (`#FFFFFF` 대비 `5.73:1` AA) |

---

## 3. Typography Rules

- **Display & UI:** `"Inter"`, `"Barlow"`, `"Brandon Grotesque"`, `"Pretendard"`, sans-serif (`./_local-fonts.css` 단일 로드).
- **Tabular Telemetry:** Output(`W`), Total Output(`kJ`), Cadence(`RPM`), Resistance(`%`), Pace(`mph` / `km/h`) 등 모든 실시간 계측 수치는 `font-variant-numeric: tabular-nums`로 고정한다.
- **Type Scale:** Hero `52px` (`700`, `-0.03em`) · Section `32px` (`700`) · Metric Readout `48px` (`700`) · Card Title `24px` (`600`) · Body `16px` (`400`) · Label `12px` (`700`, uppercase `0.08em`).

---

## 4. Layout, Elevation & Shapes

- **Container Max Width:** `1280px`, 좌우 패딩 `24px`(데스크톱) / `16px`(모바일).
- **Border Radius:** 카드 `12px`, 버튼·필터 칩 `6px`, 게이지 트랙 `4px`.
- **Elevation:** 드롭 섀도 없이 `#181A1D` ↔ `#222529` ↔ `#2C3036` 명도 단차와 `1px solid #34383F` 보더(라이트 모드는 `#FFFFFF` ↔ `#F5F7F9`, `1px solid #DFE3E8`)로 계층을 분리한다.

---

## 5. Component Specifications

### `The Peloton lineup` Hardware Selector (`Bike+`, `Tread`, `Tread+`)
- 3종 핵심 하드웨어(`Bike+`, `Tread`, `Tread+`) 카드를 전환하며 회전식 24인치 HD 스크린, Auto-Resistance, 슬랫 벨트 러닝 머신 스펙을 즉시 비교한다.

### Live Class Filter & Output/Cadence/Resistance Leaderboard Widget (`Sample dataset`)
- **클래스 필터:** `Cycling (Power Zone)` / `Tread (HIIT Hills)` / `Strength & Row` 전환 시 추천 강도 범위가 갱신된다.
- **실시간 계기판 시뮬레이터:** 사용자가 `Cadence (RPM)`와 `Resistance (%)`를 조절하면 순간 출력(`Watts`)과 예상 누적 `Total Output (kJ)`, 실시간 스튜디오 리더보드 순위가 즉시 재계산된다.

---

## 6. Do's and Don'ts

### Do
- `default_mode: dark` 기반 `#181A1D` / `#222529` 스튜디오 캔버스와 `#DF1C2F` / `#84B6E1` 대비 체계를 유지하라.
- `gen-peloton-indoor-cycle.jpg` 등 AI 생성 이미지에 `"AI 생성 이미지"` 표기를 반드시 포함하라.
- 리더보드와 클래스 지표에 `Sample dataset · 예시 데이터` 라벨과 익명화된 라이더 핸들을 사용하라.

### Don't
- 다크 배경(`#181A1D`) 위에 `#E11D33` 소형 텍스트(`3.67:1` 미달)를 그대로 쓰지 말고 `#FF5C6C`(`5.81:1`) 또는 `#FFFFFF` on `#DF1C2F` 버튼으로 처리하라.
- 타 피트니스 플랫폼 명칭이나 야외 GPS 세그먼트 용어를 혼입하지 마라.
