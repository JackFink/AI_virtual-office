---
id: kr-mob-stayfolio
name: 건축 큐레이션 파인 스테이 (스테이폴리오 벤치마크)
tagline: 갤러리 화이트(#FAFAFA/#FFFFFF)와 건축 잉크(#181818/#1A1A1A), 1px 헤어라인(#E6E6E6), Pretendard·Abel 조판의 국내 파인 스테이 큐레이션 디자인 시스템
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "mobility_travel"
benchmark_brand: "스테이폴리오 (Stayfolio)"
benchmark_platform: "건축·디자인 숙소 큐레이션 플랫폼"
benchmark_rank_note: "스테이폴리오 (Stayfolio) 공식 웹(stayfolio.com) CSS 실측 및 모바일·웹 UX 벤치마크"
domains:
  - 모빌리티·여행
  - 파인 스테이
  - 건축 저널
tags:
  - design-theme
  - theme/kr-mob-stayfolio
  - region/kr
  - type/brand-app
  - industry/mobility_travel
default_mode: light
custom_preview: true
font_display: "\"Pretendard\", \"Abel\", \"Noto Serif KR\", -apple-system, sans-serif"
font_body: "Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 8px
radius_btn: 4px
border_width: 1px
shadow_card: none
light_bg_base: "#FAFAFA"
light_bg_subtle: "#F2F2F2"
light_text_main: "#181818"
light_text_muted: "#595959"
light_border: "#E6E6E6"
light_primary: "#1A1A1A"
dark_bg_base: "#141414"
dark_bg_subtle: "#1E1E1E"
dark_text_main: "#F2F2F2"
dark_text_muted: "#A8A8A8"
dark_border: "#2E2E2E"
dark_primary: "#F2F2F2"
description: "스테이폴리오(stayfolio.com) 실측 CSS 변수와 타이포그래피 스케일을 기반으로 구축한 건축 큐레이션 파인 스테이 디자인 시스템. 순백(#FFFFFF)과 웜 갤러리 그레이(#FAFAFA/#F2F2F2) 바닥 위에 먹색 잉크(#181818/#1A1A1A)와 1px 헤어라인(#E6E6E6)만을 남겨 숙소 사진과 공간 서사가 전면에 서도록 설계했다. Pretendard 중심의 정갈한 국문 본문에 Abel·Lato·DroidSerif-Italic 영문 매거진 포인트를 결합하고, 4px~8px의 절제된 모서리로 과장 없는 건축 화보집 감각을 유지한다."
colors:
  primary: "#1A1A1A"
  primary-hover: "#000000"
  primary-readonly: "#595959"
  on-primary: "#FFFFFF"
  ink: "#181818"
  ink-strong: "#171719"
  body: "#333333"
  muted: "#595959"
  muted-soft: "#767676"
  placeholder: "#949494"
  canceled: "#B7B7B7"
  canvas: "#FFFFFF"
  container: "#FAFAFA"
  surface-soft: "#F2F2F2"
  surface-alt: "#F5F5F5"
  hairline: "#E6E6E6"
  border-strong: "#CCCCCC"
  benefit-blue: "#0199F8"
  info-blue: "#017BC6"
  notice-orange: "#D77F21"
  error-red: "#DA3939"
  canvas-dark: "#141414"
  surface-dark: "#1E1E1E"
  ink-dark: "#F2F2F2"
typography:
  display-editorial:
    fontFamily: "Pretendard, Abel, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: "-0.02em"
  title-lg:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "-0.015em"
  title-md:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "-0.01em"
  nav-editorial:
    fontFamily: "Abel, Lato-Regular, Pretendard, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: "0.08em"
    textTransform: uppercase
  body-md:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.65
    letterSpacing: "-0.005em"
  body-sm:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: "0"
  caption-xs:
    fontFamily: "Pretendard, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: "0"
  journal-italic:
    fontFamily: "\"DroidSerif-Italic\", \"Noto Serif KR\", Georgia, serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "0"
rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 5px
  lg: 8px
  xl: 20px
  full: 100px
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
  cta-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    height: 44px
    padding: "0 20px"
  stay-card:
    backgroundColor: "{colors.canvas}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.lg}"
    shadow: none
  curator-chip:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.body}"
    rounded: "{rounded.sm}"
    height: 36px
