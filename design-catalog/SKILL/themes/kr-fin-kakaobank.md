---
id: kr-fin-kakaobank
name: 친화형 모바일 뱅킹 (카카오뱅크 벤치마크)
tagline: 시그니처 카카오 옐로우(#FFE300)와 16px~20px 둥근 계좌 카드, Pretendard Variable 타이포그래피 기반의 국내 친화형 인터넷은행 벤치마크
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "fintech"
benchmark_brand: "카카오뱅크 (KakaoBank)"
benchmark_platform: "모바일 앱 · 리테일 뱅킹"
benchmark_rank_note: "카카오뱅크 (KakaoBank) 공식 웹 실측 텔레메트리 및 리테일 뱅킹 UX 레퍼런스"
domains:
  - 금융·핀테크
  - 모바일 뱅킹
  - 저축·모임통장
tags:
  - design-theme
  - theme/kr-fin-kakaobank
  - region/kr
  - type/brand-app
  - industry/fintech
  - telemetry-grounded
default_mode: light
custom_preview: true
font_display: "\"Pretendard Variable\", Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
font_body: "\"Pretendard Variable\", Pretendard, -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 16px
radius_btn: 12px
border_width: 1px
shadow_card: none
light_bg_base: "#F7F7F7"
light_bg_subtle: "#FFFFFF"
light_text_main: "#000000"
light_text_muted: "#666666"
light_border: "#DDDDDD"
light_primary: "#FFE300"
dark_bg_base: "#0F131A"
dark_bg_subtle: "#19202B"
dark_text_main: "#FAFAFA"
dark_text_muted: "#BBBBBB"
dark_border: "#2D3748"
dark_primary: "#FFE300"
description: >
  카카오뱅크(https://www.kakaobank.com) 공식 웹 실측 데이터 기반 디자인 시스템.
  시그니처 --primary(#FFE300) 옐로우와 #FFFFFF/#F7F7F7 리테일 캔버스, 순흑(#000000) 잉크,
  #007BFF·#00D080 기능성 포인트 컬러를 Pretendard Variable 및 16px~20px 라운드 카드와 결합해
  일상 금융의 진입 장벽을 낮춘 친화형 모바일 뱅킹 레퍼런스입니다.
colors:
  primary: "#FFE300"
  primary-ink: "#000000"
  primary-dark-accessible: "#8A5A00"
  accent-blue: "#007BFF"
  accent-indigo: "#425EFF"
  accent-mint: "#00D080"
  accent-danger: "#EC4343"
  canvas-light: "#FFFFFF"
  surface-soft: "#F7F7F7"
  surface-muted: "#F4F4F4"
  surface-subtle: "#FAFAFA"
  surface-tint: "#F9F9F9"
  canvas-dark: "#0F131A"
  surface-dark-card: "#19202B"
  ink: "#000000"
  body: "#444444"
  mute: "#666666"
  ash: "#777777"
  stone: "#888888"
  subtle-text: "#999999"
  hairline-light: "#DDDDDD"
  hairline-soft: "#EEEEEE"
  hairline-mid: "#CCCCCC"
  hairline-dark: "#2D3748"
  on-dark: "#FAFAFA"
  on-dark-mute: "#BBBBBB"
typography:
  display-hero:
    fontFamily: "Pretendard Variable"
    fontSize: 60px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -0.03em
  display-lg:
    fontFamily: "Pretendard Variable"
    fontSize: 42px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.025em
  display-md:
    fontFamily: "Pretendard Variable"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.28
    letterSpacing: -0.02em
  heading-lg:
    fontFamily: "Pretendard Variable"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: -0.02em
  heading-md:
    fontFamily: "Pretendard Variable"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: -0.015em
  heading-sm:
    fontFamily: "Pretendard Variable"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.38
    letterSpacing: -0.01em
  title-card:
    fontFamily: "Pretendard Variable"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
  body-lg:
    fontFamily: "Pretendard Variable"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.55
  body-md:
    fontFamily: "Pretendard Variable"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  body-sm:
    fontFamily: "Pretendard Variable"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.55
  label-md:
    fontFamily: "Pretendard Variable"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.45
  caption:
    fontFamily: "Pretendard Variable"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
rounded:
  none: 0px
  xs: 6px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  xxl: 24px
  pill: 30px
  full: 50%
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  xxxl: 48px
  section: 80px
  band: 112px
components:
  button-yellow-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 14px 24px
    height: 52px
  button-blue-action:
    backgroundColor: "{colors.accent-blue}"
    textColor: "#FFFFFF"
    typography: "{typography.label-md}"
    rounded: "{rounded.sm}"
    padding: 10px 18px
    height: 44px
  button-pill-filter:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.label-md}"
    rounded: "{rounded.pill}"
    padding: 10px 20px
    height: 44px
  account-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    border: "1px solid {colors.hairline-light}"
    rounded: "{rounded.lg}"
    padding: 24px
  saving-challenge-card:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.primary-ink}"
    rounded: "{rounded.xl}"
    padding: 28px
  badge-status-mint:
    backgroundColor: "rgba(0, 208, 128, 0.14)"
    textColor: "#006B42"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 4px 10px
  nav-bar:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline-soft}"
    height: 72px
  text-input:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    border: "1px solid {colors.hairline-mid}"
    rounded: "{rounded.md}"
    height: 48px
