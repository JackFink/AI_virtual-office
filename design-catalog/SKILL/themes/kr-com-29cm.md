---
id: kr-com-29cm
name: 감도형 매거진 커머스 PT (29CM 벤치마크)
tagline: 순백 갤러리(#FFFFFF/#F4F4F4)와 차콜 잉크(#1F1F1F), 쇼케이스 라벤더·퍼플(#99ACFF/#E476FF), '29CM Editorial' + 'Pretendard Variable'로 브랜드 스토리텔링(PT)을 펼치는 감도형 셀렉트샵 디자인 시스템
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "commerce"
benchmark_brand: "29CM (이구센티미터)"
benchmark_platform: "감도형 셀렉트샵 웹·앱"
benchmark_rank_note: "29CM (이구센티미터) 공식 웹·앱 대표 UX 레퍼런스"
domains:
  - 커머스·리테일
  - 감성 셀렉트샵
  - 브랜드 PT
tags:
  - design-theme
  - theme/kr-com-29cm
  - region/kr
  - type/brand-app
  - industry/commerce
default_mode: light
custom_preview: true
version: ruler-v2-telemetry
colors:
  primary: "#1F1F1F"
  on-primary: "#FFFFFF"
  accent-blue: "#375FFF"
  accent-indigo: "#334CFF"
  showcase-periwinkle: "#99ACFF"
  showcase-lilac: "#E476FF"
  showcase-sky: "#659EFF"
  showcase-orchid: "#E3BCFF"
  showcase-ice: "#A3F8FB"
  promo-red: "#FF4800"
  promo-amber: "#FF9100"
  canvas: "#FFFFFF"
  surface-gallery: "#F4F4F4"
  surface-soft: "#F5F5F5"
  surface-card: "#FFFFFF"
  ink: "#19191A"
  ink-editorial: "#1F1F1F"
  body: "#474747"
  muted: "#5D5D5D"
  muted-soft: "#6A6A6A"
  muted-light: "#8A8A8A"
  placeholder: "#A0A0A0"
  hairline: "#E4E4E4"
  hairline-strong: "#C4C4C4"
  dark-canvas: "#121214"
  dark-surface: "#1B1B1F"
  dark-elevated: "#242429"
  dark-border: "#32323A"
typography:
  editorial-xl:
    fontFamily: "'29CM Editorial', 'Pretendard Variable', sans-serif"
    fontSize: "30px"
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: "-0.025em"
  editorial-lg:
    fontFamily: "'29CM Editorial', 'Pretendard Variable', sans-serif"
    fontSize: "24px"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.02em"
  heading-md:
    fontFamily: "'Pretendard Variable', Pretendard, sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.015em"
  heading-sm:
    fontFamily: "'Pretendard Variable', Pretendard, sans-serif"
    fontSize: "18px"
    fontWeight: 600
    lineHeight: 1.35
  body-lg:
    fontFamily: "'Pretendard Variable', Pretendard, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.55
  body-md:
    fontFamily: "'Pretendard Variable', Pretendard, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
  body-sm:
    fontFamily: "'Pretendard Variable', Pretendard, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.45
  caption-md:
    fontFamily: "'Pretendard Variable', Pretendard, sans-serif"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.35
  micro-label:
    fontFamily: "'Pretendard Variable', Pretendard, sans-serif"
    fontSize: "11px"
    fontWeight: 600
    lineHeight: 1.25
rounded:
  none: "0px"
  xs: "2px"
  xxs: "3px"
  sm: "4px"
  md: "6px"
  lg: "8px"
  pill: "9999px"
spacing:
  xxs: "2px"
  xs: "4px"
  sm: "8px"
  md: "12px"
  base: "16px"
  lg: "24px"
  xl: "32px"
  xxl: "48px"
  section: "64px"
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-editorial}"
    borderBottom: "1px solid {colors.hairline}"
    height: "64px"
  editorial-tab:
    textColor: "{colors.muted}"
    activeTextColor: "{colors.ink-editorial}"
    fontWeight: 700
  showcase-card:
    backgroundColor: "{colors.surface-gallery}"
    rounded: "{rounded.xs}"
    border: "1px solid {colors.hairline}"
  pt-banner:
    backgroundColor: "{colors.ink-editorial}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
  special-order-badge:
    backgroundColor: "{colors.accent-blue}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xs}"
  promo-tag:
    backgroundColor: "{colors.promo-red}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xs}"
  product-card:
    backgroundColor: "{colors.surface-card}"
    mediaBackground: "{colors.surface-gallery}"
    rounded: "{rounded.xs}"
  pill-filter:
    backgroundColor: "{colors.surface-gallery}"
    activeBackgroundColor: "{colors.ink-editorial}"
    rounded: "{rounded.pill}"
