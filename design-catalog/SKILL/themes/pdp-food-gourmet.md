---
id: pdp-food-gourmet
name: 산지 직송 아티장 식품 상세페이지 (컬리 PDP 벤치마크)
tagline: 딥 플럼(#5F0080) 포인트와 보관온도/원산지/영양성분표, 산지 수확 스토리 및 샛별배송 수령 가이드가 담긴 고신뢰 식품 상세페이지 표준
catalog_track: "benchmark"
region: "kr"
page_type: "commerce-detail"
industry_group: "commerce_detail"
benchmark_brand: "컬리 (Kurly)"
benchmark_platform: "이커머스 신선·미식 식품 상세페이지(PDP)"
benchmark_rank_note: "컬리 (Kurly) 공식 웹·앱 식품 PDP 실측 레퍼런스"
font_display: "Pretendard, -apple-system, BlinkMacSystemFont, \"Apple SD Gothic Neo\", sans-serif"
font_body: "Pretendard, -apple-system, BlinkMacSystemFont, \"Apple SD Gothic Neo\", sans-serif"
radius_card: 8px
radius_btn: 4px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F2F5F8"
light_text_main: "#1E1922"
light_text_muted: "#5A626A"
light_border: "#DFE4EB"
light_primary: "#5F0080"
dark_bg_base: "#141017"
dark_bg_subtle: "#1E1923"
dark_text_main: "#FAF7FC"
dark_text_muted: "#B6ACC0"
dark_border: "#352C3D"
dark_primary: "#C084FC"
domains:
  - 쇼핑몰 상세페이지
  - 신선식품·푸드 PDP
  - 샛별배송 · 원산지 UX
tags:
  - design-theme
  - theme/pdp-food-gourmet
  - region/kr
  - type/commerce-detail
  - industry/commerce_detail
default_mode: light
custom_preview: true
version: telemetry-2026
description: "컬리(kurly.com) 공식 웹사이트 실측 텔레메트리에 기반한 새벽배송·아티장 신선식품 상품 상세페이지(PDP) 디자인 시스템. 시그니처 컬리 퍼플(#5F0080)과 라이트 플럼(#8D4CC4), 특가 코랄(#FA622F), 콜드체인 아이스 표면(#F2F5F8)과 시안 민트(#4DBED7), 4px~10px 정돈된 모서리, Pretendard 타이포그래피로 샛별배송 도착 예측기, 옵션 수량·할인 계산기, 원산지·영양성분 원장을 구현한다."
colors:
  primary: "#5F0080"
  primary-hover: "#4B0066"
  primary-light: "#8D4CC4"
  primary-soft: "#F5EFFA"
  primary-tint: "#E8DBF3"
  promo-coral: "#FA622F"
  promo-coral-soft: "#FEEBE4"
  cold-cyan: "#4DBED7"
  cold-cyan-text: "#0B6E84"
  cold-cyan-soft: "#D8F1F6"
  cold-surface: "#F2F5F8"
  fresh-green: "#029568"
  on-primary: "#FFFFFF"
  canvas: "#FFFFFF"
  surface-soft: "#ECEFF3"
  ink: "#1E1922"
  ink-body: "#333333"
  ink-muted: "#5A626A"
  ink-subtle: "#848F9A"
  hairline: "#DFE4EB"
  hairline-mid: "#BCC4CC"
  dark-canvas: "#141017"
  dark-surface: "#1F1924"
  dark-ink: "#FAF7FC"
  dark-border: "#352C3D"
typography:
  product-title:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, \"Apple SD Gothic Neo\", sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.32
    letterSpacing: -0.02em
  price-display:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -0.02em
  section-title:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.38
    letterSpacing: -0.015em
  card-title:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: -0.01em
  body-md:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: -0.005em
  meta-sm:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.45
    letterSpacing: 0
  caption-xs:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: 0
  micro-badge:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 10px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0.02em
rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 10px
  xl: 12px
  pill: 9999px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 28px
  xxl: 40px
  section: 56px
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline}"
    height: 60px
    padding: "0 24px"
  cold-chain-banner:
    backgroundColor: "{colors.cold-surface}"
    accentColor: "{colors.cold-cyan}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "14px 16px"
  buy-cta-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.card-title}"
    rounded: "{rounded.xs}"
    height: 50px
  promo-discount-badge:
    backgroundColor: "{colors.promo-coral-soft}"
    textColor: "{colors.promo-coral}"
    rounded: "{rounded.xs}"
    padding: "3px 8px"
  nutrition-table-row:
    backgroundColor: "{colors.canvas}"
    altBackgroundColor: "{colors.cold-surface}"
    borderColor: "{colors.hairline}"
    padding: "12px 14px"
  mobile-sticky-bar:
    backgroundColor: "{colors.canvas}"
    borderTop: "1px solid {colors.hairline}"
    padding: "12px 16px"