---

# 친화형 모바일 뱅킹 (카카오뱅크 벤치마크) (`kr-fin-kakaobank`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P3` (생활 금융 카드 스택)
- **실측 출처 (`[실측]`):** `https://www.kakaobank.com` (HTTP 200 · HTML 56,126 bytes · CSS 4블록 `reset.css` / `common.css` / `components.css` / `style_261120.css` / `pretendardvariable.css` · 32종 HEX 및 타이포·반경 분포)
- **권역 · 유형:** 국내 (KR) · 리테일 뱅킹 · 모바일 금융 벤치마크
- **시안 내 가상 서비스명:** `다정뱅크 (DajeongBank)` *(상표권 보호를 위해 라이브 HTML 프리뷰 내부에서는 가상 서비스명을 사용합니다.)*

---

## 1. Overview (개요 · 브랜드 조형 철학)

`[실측]` 카카오뱅크 공식 웹사이트(`https://www.kakaobank.com`)는 **"나의 첫 번째 AI 은행 카카오뱅크"**라는 메타 타이틀 아래, 기존 시중은행의 관료적인 블루-그레이 문법을 탈피하고 **카카오 옐로우(`--primary: #FFE300`)**를 순백(`#FFFFFF`) 및 라이트 그레이(`#F7F7F7`) 리테일 캔버스 위에 얹은 친화형 디자인 시스템을 운용합니다.

실측 CSS 블록(`style_261120.css` 외)에서 가장 두드러지는 구조는 **명확한 무채색 위계 + 옐로우 표면 대비 + 16px/20px 대형 라운드 카드**입니다. 흰 바탕 위에서 노란색 텍스트가 가독성 문제를 일으키는 함정을 피하기 위해, `#FFE300`은 오직 **표면 채움(CTA 버튼·대표 계좌/적금 카드)**으로만 사용하고 그 위의 모든 글자와 수치는 **순흑(`#000000`)**으로 눌러 WCAG AAA 수준의 대비(`15.8:1`)를 확보합니다.

**핵심 특징 (`[실측]` 기반):**
- **단일 변수 브랜드 스탬프:** CSS 변수 `--primary: #FFE300`을 중심으로, 기능별 시맨틱 컬러 `#007BFF`(액션 블루, 빈도 4), `#00D080`(긍정·인증 민트, 빈도 2), `#EC4343`(경고 레드), `#425EFF`(인디고 링크)를 엄격히 분리 배분.
- **16px·20px 라운드 지배력:** 전체 `border-radius` 실측 중 `16px`(43회)과 `20px`(35회)이 압도적 1·2위를 차지하며, 카드와 모임통장 위젯에 손에 감기는 친근한 촉감을 부여.
- **구어체 내비게이션과 rem 스케일:** GNB 내비게이션(`소개` · `서비스` · `ESG` · `미디어` · `투자정보` · `고객센터` · `인재영입`)과 `1.6rem`(51회), `1.8rem`(41회), `6rem`(히어로)의 정교한 `Pretendard Variable` 계층.

---

## 2. Colors (색상 시스템)

### Brand & Accent (`[실측]`)
- **Kakao Yellow (`{colors.primary}` — `#FFE300`)**: `--primary` 실측 변수. 모임통장/26주 적금 대표 배너, 메인 CTA 버튼 배경. **절대 흰 바탕 위 본문 텍스트로 사용하지 않고, `#000000` 잉크와 조합.**
- **Yellow Primary Ink (`{colors.primary-ink}` — `#000000`)**: 노란색 표면(`#FFE300`) 위 전용 텍스트(명도 대비 `15.8:1`).
- **Action Blue (`{colors.accent-blue}` — `#007BFF`)**: 실측 HEX 최다 빈도(4회). 중립 카드 내부의 '한도 조회', '금리 계산하기', '자세히 보기' 등 2차 텍스트 링크·버튼 포인트.
- **Emerald Mint (`{colors.accent-mint}` — `#00D080`)**: 실측 빈도(2회). 자동이체 성공, 우대금리 달성, 보안 인증 배지 배경(`rgba(0,208,128,0.14)` 위 딥 민트 텍스트 `#006B42`).
- **Indigo Link (`{colors.accent-indigo}` — `#425EFF`)**: AI 상담·신규 기능 안내 칩 포인트.
- **Alert Red (`{colors.accent-danger}` — `#EC4343`)**: 한도 초과, 입력 오류, 금리 하락 경고.