---

# 감도형 매거진 커머스 PT — 29CM (`kr-com-29cm`)

- **기준 브랜드:** 29CM (이구센티미터) · `https://www.29cm.co.kr` `[실측]`
- **문서 성격:** `Ruler v2` CSS 변수(`--ruler-scale-color-*`) 및 Next.js 프로덕션 CSS 번들 실측 기반 디자인 시스템 명세
- **참고 범위:** `2026-12` 기준 HTTP 200 실측 (`html_bytes: 344,025`, CSS 6블록, CSS 변수 55개, hex 109종, 실측 내비게이션 10개) `[실측]`

---

## 1. Overview (개요 및 브랜드 정체성)

29CM(이구센티미터)는 "모든 취향 곁에, 29CM"라는 선언처럼 단순 가격 비교를 넘어 **브랜드의 철학과 라이프스타일을 매거진 형식으로 설득하는 감도형 셀렉트샵**이다 `[실측]`. 실측 내비게이션 메뉴(`Special-Order`, `Showcase`, `PT`, `29Magazine`, `BEST`, `Event`, `Lookbook`) 자체가 커머스를 하나의 전시·프레젠테이션(PT) 매체로 정의한다 `[실측]`.

시각 구조는 **순백 갤러리 캔버스(`#FFFFFF`) + 스튜디오 그레이(`#F4F4F4`) + 차콜 잉크(`#1F1F1F`)**가 90%의 골격을 이루며, 여기에 `Showcase`와 `Special-Order` 등 에디토리얼 캠페인 슬라이더 구간에서만 **페리윙클 라벤더(`#99ACFF`)**, **라일락(`#E476FF`)**, **코발트(`#375FFF`)**, **레드 오렌지(`#FF4800`)** 등 스펙트럼 액센트가 절제되어 등장한다 `[실측]`.

- **디자인 철학:** "물건이 아니라 취향을 제안하는 직각 갤러리 프레임"
- **핵심 시각 토큰:** `--font-pretendard: "Pretendard Variable"`, `--font-29cm-editorial: "29CM Editorial"`, `--ruler-scale-color-gray-100: #f4f4f4`, `2px~4px` 직각 카드 모서리 `[실측]`
- **시안 가상 브랜드명:** `EDITION 29 GALLERY` *(라이브 프리뷰 내 가상 예시 표기)*

---

## 2. Colors (컬러 시스템 및 대비 규칙)

### 2.1 실측 Ruler 컬러 스케일 및 빈도 (`[실측]`)
`29cm.co.kr` 프로덕션 CSS에서 추출된 `--ruler-scale-color-*` 체계와 상위 실측 hex 분포는 다음과 같다 `[실측]`:

| 계층 | 토큰명 | Hex | 실측 근거 | 용도 |
|---|---|---|---|---|
| 그레이 00 (캔버스) | `{colors.canvas}` | `#FFFFFF` | `--ruler-scale-color-gray-00` `[실측]` | 전체 갤러리 배경, 카드 표면 |
| 그레이 100 (갤러리) | `{colors.surface-gallery}` | `#F4F4F4` | `--ruler-scale-color-gray-100` (7회) `[실측]` | 이미지 플레이트, 스페셜 오더 박스 |
| 그레이 200 (보더) | `{colors.hairline}` | `#E4E4E4` | `--ruler-scale-color-gray-200` (4회) `[실측]` | 1px 에디토리얼 구분선 |
| 그레이 500 (보조) | `{colors.muted}` | `#5D5D5D` | `--ruler-scale-color-gray-500` (5회) `[실측]` | 서브 내비, 날짜·매거진 메타 |
| 그레이 600 (본문) | `{colors.body}` | `#474747` | `--ruler-scale-color-gray-600` `[실측]` | 장문 PT 에세이 본문 |
| 그레이 900 (잉크) | `{colors.ink}` | `#19191A` | `--ruler-scale-color-gray-900` `[실측]` | 메인 헤드라인, 1차 내비 |
| 에디토리얼 잉크 | `{colors.ink-editorial}` | `#1F1F1F` | Top Hex 8회 `[실측]` | 상품 제목, 룩북 프레임 캡션 |
| 쇼케이스 페리윙클 | `{colors.showcase-periwinkle}` | `#99ACFF` | Top Hex 8회 `[실측]` | 쇼케이스 슬라이드 그래픽/포인트 |
| 쇼케이스 라일락 | `{colors.showcase-lilac}` | `#E476FF` | Top Hex 6회 `[실측]` | 스페셜 오더/기획전 배너 포인트 |
| 룰러 블루 500 | `{colors.accent-blue}` | `#375FFF` | `--ruler-scale-color-blue-500` (4회) `[실측]` | 브랜드 팔로우, 필터 활성 링크 |
| 룰러 레드 500 | `{colors.promo-red}` | `#FF4800` | `--ruler-scale-color-red-500` `[실측]` | 단독 할인율, 한정 수량 임박 |

### 2.2 명암비 및 색채 절제 규칙
- `#1F1F1F` 잉크와 `#FFFFFF` 캔버스 대비는 `16.4:1`, `#5D5D5D` 보조 텍스트와 `#FFFFFF` 대비는 `6.7:1`로 모든 본문 구간이 WCAG AA/AAA 기준을 상회한다.
- `#99ACFF`(라벤더)와 `#E476FF`(라일락)은 밝은 파스텔 채도이므로 흰 텍스트를 직접 올리지 않고, `#1F1F1F` 짙은 잉크 텍스트와 조합하거나 어두운 PT 히어로(`#19191A`) 위의 포인트 그래픽으로만 사용한다.

---

## 3. Typography (타이포그래피 스케일 및 계층)

29CM은 자체 디스플레이 서체인 **`29CM Editorial`**(6회 실측)과 **`Pretendard Variable`**(92회 최다 실측, `--font-weight-extrabold: 800`)의 이중 서체 구조를 공식 CSS 변수로 정의한다 `[실측]`.

### 3.1 실측 타이포그래피 스케일 (`[실측]`)

| 토큰 | 실측 크기 | 실측 빈도 | 서체 스택 | 용도 |
|---|---|---|---|---|
| `{typography.editorial-xl}` | `28px~30px` | 3회 / 5회 | `'29CM Editorial', 'Pretendard Variable'` | PT·Showcase 대형 에세이 헤드라인 `[실측]` |
| `{typography.editorial-lg}` | `24px` | 13회 | `'29CM Editorial', 'Pretendard Variable'` | 스페셜 오더 타이틀, 섹션 오프너 `[실측]` |
| `{typography.heading-md}` | `20px~22px` | 12회 / 8회 | `'Pretendard Variable'` | 29Magazine 카드 제목, 브랜드 관명 `[실측]` |
| `{typography.heading-sm}` | `18px` | 13회 | `'Pretendard Variable'` | 상품 가격(`tabular-nums`), 큐레이션 소제목 `[실측]` |
| `{typography.body-lg}` | `16px` | 11회 | `'Pretendard Variable'` | 리드 문구, 에디터 노트 `[실측]` |
| `{typography.body-md}` | `14px` | 15회 (최다) | `'Pretendard Variable'` | 기본 본문, 상품명, 내비 링크 `[실측]` |
| `{typography.body-sm}` | `13px` | 10회 | `'Pretendard Variable'` | 브랜드명 서브, 캡션 설명 `[실측]` |
| `{typography.caption-md}` | `12px` | 11회 | `'Pretendard Variable'` | 좋아요/리뷰 수, 날짜 메타 `[실측]` |
| `{typography.micro-label}` | `10px~11px` | 8회 / 8회 | `'Pretendard Variable'` | `PT`, `SPECIAL`, `ONLY` 미니 태그 `[실측]` |