---

# 건축 큐레이션 파인 스테이 (`kr-mob-stayfolio`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P4 (Editorial Split + Quiet Spec Rail)`
- **벤치마크 원본:** **스테이폴리오 (Stayfolio)** (`[실측]` `https://www.stayfolio.com`, HTTP `200`, `154,406 bytes`)
- **상위 내비게이션 구조 (`[실측]`):** `PROMOTION` | `JOURNAL` | `PRE-ORDER`

---

## 1. Visual Theme & Atmosphere

스테이폴리오(Stayfolio)의 화면 언어는 **"머무름 자체가 건축 전시가 되는 고요한 여백의 매거진"**이다. 일반적인 대중 숙박 OTA가 할인율 배지와 형광 원색 CTA로 클릭을 재촉하는 것과 달리, 스테이폴리오는 `[실측]` CSS 변수 `--color-background: #ffffff`, `--color-container: #fafafa`, `--gray-50: #f2f2f2`의 무채색 갤러리 캔버스 위에 `--color-primary: #1a1a1a`와 `#181818` 먹색 잉크만을 올려 건축 사진이 지닌 빛·질감·온도를 방해하지 않는다.

`[실측]` HTML과 CSS 번들 분석에서 확인된 `nav_items`는 단 3개(`PROMOTION`, `JOURNAL`, `PRE-ORDER`)로 극도로 압축되어 있다. 이는 플랫폼을 단순 예약 도구가 아니라 **기획전(Promotion) · 건축 비평지(Journal) · 신축 오픈 선예약(Pre-order)**이라는 세 축의 편집국으로 포지셔닝하는 전략을 보여준다. 모든 카드와 이미지 프레임은 `4px`~`8px`의 날렵하면서도 딱딱하지 않은 모서리(`border_radii`: `5px`, `8px`, `4px`)를 사용하며, 카드 간 구분은 그림자 대신 `1px solid #E6E6E6`(`--color-border-02`) 헤어라인과 충분한 여백으로 해결한다.

**Key Characteristics:**
- **무채색 갤러리 규율 (`[실측]`):** `#E6E6E6`(28회), `#181818`(27회), `#1A1A1A`(18회), `#F2F2F2`(17회), `#FAFAFA`(10회) 순으로 무채색 스케일이 전체 CSS의 90% 이상을 지배한다.
- **압축된 영문 대문자 내비게이션 (`[실측]`):** `PROMOTION | JOURNAL | PRE-ORDER` 3단 내비게이션이 `Abel` / `Lato` 자간 조판과 결합해 인쇄 잡지 목차 같은 인상을 준다.
- **예약 보조 시맨틱의 최소 점등 (`[실측]`):** `--color-benefit: #0199f8`, `--color-notice-orange: #d77f21`, `--color-error: #da3939` 같은 유채색은 오직 혜택 태그, 마감 임박, 오류 안내 등 필수 상태 표시에만 절제해 사용한다.
- **모노리스 먹색 CTA (`[실측]`):** 주요 예약·필터 확인 버튼은 `#1A1A1A` 바탕에 `#FFFFFF` 텍스트를 올리고 호버 시 `#000000`(`--color-primary-hover`)으로 조용히 깊어진다.

---

## 2. Color Palette & Roles