### Surface & Hairline (`[실측]`)
- **Canvas Light (`{colors.canvas-light}` — `#FFFFFF`)**: 메인 캔버스 및 주요 계좌 카드 표면.
- **Surface Soft (`{colors.surface-soft}` — `#F7F7F7`)**: 실측 빈도(2회). 섹션 교차 배경, 26주 적금 계산기 제어 패널 바탕.
- **Surface Muted (`{colors.surface-muted}` — `#F4F4F4`) / Subtle (`#FAFAFA`) / Tint (`#F9F9F9`)**: 보조 위젯·입력 필드 호버·요약 행 배경.
- **Hairline Light (`{colors.hairline-light}` — `#DDDDDD`)**: 실측 빈도(3회). 카드 외곽선 및 주요 구분선.
- **Hairline Soft (`{colors.hairline-soft}` — `#EEEEEE`)**: 리스트 행 간격·GNB 하단 1px 보더.
- **Dark Mode Adaptation (`#0F131A` / `#19202B`)**: 다크 모드 전환 시 `#0F131A` 슬레이트 바탕 위 `#19202B` 카드를 배치하고, `#FFE300` 버튼에는 여전히 `#000000` 잉크를 유지해 극성을 보존.

### Text Scale (`[실측]`)
- **Ink (`#000000`)**: 실측 빈도(2회). 헤드라인, 계좌 잔액, 노란색 카드 위 텍스트.
- **Body (`#444444`)**: 장문 금융 약관 및 상품 설명.
- **Mute (`#666666`)**: 실측 주요 보조 텍스트. 카드 부제목 및 이율 안내.
- **Ash / Stone (`#777777` / `#888888` / `#999999`)**: 메타데이터, 기준일시, 예금자보호 안내 푸터.

---

## 3. Typography (타이포그래피)

### Font Family (`[실측]`)
- **`Pretendard Variable`** (`pretendardvariable.css` 직접 서빙): `"Pretendard Variable", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`.
- 한글 자소 간 밸런스와 숫자 가변폭이 뛰어나며, 금융 금액·금리·주차 카운터에는 반드시 `font-variant-numeric: tabular-nums`를 선언해 자릿수 흔들림을 차단합니다.

### Hierarchy (`[실측] rem → 10px 기준 환산 스케일`)
| Token | Size (`[실측]` rem) | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-hero}` | `60px` (`6rem`, 6회) | 700 | 1.20 | -0.03em | 메인 히어로 헤드라인 ("나의 일상 속 유용한 금융") |
| `{typography.display-lg}` | `42px` (`4.2rem`, 4회) | 700 | 1.25 | -0.025em | 주요 서비스 섹션 타이틀 |
| `{typography.display-md}` | `40px` (`4rem`, 6회) | 700 | 1.28 | -0.02em | 26주 적금·모임통장 피처 오프너 |
| `{typography.heading-lg}` | `32px` (`3.2rem`, 9회) | 700 | 1.30 | -0.02em | 서브 밴드 및 계산기 결과 총액 |
| `{typography.heading-md}` | `28px` (`2.8rem`, 12회) | 600 | 1.35 | -0.015em | 모바일 히어로 클램프 및 핵심 지표 |
| `{typography.heading-sm}` | `24px` (`2.4rem`, 12회) | 600 | 1.38 | -0.01em | 계좌 요약 카드 잔액 |
| `{typography.title-card}` | `20px` (`2rem`, 24회) | 600 | 1.40 | 0 | 상품 카드 제목 |
| `{typography.body-lg}` | `18px` (`1.8rem`, 41회) | 400 | 1.55 | 0 | 리드 문구, 강조 리스트 |
| `{typography.body-md}` | `16px` (`1.6rem`, 51회) | 400 | 1.60 | 0 | 표준 본문, 내비게이션, 버튼 레이블 |
| `{typography.body-sm}` | `15px` (`1.5rem`, 23회) | 400 | 1.55 | 0 | 설명 보조 텍스트, 아코디언 본문 |
| `{typography.label-md}` | `14px` (`1.4rem`, 31회) | 600 | 1.45 | 0 | 칩·필터·세부 지표 레이블 |
| `{typography.caption}` | `12px` (`1.2rem`, 5회) | 400 | 1.40 | 0 | 법적 고지, 기준금리 주석 |

### Principles
- `word-break: keep-all`을 모든 한국어 제목·설명 문단에 기본 적용해 어절 중간 줄바꿈을 방지합니다.
- 금액(`4,820,000원`)과 금리(`연 5.50%`)는 `tabular-nums` 및 `font-weight: 700`으로 본문 설명과 시각적으로 분리합니다.

---

## 4. Layout (레이아웃 · 여백 그리드)

### Spacing System
- **4px 기반 그리드**: `4px` · `8px` · `12px` · `16px` · `20px` · `24px` · `32px` · `48px` · `80px` · `112px`.
- **카드 내부 여백**: 표준 계좌 카드 `24px`, 26주 적금·모임통장 시뮬레이터 패널 `28px~32px`.
- **밴드 간격**: 데스크톱 섹션 상하 `80px~112px`, 모바일 `48px~64px`.

### Grid & Container
- **최대 콘텐츠 폭**: `1160px` (좌우 패딩 `24px`, 모바일 `20px`).
- **히어로 2단 분할**: 좌측 구어체 카피·핵심 CTA(`#FFE300` 버튼) + 우측 계좌/라운지 비주얼 및 요약 카드.
- **상품·계산기 그리드**: 데스크톱 `2열 (1.1fr 0.9fr)` 또는 `3열 균등`, 태블릿 `2열`, 모바일 `1열` 스택.

