---
id: gl-mob-scout
name: Scout Motors — 헤리티지 샌드 · 테라 오렌지 보디오프레임 오프로더 (Scout Motors 벤치마크)
tagline: 어스 차콜(#1C1C1A, 55회 실측)과 딥 슬레이트 네이비(#11232F, 31회), 웜 샌드(#EDE9E8/#F0F0F0), 스카우트 테라 오렌지(#FF5432/#C73201), 2px~4px 직각 유틸리티 토글 콕핏으로 구현한 Scout Motors 단일 브랜드 쇼룸
catalog_track: "benchmark"
region: "global"
page_type: "brand-app"
industry_group: "mobility_travel"
benchmark_brand: "Scout Motors"
benchmark_platform: "글로벌 전기·하베스터 오프로드 SUV·트럭 플랫폼"
benchmark_rank_note: "Scout Motors 공식 웹(scoutmotors.com, HTTP 200 · 89,013B) CSS 실측 텔레메트리 기반 단일 브랜드 디자인 시스템"
domains:
  - 모빌리티·여행
  - 오프로드 전기 SUV·트럭
  - 물리 토글 콕핏
tags:
  - design-theme
  - theme/gl-mob-scout
  - region/global
  - type/brand-app
  - industry/mobility_travel
default_mode: light
custom_preview: true
version: telemetry-2026
font_display: "\"Space Grotesk\", \"Archivo\", Pretendard, sans-serif"
font_body: "\"Inter\", Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 4px
radius_btn: 2px
border_width: 1px
shadow_card: none
light_bg_base: "#EDE9E8"
light_bg_subtle: "#F0F0F0"
light_text_main: "#1C1C1A"
light_text_muted: "#414F59"
light_border: "#DCDCDC"
light_primary: "#C73201"
dark_bg_base: "#141312"
dark_bg_subtle: "#1E1D1B"
dark_text_main: "#F2EFEA"
dark_text_muted: "#B8B3AA"
dark_border: "#34322E"
dark_primary: "#FF6E4E"
description: "Scout Motors 공식 웹사이트(https://www.scoutmotors.com, 89,013B) 실측 텔레메트리 기반 단일 브랜드 디자인 시스템. 어스 차콜(#1C1C1A 55회)과 딥 슬레이트 네이비(#11232F 31회), 웜 샌드 캔버스(#EDE9E8 / #F0F0F0), 스카우트 테라 오렌지(#FF5432 17회) 및 WCAG AA 안전 다크 오렌지(#C73201, #FFFFFF 대비 5.41:1) 위에 2px~4px 각진 유틸리티 프레임으로 Traveler SUV · Terra Truck과 Harvester Range Extender 컨피규레이터, 물리 토글 콕핏을 구현한다."
colors:
  primary: "#C73201"
  primary-terra: "#FF5432"
  on-primary: "#FFFFFF"
  on-terra: "#1C1C1A"
  slate-navy: "#11232F"
  canvas-sand: "#EDE9E8"
  canvas-offwhite: "#F0F0F0"
  surface-pure: "#FFFFFF"
  ink: "#1C1C1A"
  ink-muted: "#414F59"
  hairline: "#DCDCDC"
  hairline-soft: "#EAEAEA"
  dark-canvas: "#141312"
  dark-surface: "#1E1D1B"
  dark-border: "#34322E"
  dark-primary: "#FF6E4E"
  dark-on-primary: "#0F172A"
typography:
  display-hero:
    fontFamily: "\"Space Grotesk\", \"Archivo\", Pretendard, sans-serif"
    fontSize: 54px
    fontWeight: 700
    lineHeight: 1.04
    letterSpacing: -0.025em
  heading-lg:
    fontFamily: "\"Space Grotesk\", \"Archivo\", Pretendard, sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.16
    letterSpacing: -0.015em
  heading-md:
    fontFamily: "\"Space Grotesk\", Pretendard, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.25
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
  mono-spec:
    fontFamily: "\"JetBrains Mono\", ui-monospace, monospace"
    fontSize: 12.5px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: 0.05em
rounded:
  xs: 2px
  sm: 4px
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
    backgroundColor: "#F0F0F0"
    textColor: "#1C1C1A"
    borderBottom: "1px solid #DCDCDC"
    height: 64px
  button-terra:
    backgroundColor: "#C73201"
    textColor: "#FFFFFF"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
    minHeight: 44px
  rocker-switch:
    backgroundColor: "#FFFFFF"
    borderColor: "#DCDCDC"
    rounded: "{rounded.sm}"
    minHeight: 48px
---

# Scout Motors — 헤리티지 샌드 · 테라 오렌지 보디오프레임 오프로더 (`gl-mob-scout`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P5` (Heritage Off-Road Hero + Powertrain & Physical Toggle Cockpit Configurator)
- **권역 · 유형:** 해외 (Global) · 오프로드 전기차 · 헤리티지 SUV·트럭
- **벤치마크 기준 기업:** **Scout Motors** — `https://www.scoutmotors.com` (`[실측]` HTTP `200` · HTML `89,013 bytes`)
- **실측 네비게이션 (`[실측]` `nav_items`):** `Traveler SUV` · `Terra Truck` · `Our story` · `Community hub` · `Scout Supply` · `Newsroom`
- **실측 주요 헤딩 (`[실측]` `headings`):** `Scouts always come back.` · `An off-road icon reborn.`

---

## 1. Visual Theme & Atmosphere

Scout Motors(`https://www.scoutmotors.com`)의 디지털 언어는 1960년대 아메리칸 오프로더 헤리티지와 현대적 전동화 아키텍처가 만나는 **유틸리티 아날로그-디지털 하이브리드 UI**다. `[실측]` CSS 분석에서 **`#1C1C1A` 어스 차콜(55회)**과 **`#11232F` 딥 슬레이트 네이비(31회)**가 묵직한 보디오프레임 골격을 세우고, **`#FF5432` 스카우트 테라 오렌지(17회)** 및 **`#C73201`(2회, `#FFFFFF` 대비 `5.41:1` AA)**가 웜 샌드(`#EDE9E8` / `#F0F0F0`) 캔버스 위에서 선명한 산업적 포인트를 만든다.

모서리는 **`2px`과 `4px`의 단단한 기계적 직각**으로 제한해 터치스크린 메뉴보다 물리 토글 스위치(Rocker Toggle)와 아날로그 계측 패널의 손맛을 시각적으로 재현한다.

---

## 2. Color Palette & Roles

> `[실측]` 출처: `https://www.scoutmotors.com` (`89,013B` 실측 컬러 분포 기반)

| 토큰 | HEX | 실측 빈도 (`[실측]`) | 역할 & WCAG 검증 |
|---|---|---|---|
| `{colors.ink}` | `#1C1C1A` | 55회 | 어스 차콜 기본 헤드라인·본문·로커 스위치 프레임 |
| `{colors.slate-navy}` | `#11232F` | 31회 | 딥 슬레이트 네이비 다크 카드·사이드 계기판 (`#FFFFFF` 대비 `16.09:1` AAA) |
| `{colors.primary-terra}` | `#FF5432` | 17회 | 스카우트 테라 오렌지 엠블럼·토글 바 (`#1C1C1A` 잉크 대비 `5.34:1` AA) |
| `{colors.primary}` | `#C73201` | 2회 | `light_primary` CTA 버튼 배경 (`#FFFFFF` 텍스트 대비 `5.41:1` AA) |
| `{colors.canvas-sand}` | `#EDE9E8` | 캔버스 | 웜 샌드 기본 페이지 배경 |
| `{colors.canvas-offwhite}` | `#F0F0F0` | 캔버스 | 상단 내비게이션·보조 섹션 표면 |
| `{colors.ink-muted}` | `#414F59` | 보조 잉크 | 스펙 단위·캡션 (`#EDE9E8` 대비 `7.00:1` AAA, `#F0F0F0` 대비 `7.41:1` AAA) |
| `{colors.hairline}` | `#DCDCDC` / `#EAEAEA` | 보더 | `1px` 기계식 패널 및 스펙 테이블 구분선 |
| `{colors.dark-primary}` | `#FF6E4E` | 다크 모드 | 다크 캔버스(`#141312`, `6.71:1` AA) 및 `#0F172A` 버튼 텍스트(`6.45:1` AA) |

---

## 3. Typography, Shapes & Images

- **Display & UI:** `"Space Grotesk"`, `"Archivo"`, `"Inter"`, `"Pretendard"`, sans-serif (`./_local-fonts.css` 단일 로드) + `"JetBrains Mono"` 등폭 스펙 라벨.
- **Border Radius (`[실측]`):** `2px`(버튼·배지·토글 스위치 레일) · `4px`(차량 카드·컨피규레이터 패널).
- **Images:** `gen-scout-offroad-terra.jpg` (`"AI 생성 이미지"`), `ev-studio-profile.jpg`, `gen-ev-chassis-battery.jpg` (`"AI 생성 이미지"`).

---

## 4. Component Specifications

### `Traveler SUV` vs `Terra Truck` + `EV` vs `Harvester Range Extender` Configurator
- **차종 전환:** `Traveler SUV` (후면 스페어 캐리어·패밀리 유틸리티) vs `Terra Truck` (5.5ft 픽업 베드·최대 10,000+ lbs 견인).
- **파워트레인 전환:** `All-Electric (EV)` (약 `563 km` 주행거리) vs `Harvester Range Extender` (온보드 발전기 결합 `800+ km` 장거리 탐험 주행).
- **물리 토글 콕핏(Physical Toggle Cockpit):** `Front Locker`, `Rear Locker`, `Sway Bar Disconnect`, `800V Accessory Bus`, `Cab Bench Mode` 토글 스위치를 클릭할 때마다 35인치 타이어 지상고·구동 배분·견인 프로파일이 즉시 업데이트된다.

---

## 5. Do's and Don'ts

### Do
- `#1C1C1A`·`#11232F`·`#EDE9E8/#F0F0F0`·`#C73201/#FF5432` 팔레트와 `2px~4px` 직각 토글 UI를 유지하라.
- `gen-scout-offroad-terra.jpg`와 `gen-ev-chassis-battery.jpg`에 `"AI 생성 이미지"` 표기를 반드시 병기하라.

### Don't
- `#EDE9E8` 배경 위에 흰색 텍스트가 올라가지 않는 흐린 오렌지 소형 문구를 두지 말고 `#C73201` 버튼(`#FFFFFF` 텍스트) 또는 `#11232F` / `#414F59` 텍스트를 사용하라.
- 경쟁 전기 어드벤처 브랜드 모델명이나 차종 코드를 혼입하지 마라.