### 3.2 타이포그래피 원칙
- 영문 내비게이션(`Special-Order`, `Showcase`, `PT`, `29Magazine`, `BEST`, `Event`, `Lookbook`)과 한글 큐레이션 타이틀이 섞이므로 `Pretendard Variable`의 균일한 x-height를 기준으로 자간(`-0.02em`)을 맞춘다 `[실측]`.
- 모든 가격·발매 회차(`EP.42`)·슬라이드 인덱스(`01 / 03`)에는 `font-variant-numeric: tabular-nums`를 적용한다.

---

## 4. Layout & Spacing (레이아웃 그리드 및 여백 시스템)

- **최대 폭:** `1320px` 갤러리 컨테이너(넉넉한 좌우 호흡과 1px 분할선).
- **내비게이션 아키텍처:** 상단 유틸리티(`마이페이지 | 좋아요 | 장바구니`) 아래 메인 에디토리얼 바(`Special-Order | Showcase | PT | 29Magazine | BEST | Event | Lookbook`)를 배치하는 2단 또는 통합 매거진 헤더 구조를 따른다 `[실측]`.
- **시그니처 비대칭 레이아웃:**
  1. **Showcase 인터랙티브 슬라이더:** 풀와이드 또는 `8:4` 비율의 대형 에디토리얼 슬라이드(인디케이터 바 + 이전/다음 전환 + `#99ACFF`/`#E476FF` 악센트 태그).
  2. **PT & Special-Order 매거진 섹션:** 사진과 장문 스토리텔링이 나란히 놓이는 `1:1` 또는 `5:7` 2열 그리드.
  3. **취향 셀렉션 카탈로그:** `2px~4px` 직각 이미지 프레임 위에 군더더기 없는 브랜드명-상품명-가격 3단 메타.

---

## 5. Elevation & Shapes (입체감, 테두리 및 곡률 문법)

### 5.1 실측 Border Radius 분포 (`[실측]`)
`29cm.co.kr`은 곡률을 극도로 절제한 **직각 매거진 문법**이 특징적이다 `[실측]`:

- **`2px` (8회, 최다 실측):** 에디토리얼 사진 프레임, 상품 썸네일, 사각 버튼 `[실측]`
- **`9999px` / `50%` (7회 / 4회):** 슬라이드 도트, 아바타, 일부 카테고리 필터 필 `[실측]`
- **`4px` (4회):** PT 배너 카드, 드롭다운 메뉴 `[실측]`
- **`6px` / `8px` (3회 / 2회):** 모달, 바텀시트(`8px 8px 0 0` 실측) `[실측]`

### 5.2 표면 분리 전략
- 그림자(`box-shadow`) 없이 `#FFFFFF` ↔ `#F4F4F4`의 톤 차이와 `rgba(93, 93, 93, 0.08~0.24)`(`--ruler-scale-color-gray-alpha-200/300`) 알파 헤어라인으로 잡지 지면 같은 선명한 분할을 유지한다 `[실측]`.

---

## 6. Components (핵심 컴포넌트 스펙)

1. **Showcase 에디토리얼 슬라이더 (`showcase-card`)**
   - `2px` 모서리, `16:10` 또는 `16:9` 고해상도 화보, 좌측 하단 또는 인접 패널에 슬라이드 번호(`01 / 03`), 라벤더(`#99ACFF`)·라일락(`#E476FF`) 포인트 라인, 에디터 타이틀을 배치한다.
2. **PT 브랜드 프레젠테이션 블록 (`pt-banner`)**
   - `#1F1F1F` 다크 차콜 배경 위 `#FFFFFF` 장문 에세이 리드, 브랜드 철학 요약, `Special-Order` 예약 CTA로 구성된다.