### Grayscale Gallery & Ink Tokens (`[실측]` CSS Variables & `top_hexes`)
- **Canvas White (`#FFFFFF` / `--color-background`):** 기본 페이지 캔버스 및 카드 배경. 사진의 화이트 밸런스를 왜곡하지 않는 중립 순백.
- **Gallery Stone (`#FAFAFA` / `--gray-25`, `--color-container`):** 큐레이션 필터 바, 견적 요약 패널, 서브 섹션 바닥 면.
- **Linen Hover (`#F2F2F2` / `--gray-50`, `--color-hover`):** 비활성 필터 칩, 호버 상태 행, 썸네일 플레이스홀더 배경.
- **Primary Ink (`#181818` · `#1A1A1A` / `--gray-900`, `--color-primary`):** 메인 제목, 스테이 이름, 주요 버튼 배경. `#FFFFFF` 대비 `17.4:1` 이상의 최상위 가독성 확보.
- **Content Secondary (`#333333` / `--color-content-01`, `#595959` / `--color-content-02`):** 공간 스토리 본문(`#333333`)과 건축가·지역·인원 메타 정보(`#595959`, `#FAFAFA` 대비 `6.7:1`).
- **Muted Metadata (`#767676` / `--color-content-03`, `#949494` / `--color-placeholder`):** 보조 캡션, 입력 힌트, 비활성 단계 표시.
- **Hairline Dividers (`#E6E6E6` / `--color-border-02`, `#CCCCCC` / `--color-border-01`):** `1px` 섹션 구분선 및 입력 필드 테두리.

### Semantic & Notification Accents (`[실측]` CSS Variables)
- **Benefit Sky (`#0199F8` / `--color-benefit`):** 프리오더 얼리버드, 단독 프로모션 태그 전용.
- **Info Ocean (`#017BC6` / `--color-info`):** 체크인 안내, 건축 도면 열람 링크.
- **Notice Amber (`#D77F21` / `--color-notice-orange`):** 잔여 객실 임박 알림 배지.
- **Critical Coral (`#DA3939` / `--color-error`):** 예약 불가 날짜, 취소 수수료 경고.

### Dark Mode Adaptation (Gallery Night Mode)
- 다크 모드 전환 시 캔버스는 `#141414`, 서브 패널은 `#1E1E1E`, 본문 잉크는 `#F2F2F2`, 보조 텍스트는 `#A8A8A8`, 헤어라인은 `#2E2E2E`로 전환해 야간 감상 시에도 전시 도록 같은 명암 질서를 유지한다.

---

## 3. Typography Rules

### Font Family (`[실측]` `font_families`)
- **Primary Korean & UI Sans:** `Pretendard` (`341회` 실측 — `cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9` 동적 서브셋). 본문, 스테이 타이틀, 필터, 요금표까지 전 영역의 중심축.
- **Editorial Display / Sub-Nav:** `Abel` (`--font-stack-abel`, `18회` 실측), `Lato-Light` / `Lato-Regular` / `Lato-Bold`. 영문 스테이 이름, `PROMOTION · JOURNAL · PRE-ORDER` 메뉴, 호실 번호 표기에 건축적인 수직 비례감을 부여한다.
- **Magazine Italic Accent:** `"DroidSerif-Italic"` (`1회` 실측, 국문 조합 시 `Noto Serif KR` 보조). 저널 인용구 및 큐레이터 코멘트에 활용.

### Type Scale & Hierarchy (`[실측]` `font_sizes` 기반)

| 역할 | 크기 | 굵기 | 행간 | 자간 | 용도 |
|---|---|---|---|---|---|
| Editorial Hero Title | `24px` | `600` | `1.35` | `-0.02em` | 기획전·이달의 스테이 헤드라인 |
| Section Heading | `20px` | `600` | `1.40` | `-0.015em` | 큐레이션 섹션 제목 (`JOURNAL`, `PRE-ORDER`) |
| Stay Card Title | `18px` | `600` | `1.40` | `-0.01em` | 숙소 카드 타이틀 |
| Editorial Lead Body | `16px` | `400` | `1.65` | `-0.005em` | 건축 스토리텔링 문단 (`word-break: keep-all`) |
| UI Body / Spec | `14px` | `400` | `1.55` | `0` | `[실측]` 최다 빈도(94회) — 숙소 스펙, 요금, 필터 |
| Sub-Nav / Meta | `13px` | `500` | `1.40` | `+0.06em` | 영문 상단 내비게이션, 지역·정원 라벨 |
| Caption / Micro | `12px` | `400` | `1.40` | `0` | 사진 캡션, 설계 크레딧, `tabular-nums` 금액 보조 |

### Principles
- **가격·날짜 숫자 정렬:** 모든 1박 요금(`₩420,000`), 면적(`142㎡`), 기준/최대 인원(`2/4명`)에는 `font-variant-numeric: tabular-nums`를 의무 적용한다.
- **한글 줄바꿈:** 건축 해설 문단에는 `word-break: keep-all`을 적용해 어절이 끊기지 않게 유지한다.