---

# 산지 직송 아티장 식품 상세페이지 (컬리 PDP 벤치마크) (`pdp-food-gourmet`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P2` (Cold-Chain Dawn Delivery Predictor + Option/Discount Buy Box & Nutrition Ledger)
- **권역 · 유형:** 국내 (KR) · 이커머스 신선·미식 식품 상품 상세페이지 (PDP)
- **벤치마크 기준 기업:** **컬리 (Kurly)** (`https://www.kurly.com/main`)
  - `kurly`: `[실측]` HTTP `200` · HTML `348,114 bytes` · CSS 15블록, 변수 4개, hex 268종
- **실측 주요 헤딩 (`[실측]` `headings`):** `지금 가장 많이 담는 특가`, `1년을 기다려온 겨울의 맛`

---

## 1. Visual Theme & Atmosphere

컬리(Kurly, `https://www.kurly.com`) 상세페이지의 시각적 분위기는 **선도(Freshness)를 보증하는 냉장 풀 콜드체인(Cold-Chain)의 청결감**과 **프리미엄 미식 큐레이션의 깊이감**이 정밀하게 맞물린 구조다.

`[실측]` 텔레메트리(`CSS 15블록, hex 268종`)에서 가장 눈에 띄는 점은 보라색 일변도가 아니라, **`#DFE4EB`(13회)**·**`#F2F5F8`(13회, 최다 출현)**·**`#ECEFF3`(10회)** 같은 서늘하고 위생적인 아이스 그레이-블루 표면이 가장 넓은 면적을 차지하고 있다는 사실이다. 그 위를 **컬리 퍼플(`#5F0080`, 8회 / `#8D4CC4`, 11회)**이 브랜드 정체성과 장바구니 담기 CTA로 단단히 지탱하며, **특가 코랄(`#FA622F`, 10회)**이 실시간 할인율을, **콜드체인 시안(`#4DBED7`, 11회 / `#D8F1F6`, 7회)**이 `냉장 0~5℃ · 샛별배송` 신선 물류 신뢰를 직관적으로 전달한다.

타이포그래피는 **`'Pretendard'`(92회 + 24회 단독 주도)**가 원산지, 보관 온도, 100g당 단가, 영양성분표의 밀도를 깔끔하게 소화하며, 모서리는 **`4px`(6회 최다)**·**`10px`(4회)**·**`6px`(3회)**의 실용적인 라운딩으로 식료품 커머스 특유의 친근함과 신뢰를 균형 있게 잡는다.

**핵심 디자인 특징 (`[실측]` 근거):**
- **컬리 퍼플 & 콜드체인 시안 이중 축 (`[실측]`):** 구매/회원/신뢰 CTA는 `#5F0080`·`#8D4CC4`로, 냉장·냉동 물류 및 샛별배송 도착 시간 안내 위젯은 `#F2F5F8`·`#D8F1F6`·`#4DBED7`로 색 역할을 명확히 분리한다.
- **특가 코랄(`#FA622F`) 가격 집중 (`[실측]`):** `24%` 즉시 할인율과 마감 임박 타임 세일 배지에만 `#FA622F`를 배치해 시선 분산을 막는다.
- **샛별배송 도착 예측기:** 권역(`수도권·충청 샛별배송` / `영남·호남 하루배송` / `제주 익일`)과 주문 시각(`23시 전 주문`)에 따라 `내일 아침 7시 전 문 앞 도착` 예정 시각과 냉매 포장 규격이 실시간 업데이트된다.
- **100g당 단가·영양·원산지 원장:** 중량 옵션(`1박스 1.2kg` / `대용량 2.4kg` / `선물세트`)과 수량 변경 시 100g당 단가와 총 할인 금액이 `tabular-nums`로 자동 계산된다.