### Whitespace Philosophy
- 불필요한 금융 용어나 다중 그래프를 한 카드에 몰아넣지 않고, 카드 1개당 **지표 1개 + 행동 1개** 원칙으로 충분한 호흡(`24px+` 내부 여백)을 유지합니다.

---

## 5. Elevation & Depth (입체감 · 깊이 체계)

| Level | Treatment | Use |
|---|---|---|
| 0 — Flat Canvas | `#FFFFFF` 또는 `#F7F7F7` 교차 밴드 | 전체 페이지 섹션 구분 |
| 1 — Hairline Card | `#FFFFFF` + `1px solid #DDDDDD` (그림자 없음) | 일반 예적금·모임통장·대출 비교 카드 |
| 2 — Brand Accent Block | `#FFE300` 솔리드 채움 (테두리 없음) | 26주 적금 하이라이트, 주거래 통장 배너 |
| 3 — Interactive Control | `1px solid #CCCCCC` + 포커스 시 `#007BFF` 링 | 금액 슬라이더, 주차 선택 칩, 입력 폼 |

- 그림자(`box-shadow`)나 네온 발광을 배제하고, **표면 명도 차이(`#FFFFFF` vs `#F7F7F7` vs `#FFE300`)와 `1px` 선**만으로 명확한 계층을 구축합니다.

---

## 6. Shapes (모서리 · 도형 기하학)

### Border Radius Scale (`[실측]`)
| Token | Value (`[실측]` 빈도) | Use |
|---|---|---|
| `{rounded.lg}` | `16px` (43회 — 최다) | 표준 정보 카드, 계좌 요약 타일, 상품 비교 카드 |
| `{rounded.xl}` | `20px` (35회 — 2위) | 대형 히어로 피처 패널, 적금 시뮬레이터 박스 |
| `{rounded.pill}` | `30px` (8회) | 카테고리 필터 알약, 우대금리 상태 칩 |
| `{rounded.md}` | `12px` (5회) | Primary CTA 버튼, 입력 필드 |
| `{rounded.sm}` | `8px` (10회) | 소형 액션 버튼, 툴팁 |
| `{rounded.xs}` | `6px` (4회) | 인라인 상태 배지 (`자동이체 중`, `예시 데이터`) |
| `{rounded.full}` | `50%` (13회) | 아바타, 모임통장 멤버 배지, 26주 캐릭터 스탬프 |

### Photography Geometry
- 리테일 라운지 및 브랜드 사진(`./img/fin-private-lounge.jpg`)은 `16:10` 또는 `4:3` 비율에 `20px` 라운드 클리핑을 적용하며, `object-fit: cover`로 CLS를 방지합니다.

---

## 7. Components (컴포넌트 스펙)