---

## 4. Component Stylings

### Buttons & Filter Chips
- **Primary Reserve CTA:** 배경 `#1A1A1A`, 텍스트 `#FFFFFF`, 높이 `44px` 이상, 모서리 `4px` (`{rounded.sm}`), 패딩 `0 20px`. 호버 시 `#000000`으로 전환하며 크기 확대나 그림자 변화를 주지 않는다.
- **Secondary Outline Button:** 배경 `#FFFFFF`, 텍스트 `#181818`, 테두리 `1px solid #CCCCCC`, 모서리 `4px`.
- **Region & Mood Curator Chip:** 기본 배경 `#F2F2F2`, 텍스트 `#333333`, 높이 `36px`~`40px`(모바일 터치 래퍼 `44px`), 모서리 `4px`~`20px`. 선택 시 배경 `#1A1A1A`, 텍스트 `#FFFFFF`로 반전.

### Architectural Stay Card
- **Photo Plate:** `16:10` 또는 `4:3` 비율의 건축 사진. 모서리는 `8px` (`{rounded.lg}`) 또는 `4px` (`{rounded.sm}`), 이미지 위에는 텍스트 오버레이를 올리지 않고 우상단 북마크 아이콘 또는 좌상단 최소 태그(`PRE-ORDER`, `NEW`)만 허용한다.
- **Metadata Block:** 숙소명(`18px` bold) 아래 `지역 · 숙소유형`과 `기준 인원 · 면적 · ₩가격 / 1박`을 여백으로 분리해 배치한다.

### Architect & Space Spec Sheet
- `1px solid #E6E6E6` 표 형식 또는 2열 그리드로 `설계(Architect)`, `위치(Location)`, `면적(Area)`, `체크인/아웃`, `공간 키워드`를 도록 캡션처럼 정돈한다.

---

## 5. Layout Principles

### Spacing System (`4px` / `8px` 기반)
- **Container Max Width:** 데스크톱 `1280px` 중앙 정렬, 좌우 여백 `32px`(모바일 `16px`).
- **Grid Structure:**
  - 상단 피처드 스페이스는 좌측 대형 사진(`7fr`) + 우측 에디토리얼 설명 및 빠른 견적 패널(`5fr`) 비대칭 2단 분할.
  - 하단 스테이 아카이브 그리드는 데스크톱 `3열`, 태블릿 `2열`, 모바일 `1열` (`gap: 24px`).
- **Whitespace Philosophy:** 카드 내부에 정보를 구겨 넣기보다 이미지 하단과 섹션 사이(`48px`~`72px`)에 넓은 숨 쉴 틈을 두어 갤러리 산책 리듬을 만든다.

### Border Radius Scale (`[실측]` `border_radii`)
| 값 | 빈도 (`[실측]`) | 적용 대상 |
|---|---|---|
| `0px` | 6회 | 섹션 풀블리드 디바이더, 테이블 행 |
| `4px` | 9회 | 주요 CTA 버튼, 입력창, 직각 인장 배지 |
| `5px` | 10회 | 큐레이션 태그, 소형 필터 칩 |
| `8px` | 9회 | 스테이 카드, 상세 견적 패널 컨테이너 |
| `20px / 100px` | 5회 / 4회 | 무드 필터 알약 칩(선택적 사용) |

---

## 6. Depth & Elevation

- **Flat Architectural Planes (No Shadow):** 스테이폴리오 시스템은 `box-shadow`를 사실상 사용하지 않는다. 위계는 `#FFFFFF`(카드) ↔ `#FAFAFA`(사이드 패널) ↔ `#F2F2F2`(칩/호버)의 3단계 명도 차이와 `1px solid #E6E6E6` 헤어라인으로만 구축한다.
- **Scrim & Elevation Token (`[실측]`):** `--color-elevation: rgba(26,26,26,0.3)`, `--color-opaque-01: rgba(26,26,26,0.8)`는 오직 모달 딤드 처리나 캘린더 팝오버에만 제한적으로 사용한다.

