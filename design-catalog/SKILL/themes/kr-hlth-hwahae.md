---
id: kr-hlth-hwahae
name: 화장품 전성분 데이터 리뷰 (화해 벤치마크)
tagline: 화이트(#FFFFFF)·라이트 스톤(#F7F7F7) 뷰티 원장과 화해 틸(#00767A/#00A5AA/#19D7D2), 1px 헤어라인(#D8D8D8), Pretendard Variable과 8px 카드·99999px 필의 성분 데이터 리뷰 표준
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "healthcare_lifestyle"
benchmark_brand: "화해 (Hwahae)"
benchmark_platform: "국내 1위 화장품 전성분·리뷰 플랫폼"
benchmark_rank_note: "화해 공식 웹(hwahae.co.kr) 실측(HTTP 200, 343,517B) 기반 성분 데이터 리뷰 UX 표준"
domains:
  - 헬스케어·라이프
  - 성분 데이터 분석
  - 신뢰 리뷰 UX
tags:
  - design-theme
  - theme/kr-hlth-hwahae
  - region/kr
  - type/brand-app
  - industry/healthcare_lifestyle
default_mode: light
custom_preview: true
version: telemetry-2026
font_display: "\"Pretendard Variable\", Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
font_body: "\"Pretendard Variable\", Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 8px
radius_btn: 8px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F7F7F7"
light_text_main: "#1E1E1E"
light_text_muted: "#595959"
light_border: "#D8D8D8"
light_primary: "#00767A"
dark_bg_base: "#121415"
dark_bg_subtle: "#1C1F21"
dark_text_main: "#F4F6F6"
dark_text_muted: "#A6AEAF"
dark_border: "#2E3336"
dark_primary: "#19D7D2"
description: "화해 공식 웹사이트(https://www.hwahae.co.kr) 실측 텔레메트리에 기반한 화장품 전성분 분석 및 피부타입 맞춤 데이터 리뷰 디자인 시스템. 순백(#FFFFFF)과 정돈된 라이트 그레이(#F7F7F7) 원장 위에 시그니처 화해 틸(#00A5AA / #00767A)과 브라이트 민트(#19D7D2), 1px 헤어라인(#D8D8D8)을 배치하고, Pretendard Variable과 8px 카드·99999px 피부타입 필터 필로 EWG 안전도 및 20가지 주의성분 분석 경험을 구축한다."
colors:
  primary: "#00767A"
  primary-brand: "#00A5AA"
  primary-bright: "#19D7D2"
  primary-aqua: "#46E1DC"
  primary-tint: "#F7FDFD"
  primary-soft: "#D5F6F6"
  on-primary: "#FFFFFF"
  award-violet: "#6B3DB8"
  award-violet-soft: "#EBE1FA"
  award-violet-tint: "#FAF5FF"
  canvas: "#FFFFFF"
  surface-ledger: "#F7F7F7"
  surface-soft: "#F2F2F2"
  surface-alt: "#FAFAFA"
  ink: "#1E1E1E"
  ink-body: "#353535"
  ink-muted: "#595959"
  ink-subtle: "#767676"
  hairline: "#D8D8D8"
  hairline-soft: "#E8E8E8"
  hairline-strong: "#C4C4C4"
  ewg-caution: "#F59E0B"
  ewg-hazard: "#EF4444"
  dark-canvas: "#121415"
  dark-surface: "#1C1F21"
  dark-ink: "#F4F6F6"
  dark-border: "#2E3336"
typography:
  display-lg:
    fontFamily: "\"Pretendard Variable\", Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.28
    letterSpacing: -0.02em
  headline:
    fontFamily: "\"Pretendard Variable\", Pretendard, -apple-system, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: -0.015em
  section-title:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: -0.01em
  card-title:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 18px
    fontWeight: 600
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
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.45
    letterSpacing: 0
  meta-sm:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption-xs:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: 0
  micro-badge:
    fontFamily: "\"Pretendard Variable\", Pretendard, sans-serif"
    fontSize: 10px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: 0.02em
rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 8px
  lg: 12px
  xl: 16px
  pill: 99999px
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
    borderBottom: "1px solid {colors.hairline-soft}"
    height: 64px
    padding: "0 24px"
  button-teal:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    height: 44px
    padding: "0 20px"
  skin-filter-pill:
    backgroundColor: "{colors.surface-ledger}"
    textColor: "{colors.ink-body}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.pill}"
    height: 44px
    padding: "0 18px"
  ingredient-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "20px"
  ewg-badge-safe:
    backgroundColor: "{colors.primary-soft}"
    textColor: "{colors.primary}"
    typography: "{typography.caption-xs}"
    rounded: "{rounded.pill}"
    padding: "4px 10px"
  award-badge:
    backgroundColor: "{colors.award-violet-soft}"
    textColor: "{colors.award-violet}"
    typography: "{typography.caption-xs}"
    rounded: "{rounded.sm}"
    padding: "4px 8px"
---

# 화장품 전성분 데이터 리뷰 (화해 벤치마크) (`kr-hlth-hwahae`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P2` (Beauty Ledger + Ingredient Safety Meter & Skin-Type Filter)
- **벤치마크 기준 기업:** **화해 (Hwahae)** — `https://www.hwahae.co.kr` (`[실측]` HTTP `200` · HTML `343,517 bytes`)
- **실측 페이지 타이틀:** `화장품 정보는 화해 - 화장품 성분과 정보, 리뷰 확인하고 구매 하세요`
- **실측 주요 헤딩 (`[실측]` `headings`):** `급상승 랭킹`, `화해 고객들이 직접 선택한 랭킹`, `내 피부에 꼭 맞는 제품 랭킹`, `나이대별 추천`, `요즘 뜨는 브랜드`

---

## 1. Visual Theme & Atmosphere

화해(`https://www.hwahae.co.kr`)의 디자인 언어는 감성적인 모델 화보 중심의 일반 뷰티 커머스와 정반대에 서 있는 **투명한 성분 원장(Ingredient Ledger)과 피부타입 검증 데이터 인터페이스**다. `[실측]` CSS 분석(`CSS 2블록, 변수 10개, hex 21종 실측`)에서 확인되듯, 전체 화면은 **순백(`#FFFFFF`)**과 **라이트 스톤(`#F7F7F7`, 17회 최다 출현)**, **헤어라인(`#D8D8D8`, 7회 / `#C4C4C4`, 6회)**이라는 극도로 정돈된 백서(Whitepaper) 톤을 깔고, 그 위에 **화해 틸(`#00A5AA`, 6회)**과 **브라이트 민트(`#19D7D2`, 4회)**가 "EWG 1~2등급 안전 성분"과 "피부타입 적합도"를 즉각적으로 시각화한다.

보조 시맨틱 컬러로 포착된 **어워드 바이올렛(`#6B3DB8` / `#EBE1FA`, 각 2회)**은 '화해 뷰티 어워드' 수상 엠블럼과 연령대별 1위 배지에만 제한적으로 점등해 틸(성분 안전)과 바이올렛(어워드 명예)의 역할을 명확히 가른다.

타이포그래피는 **`Pretendard Variable`**(`[실측]` 93회 단독 주도)이 전 영역을 통일하며 `15px`(6회), `12px`(5회), `14px`(4회)의 조밀한 리뷰·성분표 스케일을 이룬다. 모서리는 `[실측]` **`8px`(8회 최다)** 카드와 **`99999px`(5회) + `9999px`(2회)** 피부타입 알약 필의 명확한 대비로 정보 블록과 인터랙티브 필터를 직관적으로 구분한다.

**핵심 디자인 특징 (`[실측]` 근거):**
- **화이트 & `#F7F7F7` 뷰티 데이터 원장 (`[실측]`):** `#F7F7F7`(17회)과 `#D8D8D8`(7회) 헤어라인이 수십 개의 전성분 행과 피부타입 리뷰를 잡음 없이 구획한다.
- **화해 틸(`#00A5AA` / `#19D7D2`) 안전도 스펙트럼 (`[실측]`):** EWG 1~2 안전 성분 바, 20가지 주의성분 0개 인증, 선택된 피부타입 필 상태를 대표하는 신뢰의 컬러.
- **8px 카드 & 99999px 필 이원 모서리 (`[실측]`):** 제품·성분 분석 카드는 `8px`, 피부타입 필터(`건성`, `지성`, `민감성`, `복합성`)와 EWG 등급 뱃지는 `99999px` 완전 알약형으로 설계한다.
- **Pretendard Variable 단일 변수 축 (`[실측]`):** 전성분 화학명(예: `부틸렌글라이콜`, `소듐하이알루로네이트`)과 4.82점(`tabular-nums`) 리뷰 수치를 깔끔하게 정렬한다.

---

## 2. Color Palette & Roles

> `[실측]` 출처: `https://www.hwahae.co.kr` (`top_hexes` 21종 · CSS 변수 10개 실측)

### Ledger White & Hairlines
- **Canvas White (`#FFFFFF` / `{colors.canvas}`):** 제품 상세 원장, 전성분 리스트 행, 메인 페이지 배경.
- **Beauty Ledger Gray (`#F7F7F7` / `{colors.surface-ledger}`):** `[실측]` 17회(압도적 1위). 성분 요약 대시보드 배경, 비활성 피부타입 필, 리뷰 요약 카드.
- **Soft Neutral (`#F2F2F2`, `#FAFAFA`):** `[실측]` 4회 / 3회. 호버 상태 행, 랭킹 순위 썸네일 바탕.
- **Ledger Hairlines (`#D8D8D8`, `#E8E8E8`, `#C4C4C4`):** `[실측]` 7회 / 4회 / 6회. 성분 테이블 구분선, 카드 외곽선(`1px solid #D8D8D8`).
- **Ink Hierarchy (`#1E1E1E`, `#353535`, `#595959`):** `[실측]` 제품명·성분명(`#1E1E1E`), 리뷰 본문(`#353535`), 보조 메타(`#595959`, 대비 `>= 5.5:1` AA+). (`#FFFFFF` 대비 `#1E1E1E` `16.6:1` AAA)

### Hwahae Teal & Award Accents (`[실측]` `top_hexes`)
- **Hwahae Teal (`#00767A` `light_primary` / `#00A5AA` brand teal):** `[실측]` `#00A5AA`(6회) 브랜드 틸을 버튼·텍스트용 고대비 `#00767A`(`#FFFFFF` 텍스트 대비 `>= 5.1:1` AA)로 보정해 활성 피부타입 필터, 전성분 안전도 `1~2등급` 그래프, 핵심 CTA에 적용한다. (`#1E1E1E` on `#D5F6F6` 조합 병행)
- **Bright Mint Teal (`#19D7D2`, `#46E1DC`):** `[실측]` 4회 / 1회. 그래프 진행 바 하이라이트, 다크 모드 액센트, `성분 안전` 상태 도트.
- **Teal Surface Tints (`#F7FDFD`, `#D5F6F6`):** `[실측]` 2회 / 1회. `20가지 주의성분 0개` 요약 박스 및 안전 배지 배경.
- **Award Violet (`#6B3DB8`, Soft `#EBE1FA`, Tint `#FAF5FF`):** `[실측]` 2회 / 2회 / 1회. 화해 뷰티 어워드 1위 엠블럼 및 연령대별 추천 하이라이트.

### Dark Mode Adaptation (Night Ingredient Inspector)
- 다크 모드 전환 시 `#121415` 캔버스와 `#1C1F21` 원장 패널, `#2E3336` 보더를 적용하고 `#19D7D2` 브라이트 민트 틸을 주요 포인트로 사용해 야간에도 EWG 등급과 성분표의 명암 대비가 선명하게 유지된다.

---

## 3. Typography Rules

### Font Family (`[실측]` `font_families`)
- **Primary Variable Sans:** `"Pretendard Variable", -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", sans-serif` (`[실측]` 94회). 긴 한글 성분명과 숫자 평점·퍼센트(`94%`)의 조화가 뛰어나다.

### Type Scale (`[실측]` `font_sizes` 기반)

| Token | 실측 크기 (`[실측]` 빈도) | Weight | Line Height | 용도 |
|---|---|---|---|---|
| `{typography.display-lg}` | `32px` (3회) | `700` | `1.28` | 뷰티 랭킹 헤더, 제품 종합 평점(`4.82`) |
| `{typography.headline}` | `24px` (2회) | `700` | `1.35` | 제품 상세 타이틀, 성분 분석 섹션 헤더 |
| `{typography.section-title}` | `20px` (2회) | `700` | `1.40` | `급상승 랭킹`, `전성분 안전도` 소제목 |
| `{typography.card-title}` | `18px` (2회) | `600` | `1.40` | 랭킹 카드 제품명, 피부타입 매칭 카드 |
| `{typography.body-md}` | `15px` (6회, 최다) | `400` | `1.55` | 실사용자 리뷰 본문, 성분 효능 설명 |
| `{typography.body-sm}` | `14px` (4회) | `500` | `1.45` | 피부타입 필터 필(`민감성`, `건성`, `지성`), 버튼 |
| `{typography.meta-sm}` | `13px` (4회) | `400` | `1.40` | 브랜드명, 용량/가격(`30ml · 28,000원`) |
| `{typography.caption-xs}` | `12px` (5회) | `500` | `1.35` | EWG 등급(`1~2등급 안전`), 리뷰 수(`14,820개`) |
| `{typography.micro-badge}` | `10px` (4회) | `600` | `1.20` | `어워드 1위`, `주의성분 0` 마이크로 배지 |

### Principles
- **평점·성분 개수 정렬 (`tabular-nums`):** 별점(`4.82`), 안전 성분 개수(`24개`), 피부타입 만족도(`94%`)는 모두 `tabular-nums`로 고정해 필터를 바꿀 때 막대 그래프와 수치가 미세하게 떨리지 않게 한다.
- **성분명 줄바꿈:** `word-break: keep-all`을 적용해 `소듐하이알루로네이트` 같은 다음절 화학 성분명이 깨지지 않도록 한다.

---

## 4. Component Stylings

### Top Navigation (`top-nav`)
- 좌측 `화해 (Hwahae)` 틸 워드마크, 중앙 `[실측]` 섹션(`급상승 랭킹` | `전성분 분석` | `피부타입 맞춤` | `어워드`), 우측 `내 피부타입 설정` 버튼.

### Cosmetic Product & Safety Ledger Hero
- `./img/gen-botanical-skincare.jpg`(`AI 생성 이미지` 표기) 보태니컬 스킨케어 에셋과 제품 메타 카드(브랜드, 용량, 정가, `화해 랭킹 1위` `#EBE1FA`/`#6B3DB8` 어워드 배지)를 나란히 배치한다.

### Interactive Ingredient Safety Breakdown & Skin-Type Filter
- **피부타입 필터 필 (`99999px` 알약):** `전체`, `건성`, `지성`, `민감성`, `복합성` 5개 필을 클릭하면:
  - 해당 피부타입의 **만족도(`%`)**, **자극 없음 응답률(`%`)**, **유분·수분 밸런스 적합도** 막대 그래프(`#00A5AA` / `#19D7D2`)가 즉시 재계산된다.
  - 피부타입별 유의 성분 하이라이트(예: 지성 피부 → `유분 막힘 주의 성분 0개`, 민감성 → `인공향료·알코올 0개`) 및 실사용 리뷰 발췌(`예시 데이터`)가 갱신된다.
- **EWG 전성분 안전도 막대 & 성분표 (`8px` 카드):**
  - `EWG 1~2등급 안전 (24개)` · `3~6등급 보통 (2개)` · `7~10등급 위험 (0개)` 세그먼트 막대.
  - **`20가지 주의성분 0개` · `알레르기 유발성분 0개`** 인증 칩(`#F7FDFD` 바탕, `#00A5AA` 보더).
  - 전성분 상세 리스트에서 효능 필터(`전체 성분` / `수분·진정` / `기능성`) 전환 지원.

---

## 5. Layout Principles

### Spacing & Grid
- **Container Max Width:** `1200px`, 데스크톱 좌우 패딩 `24px`, 모바일 `16px`.
- **Ledger Split Layout:** 상단 제품 요약(`1fr : 1.15fr`) + 중단 전성분 안전도·피부타입 데이터 콘솔(`1.1fr : 0.9fr`) + 하단 `급상승 랭킹` 3열 비교 카드.

### Border Radius Scale (`[실측]` `border_radii`)
| 값 | 빈도 (`[실측]`) | 적용 대상 |
|---|---|---|
| `8px` | 8회 (최다) | 성분 분석 카드, 제품 요약 박스, 기본 CTA 버튼 |
| `4px` | 6회 | 어워드 배지, EWG 등급 사각 태그, 프로그레스 바 |
| `99999px` / `9999px` | 5회 / 2회 | 피부타입 필터 필, 주의성분 `0개` 인증 배지 |
| `12px` | 3회 | 히어로 스킨케어 이미지 프레임 |
| `50%` | 5회 | EWG 등급 원형 도트 인디케이터(`1~2` 그린/틸 원) |

---

## 6. Depth & Elevation

- **Ledger Plane Hierarchy:** 그림자 없이 `#FFFFFF`(개별 성분/제품 카드) ↔ `#F7F7F7`(통계 요약 원장) ↔ `#F7FDFD`(안전 성분 하이라이트)의 3단계 표면과 `1px solid #D8D8D8` 헤어라인만으로 데이터 계층을 구분한다.

---

## 7. Do's and Don'ts

### Do
- `#FFFFFF`·`#F7F7F7`·`#D8D8D8`의 깨끗한 원장 위에 `#00A5AA`/`#19D7D2` 화해 틸을 안전·신뢰 지표의 핵심 색으로 사용하라.
- `8px` 카드와 `99999px` 필터 필의 형태 대비를 일관되게 유지하라.
- `20가지 주의성분 0개`, `EWG 1~2 안전`, 피부타입별 적합도 수치는 모두 `tabular-nums`와 `예시 데이터` 표기를 함께 제공하라.

### Don't
- 검증되지 않은 과장된 효능 배너나 화려한 3D 그라데이션으로 성분 데이터의 객관성을 흐리지 마라.
- 틸(`#00A5AA`) 배경 위에 얇은 회색 글자를 올려 대비(Contrast)를 떨어뜨리지 마라(`#FFFFFF` 또는 `#D5F6F6` 바탕에 `#1E1E1E` / `#006B6E` 사용).
- `gen-botanical-skincare.jpg` 이미지에 `AI 생성 이미지` 표기를 누락하지 마라.

---

## 8. Responsive Behavior

| Breakpoint | Width | Key Changes |
|---|---|---|
| Desktop | `>= 1024px` | 제품 히어로 2단 + 성분 분석/피부타입 콘솔 2열 + 3열 랭킹 |
| Tablet | `768px ~ 1023px` | 콘솔 1열 스택 전환, 랭킹 카드 2열 재배치 |
| Mobile | `<= 767px` (`390px` 검증) | 피부타입 알약 필 가로 스크롤 또는 랩핑(`min-height: 44px`), 전성분 행 메타 정보 2줄 정돈, `overflow-x: hidden` 적용 |

---

## 9. Agent Prompt Guide

### Quick Color Reference
- **Beauty Ledger:** `Pure White (#FFFFFF)`, `Ledger Gray (#F7F7F7)`, `Hairline (#D8D8D8)`, `Ink (#1E1E1E)`
- **Hwahae Teal:** `Primary Teal (#00A5AA)`, `Bright Mint (#19D7D2)`, `Teal Tint (#F7FDFD)`, `Soft Teal (#D5F6F6)`
- **Awards:** `Award Violet (#6B3DB8)`, `Soft Violet (#EBE1FA)`

### Example Component Prompts
- "Design a Hwahae beauty data header on `#FFFFFF` with `1px solid #E8E8E8` bottom rule, `Pretendard Variable` typography, and section links (`급상승 랭킹 | 전성분 분석 | 피부타입 맞춤 | 어워드`)."
- "Build an interactive cosmetic ingredient safety breakdown card (`8px` radius, `1px solid #D8D8D8`) showing `EWG 1~2 안전 / 20가지 주의성분 0개`, a segmented `#00A5AA` / `#19D7D2` safety bar, and a filterable ingredient ledger (`예시 데이터`)."
- "Create `99999px` pill-shaped skin-type filters (`전체`, `건성`, `지성`, `민감성`, `복합성`) that update `tabular-nums` satisfaction scores and user review excerpts."