### Buttons
- **`button-yellow-primary`**: 배경 `#FFE300`, 텍스트 `#000000` (Bold), 높이 `52px`, `border-radius: 12px`, 패딩 `14px 24px`. 한 뷰포트 내 핵심 과업 1개에만 배치.
- **`button-blue-action`**: 배경 `#007BFF`, 텍스트 `#FFFFFF`, 높이 `44px`, `border-radius: 8px`. 계산기 실행·상세 이동용.
- **`button-pill-filter`**: 배경 `#F7F7F7`(활성 시 `#000000` + `#FFFFFF` 텍스트), `border-radius: 30px`, 최소 높이 `44px`.

### Cards & Containers
- **`account-card`**: 배경 `#FFFFFF`, `1px solid #DDDDDD`, `border-radius: 16px`, 패딩 `24px`. 상단 계좌명+숨김 토글, 중단 `tabular-nums` 잔액, 하단 이체/조회 액션.
- **`saving-challenge-card`**: 배경 `#FFE300`, 텍스트 `#000000`, `border-radius: 20px`, 패딩 `28px`. 26주 적금 주차 진척도와 만기 예상 수령액 강조.

### Navigation & Inputs
- **`nav-bar`**: 높이 `72px`, `#FFFFFF` 배경, `1px solid #EEEEEE` 하단선. 좌측 워드마크, 중앙 메뉴(`소개`, `서비스`, `ESG`, `미디어`, `투자정보`, `고객센터`), 우측 앱 다운로드/공식 안내 CTA.
- **`text-input` / `range-slider`**: 높이 `48px`, `border-radius: 12px`, `1px solid #CCCCCC`. 슬라이더 썸(Thumb)은 터치 접근성 기준 `28px×28px` 이상 확보.

---

## 8. Do's and Don'ts (실무 규칙)

### Do
- `#FFE300` 표면 위 텍스트는 반드시 순흑(`#000000`)으로 처리해 `15.8:1` 고대비를 유지하세요.
- `16px`(카드)과 `20px`(대형 패널) 라운드를 주력으로 사용해 카카오뱅크 특유의 부드러운 생활 금융 톤을 지키세요.
- 계좌 잔액 옆에 **원탭 잔액 숨김(마스킹) 토글**을 배치하고, 모든 수치를 `tabular-nums`로 정렬하세요.
- 구어체 헤드라인("지금 바로 모임통장을 시작해 보세요")과 직관적 단위(`원`, `%`, `주`)를 우선 노출하세요.

### Don't
- 흰 바탕(`#FFFFFF`)이나 연회색(`#F7F7F7`) 위에 `#FFE300` 글씨를 직접 올려 명도 대비를 깨뜨리지 마세요.
- 보라-파랑 그라데이션이나 과도한 카드 그림자(`box-shadow`)를 넣지 마세요.
- 모바일 하단 탭이나 버튼 터치 영역을 `44px` 미만으로 축소하지 마세요.
- 실제 금융기관 사칭이나 실거래 API 연동처럼 오해되는 문구 없이 `예시 데이터`를 명확히 표기하세요.

---

## 9. Responsive Behavior (반응형 동작)

| Breakpoint | Width | Key Changes |
|---|---|---|
| Desktop XL | `>= 1280px` | `1160px` 컨테이너, 2단 히어로 + 3열 상품 카드 + 2단 이자 계산기 |
| Tablet | `768px ~ 1279px` | 2열 카드 그리드, 상단 내비게이션 핵심 4개 항목 유지 |
| Mobile | `<= 767px` (`390px` 기준) | 전 영역 1열 스택, 히어로 타이틀 `60px → 32px` 클램프, 하단 엄지 고정 CTA(`52px`) |

- **터치 타겟**: 모든 버튼·탭·토글은 `min-height: 44px` 준수.
- **오버플로 방지**: `box-sizing: border-box` 및 `overflow-x: hidden` 적용으로 `390px` 가로 스크롤 `0`.

---

## 10. Iteration Guide & Known Gaps

- **검수 체크:** 본 스펙 수정 시 1) `#FFE300` 위 `#000000` 대비, 2) `16px/20px` 라운드 일관성, 3) `tabular-nums` 숫자 정렬, 4) `prefers-reduced-motion: reduce` 대응을 우선 점검합니다.
- **Known Gaps (`[실측]` 한계):** 공개 웹 텔레메트리(`https://www.kakaobank.com`)는 기업 소개·상품 랜딩 중심이므로, 로그인 이후의 26주 적금 캐릭터 스탬프 및 모임통장 내부 피드 UI는 `[웹조사 기반]` 모바일 앱 UX 관행을 반영해 시뮬레이터로 재구성했습니다.