---

## 2. Color Palette & Roles

> `[실측]` 출처: `https://www.kurly.com/main` (`top_hexes` 268종 중 상위 빈도 실측)

### Cold-Chain Surfaces & Hairlines
- **Pure Kitchen White (`#FFFFFF` / `{colors.canvas}`):** 제품 메인 갤러리, 바이박스 배경, 상품 상세 원장.
- **Cold-Chain Ice Mist (`#F2F5F8` / `{colors.cold-surface}`, `#ECEFF3` / `{colors.surface-soft}`):** `[실측]` `#F2F5F8`(13회 최다), `#ECEFF3`(10회). 샛별배송 도착 예측 위젯, 냉장 보관(`0~5℃`) 안내 카드, 영양성분표 교차 행.
- **Cool Hairlines (`#DFE4EB`, `#BCC4CC`):** `[실측]` `#DFE4EB`(13회 최다), `#BCC4CC`(9회). 옵션 구분선, 원산지·알레르기 고시 표 테두리.
- **Ink Hierarchy (`#1E1922`, `#333333`, `#5A626A`, `#848F9A`):** `[실측]` `#848F9A`(7회). `#FFFFFF` 대비 본문 `#1E1922` `17.2:1`(AAA), 보조 `#5A626A` `6.1:1`(AA+).

### Kurly Purple, Coral & Fresh Accents (`[실측]` `top_hexes`)
- **Kurly Signature Purple (`#5F0080` / `{colors.primary}`, Light `#8D4CC4`, Soft `#F5EFFA`):** `[실측]` `#8D4CC4`(11회), `#5F0080`(8회), `#672091`(6회), `#F5EFFA`(6회). 장바구니 담기 CTA(`#FFFFFF` 대비 `11.68:1` AAA), 컬리 Only 배지, 선택 옵션 테두리.
- **Kurly Promo Coral (`#FA622F` / `{colors.promo-coral}`, Soft `#FEEBE4`):** `[실측]` `#FA622F`(10회), `#FEEBE4`(5회). 할인율 숫자(`24%`) 및 한정 수량 강조. (단독 작은 본문에는 대비 보강을 위해 `#C84014` 또는 `#FEEBE4` 배지 위 굵은 `#B8360D` 사용 권장)
- **Cold-Chain Cyan (`#4DBED7`, Soft `#D8F1F6`, Tint `#F4FBFD`):** `[실측]` `#4DBED7`(11회), `#D8F1F6`(7회), `#F4FBFD`(7회). `샛별배송 · 냉장 0~5℃` 물류 상태 배지(`#0B6E84` 텍스트와 조합 시 `5.7:1` AA 준수).
- **Origin Verified Green (`#029568`):** `[실측]` 6회. `GAP 인증 · 당일 새벽 수확` 산지 신뢰 마크.
- **Dark Mode Adaptation:** 다크 모드(`?mode=dark`) 시 `#141017` 플럼 차콜 캔버스, `#1F1924` 바이박스 카드, `#352C3D` 보더, `#C084FC` 라벤더 플럼 액션 버튼(`#0F172A` 잉크 대비 `6.76:1`)으로 전환한다.

---

## 3. Typography Rules

### Font Family (`[실측]` `font_families`)
- **Primary Sans:** `'Pretendard', -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", sans-serif` (`[실측]` 116회 이상 압도적 주도).

### Type Scale (`[실측]` `font_sizes` 기반)

