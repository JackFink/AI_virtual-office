---
id: kr-mob-yanolja
name: 야놀자 · NOL (여가·공연·숙박 슈퍼앱)
tagline: 순백(#FFFFFF) 캔버스 위 2단 알약 검색 헤더, NOLDAY 3열 배너, 2×7 14아이콘 매트릭스, 3:4 티켓 랭킹 포스터와 큐레이션 레일의 NOL 여가 슈퍼앱
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "mobility_travel"
benchmark_brand: "야놀자 · NOL"
benchmark_platform: "글로벌 여가·숙소·공연 통합 슈퍼앱 (nol.yanolja.com)"
benchmark_rank_note: "야놀자 NOL 공식 웹(nol.yanolja.com) SSR 실측 기반 2단 유틸리티 헤더·14종 아이콘 그리드·티켓 장르별 랭킹 포스터 아키텍처"
domains:
  - 모빌리티·여행
  - 숙박·레저·공연
  - 여가 슈퍼앱
tags:
  - design-theme
  - theme/kr-mob-yanolja
  - region/kr
  - type/brand-app
  - industry/mobility_travel
default_mode: light
custom_preview: true
font_display: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
font_body: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 16px
radius_btn: 12px
border_width: 1px
shadow_card: "0px 4px 20px rgba(27, 28, 31, 0.06)"
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F7F8FB"
light_text_main: "#1B1C1F"
light_text_muted: "#6E6F73"
light_border: "#E9EAEF"
light_primary: "#3549FF"
light_accent: "#8249D8"
dark_bg_base: "#0F1117"
dark_bg_subtle: "#171A24"
dark_text_main: "#F8FAFC"
dark_text_muted: "#94A3B8"
dark_border: "#262B38"
dark_primary: "#8290FF"
dark_accent: "#B48BFF"
description: "야놀자 NOL(nol.yanolja.com) 공식 웹 SSR 구조와 실측 컬러를 1:1로 반영한 여가·숙박·항공·공연 슈퍼앱 디자인 시스템. 순백(#FFFFFF) 2단 유틸리티·알약 검색 헤더, 3열 NOLDAY 라운드 프로모션 캐러셀, 2×7(14종) 빠른 카테고리 아이콘 매트릭스, 3:4 티켓 장르별 랭킹 포스터 레일, 테마별 가격 큐레이션(크리스마스 호텔 예약·12월 국내레저·많이 찾는 즐길거리)으로 이어지는 실전 커머스 흐름을 정의한다."
colors:
  nol-blue: "#3549FF"
  nol-cobalt: "#4154FF"
  nol-periwinkle: "#6181EA"
  nol-sky: "#4AB0F9"
  nol-sky-tint: "#EDF4FF"
  nol-sky-border: "#C9DCFF"
  nol-purple: "#8249D8"
  nol-purple-soft: "#F3EDFF"
  nol-purple-ink: "#5C25B3"
  nol-teal: "#0B876E"
  nol-teal-soft: "#E9F8F4"
  ink: "#1B1C1F"
  body: "#34363B"
  muted: "#6E6F73"
  canvas: "#FFFFFF"
  surface-cool: "#F7F8FB"
  surface-soft: "#F2F3F7"
  footer-bg: "#F6F7F9"
  hairline: "#E9EAEF"
  on-primary: "#FFFFFF"
  canvas-dark: "#0F1117"
  surface-dark: "#171A24"
  primary-on-dark: "#8290FF"
typography:
  hero-title:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: "-0.025em"
  section-title:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: "-0.02em"
  rank-display:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 38px
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.04em"
  card-title:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "-0.015em"
  price-final:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  body-md:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: "0"
  body-sm:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: "0"
  badge-micro:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 11px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0"
rounded:
  sm: 8px
  md: 12px
  lg: 14px
  xl: 18px
  banner: 24px
  full: 9999px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  section: 44px
components:
  nol-pill-search:
    backgroundColor: "{colors.surface-soft}"
    border: "1px solid transparent"
    rounded: "{rounded.full}"
    height: 44px
  nol-banner-card:
    backgroundColor: "{colors.surface-cool}"
    rounded: "{rounded.banner}"
    gap: 16px
  nol-icon-tile:
    backgroundColor: "{colors.surface-cool}"
    rounded: "{rounded.xl}"
    size: 56px
  nol-poster-card:
    aspectRatio: "3 / 4"
    rounded: "{rounded.lg}"
    border: "1px solid {colors.hairline}"
  btn-nol-blue:
    backgroundColor: "{colors.nol-blue}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    height: 44px
  badge-culture-purple:
    backgroundColor: "{colors.nol-purple-soft}"
    textColor: "{colors.nol-purple-ink}"
    rounded: "{rounded.sm}"
---

# 야놀자 · NOL (`kr-mob-yanolja`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P3 (Super-App Icon Matrix + Poster Ranking & Curated Commerce Rails)`
- **벤치마크 원본:** **야놀자 · NOL** (`[실측]` `https://nol.yanolja.com`, HTTP `200`, `329,917 bytes`)
- **2단 헤더 실측 구조 (`[실측]`):**
  - **1단 유틸리티·검색 바 (`height: 64px`):** 좌측 기하학 `NOL` SVG 워드마크(`#3549FF`) · 중앙 알약형 통합 검색창(`#F2F3F7`, `border-radius: 9999px`, `height: 44px`, `"최대70% 겨울여행 제철할인"`) · 우측 4종 유틸리티(`마이`, `찜`, `장바구니`, `최근 본 상품`)
  - **2단 GNB 행 (`border-bottom: 1px solid #E9EAEF`):** 좌측 `☰ 전체 카테고리` 메가 드로어 트리거 + 내비게이션 탭(`홈` | `티켓` | `특가` | `쿠폰·혜택` | `요즘놀거리`)

---

## 1. Visual Theme & Atmosphere

**야놀자 · NOL**의 디자인 언어는 **"숙박·레저·공연·항공을 하나의 순백 슈퍼앱 그리드로 엮는 고밀도 여가 커머스"**로 정의된다. `[실측]` `nol.yanolja.com` SSR 분석 결과, 상단 포트폴리오 탭이나 인위적인 계산기 위젯 없이 곧바로 **2단 유틸리티·알약 검색 헤더 → NOLDAY 3열 라운드 프로모션 캐러셀 → 공지 바 → 2×7 14아이콘 매트릭스 → 3:4 티켓 장르별 랭킹 포스터 → 큐레이션 상품 레일**로 진입한다.

순백(`#FFFFFF`) 캔버스와 쿨 그레이(`#F7F8FB`, `#F2F3F7`) 타일이 시각적 여백을 유지하고, **NOL 블루(`#3549FF` / `#4154FF`)**가 핵심 예매·검색·`지금예매` 배지를, **NOL 퍼플(`#8249D8`)**이 `수수료 0원` 해외교통 및 공연·컬처 포인트를 명확히 구분한다.

**Key Characteristics:**
- **2단 유틸리티·GNB 헤더 (`[실측]`):** 64px 높이의 로고·알약 검색·4대 유틸리티 행 아래에 `☰ 전체 카테고리`와 `홈 · 티켓 · 특가 · 쿠폰·혜택 · 요즘놀거리` 탭이 배치된다.
- **NOLDAY 3열 라운드 배너 + 1줄 공지 바 (`[실측]`):** `border-radius: 24px` 카드 3열 캐러셀(`1 / 13` 카운터 필 + 좌우 화살표) 직하단에 `공지` 필과 `트리플 서비스 통합 안내`가 놓인다.
- **2×7 14종 퀵 카테고리 매트릭스 (`[실측]`):** `56×56px` `#F7F8FB` (`border-radius: 18px`) 아이콘 타일 14개를 2행 7열로 배치하고, `NOL 티켓` 상단에는 `#4154FF` `지금예매`, `해외교통` 상단에는 `#8249D8` `수수료 0원` 마이크로 필을 띄운다.
- **티켓 장르별 랭킹 3:4 포스터 캐러셀 (`[실측]`):** `뮤지컬 · 콘서트 · 전시/행사 · 클래식/무용 · 아동/가족 · 연극` 다크 알약 탭 전환에 따라 좌측 하단 대형 순위 숫자(`1~5`)와 `좌석우위`/`단독판매` 배지가 결합된 3:4 포스터 카드가 전환된다.

---

## 2. Color Palette & Roles

### Brand & Signal Colors (`[실측]` `top_hexes`)
- **NOL Blue (`#3549FF`):** 순백(`#FFFFFF`) 텍스트와 `5.92:1` 대비를 충족하는 브랜드 워드마크 및 주요 예매 CTA 배경.
- **NOL Cobalt (`#4154FF`):** 활성 GNB 하단 인디케이터, `지금예매` 마이크로 필, 포커스 링.
- **NOL Purple (`#8249D8`) & Accessible Soft (`#F3EDFF` + `#5C25B3`):** `수수료 0원` 배지, 공연·티켓 전용 태그 및 `좌석우위`/`단독판매` 포인트.
- **Sky & Periwinkle (`#4AB0F9`, `#6181EA`):** 항공·레저·할인율 서브 배지(`#EDF4FF` 바탕 + `#1D3A8A` 텍스트).
- **Verify Teal (`#0B876E`, `#E9F8F4`):** 무료 취소, 모바일 QR 즉시 입장 배지.
- **Live Crimson (`#E11D48`):** `NOL 라이브` 생방송 온에어 상태 배지.

### Canvas & Neutrals (`[실측]`)
- **Pure Canvas (`#FFFFFF`):** 메인 배경, 2단 헤더, 상품 카드 바탕.
- **Cool Surfaces (`#F7F8FB`, `#F2F3F7`, `#F6F7F9`):** 14종 아이콘 타일(`#F7F8FB`), 알약 검색창(`#F2F3F7`), `(주)놀유니버스` 푸터(`#F6F7F9`).
- **Ink & Muted (`#1B1C1F`, `#34363B`, `#6E6F73`):** 활성 탭·상품명·가격(`#1B1C1F`), 본문(`#34363B`), 메타 정보(`#6E6F73`, `#FFFFFF` 대비 `5.02:1`).
- **Hairline (`#E9EAEF`):** 헤더 구분선, 카드 외곽선, 공지 바 보더.

### Dark Mode Adaptation
- 다크 모드(`html[data-mode="dark"]`)에서는 `#0F1117` 캔버스와 `#171A24` 서피스 위에 `#F8FAFC` 텍스트, `#94A3B8` 보조 텍스트, `#8290FF` 프라이머리 포인트(`#0F172A` 텍스트 조합 시 `6.28:1` AAA 대비)와 `#B48BFF` 퍼플 하이라이트를 적용한다.

---

## 3. Typography Rules

### Font Family (`[실측]`)
- **Unified Sans Stack:** `Pretendard, -apple-system, BlinkMacSystemFont, system-ui, sans-serif`

### Hierarchy

| 역할 | 크기 | 굵기 | 행간 | 용도 |
|---|---|---|---|---|
| Rank Display | `36px`~`42px` | `800` | `1.00` | 티켓 장르별 랭킹 3:4 포스터 좌하단 순위 번호(`1~5`) |
| Section Heading | `20px`~`22px` | `700`~`800` | `1.35` | `티켓 장르별 랭킹`, `크리스마스 호텔 예약`, `12월 국내레저 인기놀거리 모음` |
| Banner Headline | `18px`~`21px` | `700`~`800` | `1.32` | NOLDAY 3열 프로모션 배너 카드 제목 |
| Price Final | `17px`~`20px` | `700`~`800` | `1.25` | 할인율(%) + 최종 판매가 (`tabular-nums`) |
| Card Title / Nav | `14.5px`~`16px` | `600`~`700` | `1.40` | 상품명, 공연명, 2단 GNB 메뉴 |
| Icon / Filter Label | `12.5px`~`13.5px` | `500`~`600` | `1.30` | 14종 카테고리 라벨, 장르 알약 탭, 유틸리티 아이콘 라벨 |
| Micro Pill | `10.5px`~`11px` | `700` | `1.20` | `지금예매`, `수수료 0원`, `좌석우위`, `단독판매` |

### Principles
- **가격·순위·할인율 정렬:** 할인율, 판매가, 평점 리뷰 수, 배너 카운터(`1 / 13`)는 모두 `font-variant-numeric: tabular-nums`로 고정한다.
- **한글 어절 보호:** 모든 제목·카드 타이틀·아이콘 라벨에 `word-break: keep-all`을 적용한다.

---

## 4. Component Stylings

### 2-Tier Utility & Pill Search Header (`[실측]`)
- **Top Row (`64px`):** 좌측 `NOL` 기하학 SVG 워드마크 + 중앙 `#F2F3F7` 알약 검색바(`height: 44px`, `border-radius: 9999px`, 돋보기 아이콘 버튼) + 우측 `마이 · 찜 · 장바구니 · 최근 본 상품` 4종 유틸리티.
- **Second GNB Row:** `☰ 전체 카테고리` 메가 드로어 버튼 + `홈(활성 밑줄 #4154FF) · 티켓 · 특가 · 쿠폰·혜택 · 요즘놀거리` 링크.

### NOLDAY 3-Column Banner Carousel & Notice Strip (`[실측]`)
- `border-radius: 24px` 3열 프로모션 카드(`gap: 16px`) 우측 하단에 반투명 다크 필 `1 / 13` 카운터와 좌우 내비게이션 버튼을 배치한다.
- 바로 아래 `공지` 필 + `트리플 서비스 통합 안내` 1줄 공지 바를 둔다.

### 2×7 14-Icon Category Matrix (`[실측]`)
- `56×56px` (`border-radius: 18px`, `#F7F8FB`) 타일 내부에 28×28px 컬러 SVG 아이콘을 배치하고, 1행(`호텔/리조트 · 펜션/풀빌라 · 모텔 · 캠핑/글램핑 · 국내레저 · 국내교통 · NOL 티켓`)과 2행(`항공 · 해외숙소 · 해외투어티켓 · 해외교통 · 해외패키지 · NOL 라이브 · 전체보기`)으로 구성한다.

### Ticket Genre Ranking Poster Carousel (`[실측]`)
- 상단 다크 활성 알약(`#1B1C1F` 배경 / `#FFFFFF` 글자) 장르 탭(`뮤지컬 · 콘서트 · 전시/행사 · 클래식/무용 · 아동/가족 · 연극`) 아래 `3:4` 세로 포스터(`border-radius: 14px`) 5장을 배치한다.
- 포스터 하단 그라데이션 스크림 위에 대형 랭킹 숫자(`1~5`)와 `좌석우위` / `단독판매` 배지를 올리고, 하단에 공연명·공연장·기간을 표시한다.

---

## 5. Layout Principles

### Spacing & Grid
- **Max Content Width:** `1240px` 중앙 컨테이너, 좌우 패딩 데스크톱 `24px`, 모바일 `16px`.
- **Grid Rhythm:**
  - NOLDAY 배너: 데스크톱 `3열` (`gap: 16px`), 모바일 `1열` 슬라이드.
  - 퀵 카테고리 아이콘: 데스크톱 `7열 × 2행` (`gap: 12px`), 모바일 `4열` 랩핑 (`0px` 가로 넘침).
  - 티켓 랭킹 포스터: 데스크톱 `5열` (`gap: 16px`), 모바일 가로 스냅 레일.
  - 호텔·레저 큐레이션 레일: 데스크톱 `4열` / `3열`, 모바일 `2열` 또는 `1열` 스택.

### Border Radius Scale (`[실측]`)
| 값 | 적용 대상 |
|---|---|
| `24px` | NOLDAY 3열 프로모션 배너 카드 |
| `18px` | 2×7 퀵 카테고리 56×56px 아이콘 타일 |
| `16px` | 호텔·레저 상품 카드, NOL 라이브 하이라이트 배너 |
| `14px` | 3:4 티켓 장르별 랭킹 포스터 |
| `12px` | CTA 버튼, 상세 옵션 카드 |
| `8px` | 공지 필, `좌석우위`/`단독판매` 배지 |
| `9999px` | 상단 알약 검색창, 장르 필터 알약 탭, 마이크로 플로팅 필 |

---

## 6. Depth & Elevation

- 평상시 카드는 `1px solid #E9EAEF` 헤어라인으로 깔끔히 구획하고, 호버/활성 포커스 상태에서만 `0 4px 20px rgba(27, 28, 31, 0.06)` 그림자와 `#4154FF` 강조 보더를 적용한다.

---

## 7. Do's and Don'ts

### Do
- **실측 홈 정보 위계 유지:** 상단 헤더 직후에 NOLDAY 3열 배너 → 공지 바 → 2×7 14아이콘 그리드 → 티켓 랭킹 포스터 → 큐레이션 레일 순서로 즉시 탐색이 시작되게 하라.
- **AI 생성 이미지 표기:** `./img/gen-nol-leisure-concert.jpg` 사용 시 `alt` 속성과 하단 푸터/캡션 크레딧에 `"AI 생성 이미지"` 표기를 명시하되, 히어로 배너 위에 어색한 어두운 배지를 덧씌우지 마라.
- **터치 타겟 & 오버플로우:** 모든 버튼·탭은 최소 `44×44px` 이상을 확보하고, `1440px` 및 `390px` 뷰포트에서 가로 스크롤(`overflow-x`) `0px`를 유지하라.

### Don't
- **가짜 데모 UI 금지:** 상단 헤더에 프리뷰 전환용 임의 탭이나 데이터셋 배지, 인위적인 계산기 위젯을 넣지 마라.
- **타 브랜드 혼용 금지:** 야놀자·NOL·인터파크·트리플(`(주)놀유니버스`) 공식 브랜드 체계만 사용하며 타사 브랜드명이나 전용 컬러를 섞지 않는다.

---

## 8. Responsive Behavior

| 브레이크포인트 | 폭 | 레이아웃 변화 |
|---|---|---|
| Mobile | `<= 680px` (`390px` 검증) | 1단 로고+유틸리티 / 2단 풀폭 알약 검색, NOLDAY 배너 1열 전환, 14아이콘 4열 랩핑, 티켓 랭킹 포스터 가로 스냅 레일 |
| Tablet | `681px ~ 1040px` | NOLDAY 2~3열, 호텔·레저 레일 2열 그리드, 14아이콘 7열 유지 |
| Desktop | `>= 1041px` (`1440px` 검증) | `1240px` 컨테이너 내 2단 헤더, 3열 배너, 7×2 아이콘 매트릭스, 5열 3:4 티켓 랭킹 포스터 |

---

## 9. Agent Prompt Guide

### Quick Color Reference
- **Canvas & Surface:** `Pure White (#FFFFFF)`, `Cool Tile (#F7F8FB)`, `Pill Search (#F2F3F7)`, `Footer (#F6F7F9)`
- **Brand & Actions:** `NOL Blue (#3549FF)`, `NOL Cobalt (#4154FF)`, `NOL Purple (#8249D8)`, `Sky (#4AB0F9)`
- **Text & Border:** `Ink (#1B1C1F)`, `Muted (#6E6F73)`, `Hairline (#E9EAEF)`

### Example Component Prompts
- "Build a 2-row `nol.yanolja.com` header on `#FFFFFF` with bold `#3549FF` NOL SVG wordmark, `#F2F3F7` pill search bar (`height: 44px`, `border-radius: 9999px`), 4 utility buttons (`마이`, `찜`, `장바구니`, `최근 본 상품`), and a second GNB row (`☰ 전체 카테고리`, `홈`, `티켓`, `특가`, `쿠폰·혜택`, `요즘놀거리`)."
- "Render the signature 2×7 14-icon category matrix using `56×56px` `#F7F8FB` (`border-radius: 18px`) tiles with inline SVG icons and floating `#4154FF` (`지금예매`) / `#8249D8` (`수수료 0원`) micro pills."
- "Create the NOL Ticket genre ranking section with dark active pill tabs (`뮤지컬`, `콘서트`, `전시/행사`, `클래식/무용`, `아동/가족`, `연극`) and 5 vertical `3:4` ranking poster cards with large rank numbers (`1~5`) and `좌석우위`/`단독판매` badges."