---

## 7. Do's and Don'ts

### Do
- **사진을 주인공으로 세워라:** 건축 사진 위에 불투명 그라데이션이나 대형 할인 문구를 덮지 말고, 사진 밖 하단 여백에 캡션과 가격을 분리 배치한다.
- **무채색과 단 한 번의 먹색 CTA:** 배경과 카드의 90% 이상을 `#FFFFFF`/`#FAFAFA`/`#E6E6E6`으로 비우고 `#1A1A1A` 버튼만 또렷하게 세운다.
- **영문 대문자 키워드 절제 사용:** `PROMOTION`, `JOURNAL`, `PRE-ORDER` 같은 잡지식 섹션 라벨은 `Abel`·`Pretendard`와 자간(`0.08em`)을 주어 정갈하게 배치한다.
- **실시간 견적 투명성:** 박 수 변경 시 `1박 요금 × 숙박 일수`가 즉시 `tabular-nums`로 계산되도록 한다.

### Don't
- **형광 핑크·네온 배지 남발 금지:** 대중형 커머스 특유의 깜빡이는 특가 카운트다운, 별점 5개 황금색 아이콘 도배를 피한다.
- **과도한 라운딩 금지:** 카드 모서리를 `20px` 이상 둥글게 깎아 장난감처럼 만들지 않는다(`4px`~`8px` 엄수).
- **다중 그림자 금지:** 카드마다 떠 있는 듯한 드롭 섀도를 넣지 않는다.

---

## 8. Responsive Behavior

| 브레이크포인트 | 폭 | 레이아웃 변화 |
|---|---|---|
| Mobile | `< 768px` | 상단 내비 `PROMOTION · JOURNAL · PRE-ORDER` 가로 스크롤/컴팩트 바 전환, 피처드 스페이스 1열 스택, 스테이 카드 1열(`16px` 여백), 우측 견적 패널 하단/모달형 인라인 배치. |
| Tablet | `768px ~ 1120px` | 스테이 카드 2열 그리드, 피처드 섹션 이미지·텍스트 비율 `1:1` 조정. |
| Desktop | `>= 1121px` | 최대 `1280px` 컨테이너 내 비대칭 에디토리얼 리드 + 3열 아카이브 그리드 + 인터랙티브 필터바. |

- **터치 타겟:** 모든 필터 칩, 숙소 선택 카드, 북마크 토글, 박 수 조절 버튼은 최소 `44×44px` 히트 영역을 보장한다.
- **모션 접근성:** `240ms cubic-bezier(0.22, 1, 0.36, 1)`의 잔잔한 페이드만 허용하며, `@media (prefers-reduced-motion: reduce)` 시 전환 시간을 `0ms`로 비활성화한다.

---

## 9. Agent Prompt Guide

### Quick Color Reference
- **Canvas & Surface:** `Pure White (#FFFFFF)`, `Gallery Stone (#FAFAFA)`, `Linen Soft (#F2F2F2)`
- **Ink & Hairline:** `Editorial Charcoal (#181818)`, `Primary Ink (#1A1A1A)`, `Body Ink (#333333)`, `Muted Meta (#595959)`, `Hairline (#E6E6E6)`
- **Semantic:** `Benefit Sky (#0199F8)`, `Notice Amber (#D77F21)`, `Error Red (#DA3939)`

### Example Component Prompts
- "Design an architectural stay curation header on `#FFFFFF` with a `1px solid #E6E6E6` bottom hairline, wordmark on the left, uppercase `PROMOTION | JOURNAL | PRE-ORDER` nav links in `13px` with `0.08em` tracking, and a subtle saved-stays counter on the right."
- "Build an asymmetric editorial stay showcase card with a `4:3` architectural photograph (`8px` radius, zero text overlay), architect & location specs in `#595959` `13px`, title in `#181818` `18px` Pretendard, and a flat `#1A1A1A` primary reservation button (`4px` radius, `44px` height)."
- "Create a region and mood curator filter bar using `#F2F2F2` chips (`4px` radius) that invert to `#1A1A1A` with `#FFFFFF` text on selection, updating a 3-column architectural stay grid and an interactive nights/price estimator."