3. **29CM 상품 셀렉션 카드 (`product-card`)**
   - `radius: 2px`, `#F4F4F4` 이미지 배경, 우하단 절제된 하트 아이콘(`좋아요` 카운트 연동), 하단 텍스트는 브랜드(12px bold) + 상품명(14px) + 할인율(`#FF4800`)/가격(15px `tabular-nums`)만 남겨 여백을 확보한다.
4. **에디토리얼 네비게이션 탭 (`editorial-tab`)**
   - `Special-Order | Showcase | PT | 29Magazine | BEST`가 `44px` 이상 클릭 영역과 `2px solid #1F1F1F` 하단 활성 인디케이터로 동작한다.

---

## 7. Interactive & Motion (인터랙션, 상태 변화 및 모션)

- **Showcase 슬라이더 제어:** 이전/다음 버튼과 하단 인덱스 인디케이터 클릭으로 화보·캡션·컬러 포인트가 즉시 전환된다(`220ms cubic-bezier(0.22, 1, 0.36, 1)`).
- **에디토리얼 채널 필터:** `Special-Order` / `Showcase` / `PT` 탭 선택 시 해당 큐레이션 뷰와 연계 상품 리스트가 부드럽게 필터링된다.
- **좋아요 토글:** 카드의 하트 버튼 클릭 시 즉시 상단 `좋아요` 카운터가 증감하며, 활성 상태는 `#FF4800` 또는 `#1F1F1F` 솔리드로 표시된다.
- **모션 저감:** `prefers-reduced-motion: reduce` 시 슬라이드 트랜지션과 이미지 호버 줌을 즉시 제거한다.

---

## 8. Responsive Behavior (반응형 브레이크포인트 및 터치 타겟)

| 브레이크포인트 | 너비 구간 | 레이아웃 변환 |
|---|---|---|
| Mobile | `< 640px` (`390px` 기준) | 내비게이션 가로 스크롤 탭, Showcase 1열 스택, 상품 카드 2열(`gap: 12px`), `44px` 터치 영역 |
| Tablet | `640px ~ 1023px` | Showcase `7:5` 2열, 상품 카드 3열(`gap: 16px`) |
| Desktop | `1024px ~ 1440px` (`1440px` 기준) | Showcase 와이드 + 사이드 에세이, 상품 카드 4열(`gap: 20px`), 최대 폭 `1320px` |

---

## 9. Do's, Don'ts & Known Gaps (실무 적용 원칙 및 실측 공백)

### Do
- 카드와 사진 프레임 모서리를 `2px~4px` 직각에 가깝게 유지해 잡지·전시 도록 같은 감도를 지킨다 `[실측]`.
- `#99ACFF`·`#E476FF` 쇼케이스 액센트는 슬라이더와 기획전 태그에만 제한적으로 사용해 순백 갤러리 톤을 해치지 않는다 `[실측]`.
- 상단 내비게이션에 `Special-Order`, `Showcase`, `PT` 같은 29CM 고유의 에디토리얼 메뉴 구조를 반영한다 `[실측]`.

### Don't
- `16px~24px`의 둥글고 폭신한 카드 반경이나 두꺼운 카드 그림자를 사용하지 않는다.
- 상품 카드 안에 할인 쿠폰·배송 배지·별점을 빼곡하게 채워 매거진의 여백 호흡을 깨뜨리지 않는다.

### Known Gaps (`[실측]` 한계)
- **Heading 태그 부재:** `29cm.co.kr` 정적 응답에서 `headings` 배열이 비어 있어(`[]`), 실제 DOM 계층에서는 `<div>`/`<span>` 기반 스타일링 또는 CSR 렌더링을 사용하는 것으로 관측되었다 `[실측]`. 본 명세서의 시맨틱 헤딩(`h1`~`h3`)은 접근성 표준에 맞춰 보완 정의하였다.
- **`29CM Editorial` 웹폰트 라이선스:** 전용 디스플레이 폰트이므로 외부 프리뷰 및 오픈소스 환경에서는 `Pretendard Variable` 볼드(`700~800`) 및 세리프 폴백으로 대체한다.