| Token | 실측 크기 (`[실측]` 빈도) | Weight | Line Height | 용도 |
|---|---|---|---|---|
| `{typography.price-display}` | `28px` (4회) | `700` | `1.20` | 대표 할인율(`24%`) 및 최종 할인가(`36,900원`, `tabular-nums`) |
| `{typography.product-title}` | `24px` (3회) | `700` | `1.32` | 상품명(예: `[아티장 오차드] 제주 한라봉·감귤 2종 테이스팅 박스`) |
| `{typography.section-title}` | `20px` (5회) | `700` | `1.38` | `산지 수확 & 테이스팅 노트`, `원산지·영양성분 원장` |
| `{typography.card-title}` | `16px` (14회) | `600` | `1.40` | 옵션 카드 타이틀, `장바구니 담기` CTA |
| `{typography.body-md}` | `14px` (15회 최다) | `400` | `1.60` | 상품 설명, 배송·보관 안내, 실구매 후기 |
| `{typography.meta-sm}` | `13px` (4회) | `500` | `1.45` | 100g당 단가(`100g당 3,075원`), 판매단위/중량 메타 행 |
| `{typography.caption-xs}` | `12px` (8회) | `500` | `1.35` | 알레르기 유발물질, `AI 생성 이미지` 캡션, 샛별배송 마감 카운트 |
| `{typography.micro-badge}` | `10px` (3회) | `700` | `1.20` | `Kurly Only`, `냉장 0~5℃`, `GAP 인증` 배지 |

### Principles
- **중량당 단가 & 영양표 가독성:** 식품 커머스에서 필수적인 `100g당 가격`, `열량(kcal)`, `당류(g)`, `나트륨(mg)` 수치는 모두 `tabular-nums`를 적용해 비교 시 혼동을 없앤다.
- **한글 줄바꿈:** 원재료명과 산지 이력이 문장 중간에 어색하게 끊기지 않도록 `word-break: keep-all`을 적용한다.

---

## 4. Component Stylings

### Cold-Chain Gallery & Kurly Header (`top-nav`)
- 상단바는 `컬리 (Kurly)` 로고 + `샛별배송 안내` 뱃지 + `상품 설명` · `원산지/영양표` · `고객 후기` 빠른 앵커 + 장바구니 배지로 구성한다.
- 좌측 갤러리(`./img/gen-fresh-grocery-morning.jpg`, `AI 생성 이미지` 표기 + `./img/stay-kaiseki-dining.jpg` + `./img/ths-tasty-dessert.jpg` 썸네일) 좌상단에 `냉장 0~5℃ · 샛별배송` 콜드체인 배지를 배치한다.

### Interactive Dawn Delivery Predictor & Option Calculator
- **샛별배송 도착 예측기 (`#F2F5F8` 콜드체인 카드):**
  - 배송 권역 버튼(`수도권·충청` / `대구·부산·울산` / `기타 전국`) 및 주문 시각 프리셋(`오늘 22:40 (마감 전)` / `오늘 23:20 (마감 후)`)을 클릭하면 `내일 아침 7시 전 도착` 여부와 `냉매(물 100% 친환경 아이스팩)` 스펙이 즉시 계산된다.
- **중량 옵션 & 수량 할인 계산기:**
  - 옵션 3종(`테이스팅 1.2kg`, `패밀리 2.4kg (추가 8% 할인)`, `기프트 보자기 세트 2.4kg`) + 수량 스테퍼(`1~10개`).
  - 선택 시 총 결제 금액, 할인 절약액(`-₩11,600`), **100g당 단가(`₩3,075`)**, 예상 적립금(`₩1,845`)이 실시간으로 갱신된다.
- **원산지·보관법·영양성분 원장:** `판매단위`, `중량/용량`, `원산지`, `보관방법`, `소비기한` 키-값 2열 표와 100g 기준 영양성분 대조표.

---

## 5. Layout Principles

### Spacing & Grid (`[실측]` `kurly`)
- **Container Max Width:** `1180px` (밀도 높은 한국형 식품 PDP 표준), 데스크톱 좌우 패딩 `24px`, 모바일 `16px`.
- **PDP Primary Split:** 좌측 이미지 갤러리(`48%`) + 우측 고밀도 바이박스(`52%`, `gap: 36px`), 좌측 갤러리 스티키 고정.
- **Detail Sections:** `산지 스토리 & 3단 신선 체크` → `영양성분 & 원산지/알레르기 고시 표` → `실구매자 테이스팅 리뷰`.

