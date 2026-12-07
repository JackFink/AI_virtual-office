---
id: kr-fin-banksalad
name: 뱅크샐러드 — 마이데이터·건강자산 (BankSalad 벤치마크)
tagline: 뱅크샐러드 에메랄드(#13BD7E·#008552)와 민트(#0FC9BA)·스카이(#00BFE0) 포인트, 마이데이터 7대 생활금융·무료 건강검사 내비게이션을 담은 단일 브랜드 벤치마크
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "fintech"
benchmark_brand: "뱅크샐러드 (BankSalad)"
benchmark_platform: "마이데이터 자산관리 · 무료 건강·유전자 검사 · 머니피드 앱"
benchmark_rank_note: "뱅크샐러드(banksalad.com) 공식 웹 실측 텔레메트리 기반 단일 브랜드 디자인 시스템"
domains:
  - 금융·핀테크
  - 마이데이터·가계부
  - 건강·유전자 자산
tags:
  - design-theme
  - theme/kr-fin-banksalad
  - region/kr
  - type/brand-app
  - industry/fintech
  - telemetry-grounded
default_mode: light
custom_preview: true
font_display: "\"Pretendard\", -apple-system, BlinkMacSystemFont, sans-serif"
font_body: "\"Pretendard\", -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 16px
radius_btn: 10px
border_width: 1px
shadow_card: none
light_bg_base: "#FAFAFA"
light_bg_subtle: "#FFFFFF"
light_text_main: "#191F28"
light_text_muted: "#4E5968"
light_border: "#E5E8EB"
light_primary: "#008552"
dark_bg_base: "#0D1411"
dark_bg_subtle: "#151F1B"
dark_text_main: "#F8FAFC"
dark_text_muted: "#A3B8AE"
dark_border: "#22332B"
dark_primary: "#34D399"
description: >
  뱅크샐러드(https://www.banksalad.com, HTTP 200 · 65,695B) 공식 웹 실측 텔레메트리를 기반으로 구축한 단일 브랜드 디자인 시스템.
  시그니처 에메랄드(#13BD7E)와 WCAG 고대비 CTA 그린(#008552), 민트(#0FC9BA)·스카이(#00BFE0) 보조 톤을
  #FFFFFF/#FAFAFA 캔버스와 #191F28 잉크 위에서 조합하며, 카드·대출·예적금·무료 건강 검사·건강 보험·자동차보험·머니피드
  7대 생활금융 내비게이션과 OpenType 숫자 정렬("tnum","ss01","ss07")을 정교하게 구현합니다.
colors:
  salad-emerald: "#13BD7E"
  salad-green-200: "#09A56F"
  salad-green-300: "#009960"
  salad-green-400: "#008A57"
  salad-cta-aa: "#008552"
  salad-mint: "#0FC9BA"
  salad-sky: "#00BFE0"
  salad-mint-soft: "#EAFAF3"
  salad-mint-chip: "#CBF8E7"
  canvas-light: "#FAFAFA"
  surface-white: "#FFFFFF"
  surface-muted: "#F5F5F5"
  ink: "#191F28"
  ink-muted: "#4E5968"
  hairline-light: "#E5E8EB"
  canvas-dark: "#0D1411"
  surface-dark: "#151F1B"
  dark-primary: "#34D399"
  on-dark: "#F8FAFC"
  on-dark-mute: "#A3B8AE"
  hairline-dark: "#22332B"
typography:
  display-lg:
    fontFamily: "Pretendard"
    fontSize: 38px
    fontWeight: 700
    lineHeight: 1.26
    letterSpacing: -0.025em
  heading-lg:
    fontFamily: "Pretendard"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.32
    letterSpacing: -0.02em
  heading-md:
    fontFamily: "Pretendard"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
  numeric-kpi:
    fontFamily: "Pretendard"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 1.2
    fontFeatureSettings: "\"tnum\", \"ss01\", \"ss07\""
  body-md:
    fontFamily: "Pretendard"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.58
  body-sm:
    fontFamily: "Pretendard"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.5
  caption-xs:
    fontFamily: "Pretendard"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.35
rounded:
  chip: 6px
  btn: 10px
  card-md: 12px
  card-lg: 16px
  panel-xl: 20px
  pill: 100px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  section: 64px
components:
  button-emerald-primary:
    backgroundColor: "{colors.salad-cta-aa}"
    textColor: "#FFFFFF"
    typography: "{typography.body-md}"
    rounded: "{rounded.btn}"
    minHeight: 46px
    padding: "0 22px"
  mydata-card:
    backgroundColor: "{colors.surface-white}"
    textColor: "{colors.ink}"
    border: "1px solid {colors.hairline-light}"
    rounded: "{rounded.card-lg}"
    padding: 24px
  health-insight-badge:
    backgroundColor: "{colors.salad-mint-soft}"
    textColor: "{colors.salad-cta-aa}"
    rounded: "{rounded.pill}"
    padding: "6px 14px"
  nav-bar:
    backgroundColor: "{colors.surface-white}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline-light}"
    height: 68px
---

# 뱅크샐러드 — 마이데이터·건강자산 (`kr-fin-banksalad`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P8` (생활금융 마이데이터 · 웰니스 듀얼 카드 레이어)
- **실측 출처 (`[실측]`):** `https://www.banksalad.com` (HTTP `200`, HTML `65,695 bytes`)
  - **실측 GNB 메뉴:** `카드` · `대출` · `예적금` · `무료 건강 검사` · `건강 보험` · `자동차보험` · `돈이 된다! 머니피드`
  - **실측 컬러 토큰:** `--color-green-100: #13BD7E` · `#09A56F` · `#009960` · `#008A57` · `#0FC9BA`(민트) · `#00BFE0`(스카이) · `#FFFFFF` · `#FAFAFA` · `#F5F5F5` · `#191F28` · `#4E5968`
- **권역 · 유형:** 국내 (KR) · 마이데이터 자산·소비·건강 통합 앱 (`brand-app`)

---

## 1. Overview (개요 · 브랜드 조형 철학)

**뱅크샐러드(BankSalad)**의 디자인 언어는 어렵고 경직된 금융 데이터를 **에메랄드(`#13BD7E`)와 민트(`#0FC9BA`)의 생동감 있는 생활 웰니스 톤**으로 번역하는 데 있습니다. 소비·대출·보험 같은 전통 금융 상품과 **무료 건강 검사(유전자·장내 미생물)**, **돈이 된다! 머니피드** 콘텐츠를 하나의 시각 언어로 자연스럽게 묶어냅니다.

**핵심 설계 원칙 (`[실측]` 기반):**
- **WCAG AA/AAA 대비 가드레일:** 브랜드 대표 에메랄드(`#13BD7E`)는 게이지·아이콘·배지 포인트로 사용하고, 흰 글씨가 올라가는 Primary CTA와 텍스트 링크에는 `#008552`(`#FFFFFF` 대비 `4.64:1` AA)를 적용합니다. 다크 모드에서는 `#0D1411` 바탕 위 `#34D399` 버튼에 `#0F172A` 잉크(`>10:1` AAA)를 조합합니다.
- **OpenType 숫자 정밀도:** `--font-feature-default: "tnum","ss01","ss07"`로 월 수입·지출·캐시백·금리 비교 수치가 흔들림 없이 세로 정렬됩니다.
- **친화적 16px 카드 레이어:** 그림자를 남발하지 않고 `#FAFAFA`/`#F5F5F5` 캔버스와 `#FFFFFF` 카드, `1px solid #E5E8EB` 구분선만으로 깔끔한 구획을 만듭니다.

---

## 2. Color Palette & WCAG Verification

| 역할 | Light Token | Dark Token | 실측/검증 근거 |
|---|---|---|---|
| Base Canvas | `#FAFAFA` | `#0D1411` | 실측 `#FAFAFA`/`#F5F5F5` 배경 및 딥 에메랄드 나이트 캔버스 |
| Elevated Surface | `#FFFFFF` | `#151F1B` | 카드·모달·내비게이션 표면 |
| Primary Ink | `#191F28` | `#F8FAFC` | 라이트 `16.4:1` AAA · 다크 `17.4:1` AAA |
| Muted Ink | `#4E5968` | `#A3B8AE` | 라이트 `6.79:1` AA+ · 다크 `8.6:1` AAA |
| Accessible Primary | `#008552` | `#34D399` | 라이트 `#FFFFFF` 위 `4.64:1` AA · 다크 `#0F172A` 위 `10.1:1` AAA |
| Brand Emerald & Mint | `#13BD7E` · `#0FC9BA` | `#34D399` · `#2DD4BF` | 현금흐름 막대, 건강점수 링, 웰니스 태그 |
| Sky Accent | `#00BFE0` | `#38BDF8` | 예적금·자동차보험 카테고리 구분 포인트 |

---

## 3. Typography & Numeric System

- **Display & UI Sans:** `Pretendard, -apple-system, BlinkMacSystemFont, sans-serif`
- **Numeric Feature:** `font-variant-numeric: tabular-nums; font-feature-settings: "tnum", "ss01", "ss07";`
- **Korean Readability:** `word-break: keep-all`, 본문 `15px / 1.58`, 제목 `-0.025em` 자간.

---

## 4. Layout & Navigation Architecture

- **Max Width:** `1200px` (`padding: 0 24px`, 모바일 `16px`).
- **GNB + 생활금융 7대 레일:** 상단 브랜드 헤더(`마이데이터 홈`, `카드·대출·보험`, `건강·자산 진단`, `기업 · 보안`) 아래에 실측 서비스 레일(`카드`, `대출`, `예적금`, `무료 건강 검사`, `건강 보험`, `자동차보험`, `돈이 된다! 머니피드`)을 가로 스크롤 가능한 알약 레일로 배치합니다.
- **Visual Media Rules:** `./img/fin-private-lounge.jpg`, `./img/fin-sculpture-vault.jpg`, `./img/gen-fintech-metal-card.jpg` (`AI 생성 이미지`), `./img/gen-wellness-smart-ring.jpg` (`AI 생성 이미지`)를 각 페이지 맥락에 맞게 2종 이상 배치합니다.

---

## 5. Elevation & Shapes

- **Border Radius:** 카드 `16px`, 내부 패널 `12px`, 버튼 `10px`, 상태 배지 `100px`.
- **Border:** `1px solid #E5E8EB` (다크 `#22332B`)로 플랫하지만 밀도 있는 구획 유지.

---

## 6. Components & Interactive Modules

1. **마이데이터 현금흐름 · 카드 캐시백 매칭기:** 월 수입/지출 막대 그래프와 7대 서비스 탭(`카드` / `대출` / `예적금` / `무료 건강 검사` / `건강 보험` / `자동차보험` / `머니피드`) 실시간 전환.
2. **무료 건강 검사(유전자·미생물) 예약 & 건강자산 리포트:** 스마트 링·검진 지표 기반 보험료 할인율 계산.
3. **상품 필터 카탈로그 & 상세 시뮬레이터:** 검색/카테고리 필터링 및 대출 대환·카드 피킹률 슬라이더 계산기 (`예시 데이터`).

---

## 7. Do's and Don'ts

- **Do:** 라이트 모드 흰 글씨 버튼에는 `#008552`를, 다크 모드 `#34D399` 버튼에는 `#0F172A` 짙은 텍스트를 사용하세요.
- **Do:** `gen-fintech-metal-card.jpg`, `gen-wellness-smart-ring.jpg` 등 생성 이미지에는 반드시 `"AI 생성 이미지"` 표기를 노출하세요.
- **Don't:** `#13BD7E` 밝은 에메랄드 배경 위에 흰색 소형 텍스트를 올려 대비 기준을 위반하지 마세요.
- **Don't:** 모든 계산 수치에 실제 대출 승인·의료 진단처럼 오인되지 않도록 `예시 데이터`를 명확히 표기하세요.

---

## 8. Responsive Behavior

| Breakpoint | Width | Layout Strategy |
|---|---|---|
| Desktop | `>= 960px` | `1200px` 컨테이너, 히어로 2열 비대칭 + 3열 상품/인사이트 카드 |
| Tablet | `641px ~ 959px` | 2열 그리드 전환, 서비스 레일 가로 스크롤 |
| Mobile | `<= 640px` (`390px` 검증) | 1열 수직 스택, 패딩 `16px`, 가로 오버플로우 `0px` 유지 |