### Border Radius Scale (`[실측]` `kurly` `border_radii`)
| Token | 실측 값 (`[실측]` 빈도) | 적용 대상 |
|---|---|---|
| `{rounded.xs}` | `4px` (6회 최다) | 구매 CTA 버튼(`장바구니 담기`), 할인율 배지, 옵션 선택 칩 |
| `{rounded.sm}` | `6px` (3회) | 썸네일 프레임, 원산지 태그 |
| `{rounded.md}` | `8px` (2회) | 샛별배송 예측 카드, 영양성분 원장 패널 |
| `{rounded.lg}` | `10px` (4회) | 메인 식품 갤러리 프레임, 산지 스토리 카드 |
| `{rounded.pill}` | `9999px` | 보관 온도(`0~5℃`) 및 알레르기 체크 필 |

---

## 6. Depth & Elevation

- **Hygienic Flatness:** 그림자 남발을 피하고 `#FFFFFF`(바이박스) ↔ `#F2F5F8`(콜드체인 물류/표) ↔ `#F5EFFA`(컬리 멤버십 혜택)의 3단 표면과 `1px solid #DFE4EB` 보더로 위계를 정리한다.

---

## 7. Do's and Don'ts

### Do
- `#5F0080` 컬리 퍼플(구매/브랜드)과 `#F2F5F8`/`#4DBED7` 콜드체인(배송/보관온도)의 색 역할을 분명히 구분하라.
- `23시 전 주문 시 내일 아침 7시 전 도착` 안내와 `100g당 단가`, `원산지·보관온도·알레르기` 정보를 상단과 중단 원장에 빠짐없이 노출하라.
- `gen-fresh-grocery-morning.jpg`에 `AI 생성 이미지` 표기 및 모든 가격/영양 데이터에 `예시 데이터 (Sample dataset)`를 명시하라.

### Don't
- 코랄 오렌지(`#FA622F`)를 본문 전체 텍스트나 넓은 배경에 써서 눈을 피로하게 만들지 마라.
- 둥근 장난감 같은 과도한 라운딩(`24px+`)으로 신선식품의 정갈한 위생 신뢰감을 해치지 마라.
- 모바일(390px)에서 찜하기(하트) 버튼과 `장바구니 담기` 버튼이 44px 미만으로 줄어들지 않게 유지하라.

---

## 8. Responsive Behavior

| Breakpoint | Width | Key Changes |
|---|---|---|
| Desktop | `>= 960px` | 2열(`48% : 52%`) 스티키 식품 갤러리 + 바이박스, 2열 원산지/영양성분 테이블 |
| Tablet | `641px ~ 959px` | 갤러리 상단 + 바이박스 하단 전환, 샛별배송 예측기 2열 정렬, 모바일 하단 구매 바 활성화 |
| Mobile | `<= 640px` (`390px` 검증) | 패딩 `16px`, 찜하기(`48px` 정방) + `장바구니 담기`(가변 `flex:1`) 하단 스티키 구매 바, 1열 원산지·영양성분 표 |

---

## 9. Agent Prompt Guide

### Quick Color Reference
- **Purple & Coral:** `Kurly Purple (#5F0080)`, `Plum Light (#8D4CC4)`, `Plum Tint (#F5EFFA)`, `Promo Coral (#FA622F)`
- **Cold-Chain & Fresh:** `Ice Mist (#F2F5F8)`, `Cold Cyan (#4DBED7)`, `Cyan Soft (#D8F1F6)`, `GAP Green (#029568)`
- **Ink & Hairlines:** `Plum Ink (#1E1922)`, `Muted Slate (#5A626A)`, `Ice Hairline (#DFE4EB)`

### Example Component Prompts
- "Create a Kurly-style gourmet food PDP with `#FFFFFF` canvas, `#F2F5F8` cold-chain dawn-delivery predictor card (`23시 전 주문 시 내일 아침 7시 전 도착`), `#FA622F` discount rate, and `#5F0080` `4px`-radius Add-to-Cart CTA."
- "Build an interactive weight option & quantity calculator that updates total KRW price, savings, and per-100g unit price in `tabular-nums`, paired with an origin/storage/nutrition table."
- "Design a mobile (`390px`) sticky bottom buy bar containing a `48px` wishlist toggle and full-width `#5F0080` Add-to-Cart button."
