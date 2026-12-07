---
id: toss-mobbin-ux
name: 토스 (Toss) — 하이 유틸리티 핀테크 UX
tagline: 순백 카드 아일랜드(#FFFFFF)와 쿨 미스트 바닥(#F2F4F6), 토스 블루(#3182F6), 100px 필 CTA와 Toss Product Sans 기반 대화형 카피의 국내 대표 핀테크 디자인 시스템
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "fintech"
benchmark_brand: "토스 (Toss)"
benchmark_platform: "모바일 앱 · 핀테크 UX 표준"
benchmark_rank_note: "국내 핀테크 Top 1 · toss.im & tosspayments.com 실측 텔레메트리 + TDS(Toss Design System) 기준"
domains:
  - 핀테크·생활 플랫폼 앱
  - 고사용성 SaaS·모바일 UX
  - Mobbin 패턴 기준
tags:
  - design-theme
  - theme/toss-mobbin-ux
  - region/kr
  - type/brand-app
  - industry/fintech
default_mode: light
custom_preview: true
version: tds-v4-telemetry
colors:
  primary: "#3182F6"
  primary-accessible: "#1B64DA"
  primary-pressed: "#2272EB"
  primary-soft: "#E8F3FF"
  primary-border-soft: "#C9E2FF"
  primary-sky: "#90C2FF"
  on-primary: "#FFFFFF"
  canvas: "#FFFFFF"
  surface-mist: "#F2F4F6"
  surface-subtle: "#F9FAFB"
  ink: "#191F28"
  ink-strong: "#333D4B"
  body: "#4E5968"
  muted: "#6B7684"
  muted-light: "#8B95A1"
  placeholder: "#B0B8C1"
  hairline: "#E5E8EB"
  hairline-strong: "#D1D6DB"
  semantic-red: "#F04452"
  semantic-red-deep: "#E42939"
  semantic-green: "#029359"
  semantic-mint: "#03B26C"
  semantic-amber: "#DD7D02"
  semantic-teal: "#0C8585"
  dark-canvas: "#101216"
  dark-surface: "#1C2026"
  dark-elevated: "#252B33"
  dark-border: "#2C323B"
typography:
  display-xl:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "56px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.03em"
  display-lg:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "48px"
    fontWeight: 700
    lineHeight: 1.24
    letterSpacing: "-0.025em"
  heading-lg:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "36px"
    fontWeight: 700
    lineHeight: 1.28
    letterSpacing: "-0.02em"
  heading-md:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "24px"
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: "-0.015em"
  title-lg:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.4
  title-md:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "17px"
    fontWeight: 600
    lineHeight: 1.45
  body-md:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.467
  body-sm:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.429
  caption-md:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1.4
  micro-label:
    fontFamily: "'Toss Product Sans', 'Pretendard Variable', Pretendard, -apple-system, sans-serif"
    fontSize: "12px"
    fontWeight: 600
    lineHeight: 1.334
rounded:
  xs: "4px"
  sm: "6px"
  md: "8px"
  btn: "10px"
  lg: "12px"
  xl: "16px"
  card: "20px"
  pill: "100px"
  full: "50%"
spacing:
  xxs: "4px"
  xs: "8px"
  sm: "12px"
  md: "16px"
  lg: "20px"
  xl: "24px"
  xxl: "32px"
  section-sm: "48px"
  section: "64px"
  section-lg: "88px"
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-strong}"
    borderBottom: "1px solid {colors.hairline}"
    height: "64px"
  pill-cta:
    backgroundColor: "{colors.primary}"
    hoverBackgroundColor: "{colors.primary-accessible}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
    height: "48px"
  soft-island:
    backgroundColor: "{colors.canvas}"
    canvasBehind: "{colors.surface-mist}"
    rounded: "{rounded.card}"
    border: "1px solid {colors.hairline}"
    padding: "24px"
  list-row:
    minHeight: "52px"
    backgroundColor: "{colors.surface-mist}"
    rounded: "{rounded.lg}"
    padding: "14px 16px"
  tds-badge:
    backgroundColor: "{colors.primary-soft}"
    textColor: "{colors.primary-accessible}"
    rounded: "{rounded.pill}"
    padding: "4px 12px"
---

# 토스 (Toss) — 하이 유틸리티 핀테크 UX (`toss-mobbin-ux`)

- **기준 브랜드:** 토스 (Toss · 주식회사 비바리퍼블리카) · `https://toss.im` & `https://www.tosspayments.com` `[실측]`
- **문서 성격:** `toss.im` 및 `tosspayments.com` 프로덕션 CSS 번들 실측 텔레메트리와 TDS(Toss Design System) 문헌 기반 설계 명세 `[실측]` `[웹조사 기반]`
- **실측 스냅샷 (`2026-12`):**
  - `toss.im`: HTTP 200 (`html_bytes: 46,251`, CSS 4블록, CSS 변수 55개, hex 34종, 내비 `회사소개 | 뉴스룸 | 채용`) `[실측]`
  - `tosspayments.com`: HTTP 200 (`html_bytes: 206,753`, CSS 12블록, `--tds-t-f11~f17` TDS 타이포 변수 55개, hex 156종) `[실측]`

---

## 1. Overview (개요 및 브랜드 정체성)

토스(Toss)는 **"금융부터 일상까지 마침내 토스 하나로"**라는 메타 선언처럼, 복잡한 금융 절차를 한 화면 한 과업(One-Focus)과 대화형 한국어 문장으로 재편한 대한민국 대표 핀테크 디자인 시스템이다 `[실측]` `[웹조사 기반]`. 10원 송금과 무료 신용조회로 시작해 토스뱅크·토스증권·토스페이먼츠·토스플레이스로 확장되면서도, 시각 문법은 일관되게 **순백(`#FFFFFF`) + 쿨 미스트(`#F2F4F6`) + 토스 블루(`#3182F6`)**의 명쾌한 삼각 구도를 유지한다 `[실측]`.

특히 `toss.im` 실측 데이터에서 가장 두드러진 특징은 **토스 블루(`#3182F6`, 54회 최다 등장)**와 **필(Pill) 곡률(`100px`, 16회 최다 등장)**, 그리고 그림자를 배제한 채 **배경(`#F2F4F6`)과 카드(`#FFFFFF`)의 명도 분리**만으로 계층을 세우는 절제된 공간감이다 `[실측]`.

- **핵심 UX 원칙:** "어려운 금융 용어를 쓰지 않는다 · 한 화면에 하나의 질문만 묻는다 · 기다림과 오류의 마찰을 0에 가깝게 줄인다" `[웹조사 기반]`
- **디자인 토큰 시그니처:** `Toss Product Sans OTF`, `--pc-font-size-15` (`1.467` 행간), `#3182F6`, `#333D4B`, `#4E5968`, `border-radius: 100px` / `20px` `[실측]`
- **프리뷰 구성(4페이지):** 홈(`toss-mobbin-ux.html`) · 상품·서비스 목록(`toss-mobbin-ux-category.html`) · 토스페이·송금 상세(`toss-mobbin-ux-detail.html`) · 팀·회사 소개(`toss-mobbin-ux-company.html`)

---

## 2. Colors (컬러 시스템 및 명암비 규칙)

### 2.1 실측 Hex 빈도 및 TDS 컬러 체계 (`[실측]`)
`toss.im` 프로덕션 CSS 번들에서 추출된 상위 34종 hex 중 핵심 팔레트 분포는 다음과 같다 `[실측]`:

| 역할 | 토큰명 | Hex | 실측 빈도 / 근거 | 사용 맥락 |
|---|---|---|---|---|
| 브랜드 블루 | `{colors.primary}` | `#3182F6` | `toss.im` 54회(1위) / `tosspayments` 36회 `[실측]` | 브랜드 아이덴티티, 아이콘 포인트, 핵심 수치 강조 |
| 접근성 딥 블루 | `{colors.primary-accessible}` | `#1B64DA` | `toss.im` 7회 `[실측]` | 흰 텍스트 버튼·배지 위 WCAG AA(5.1:1) 확보용 CTA |
| 호버/프레스 블루 | `{colors.primary-pressed}` | `#2272EB` | `toss.im` 6회 `[실측]` | 버튼 눌림 상태, 활성 인디케이터 |
| 블루 틴트 배경 | `{colors.primary-soft}` | `#E8F3FF` | `toss.im` 23회(4위) `[실측]` | 안내 배지, 선택된 옵션 배경, 팁 배너 |
| 쿨 미스트 바닥 | `{colors.surface-mist}` | `#F2F4F6` | `toss.im` 21회(5위) `[실측]` | 아일랜드 카드를 띄우는 페이지 기본 캔버스 |
| 순백 카드 표면 | `{colors.canvas}` | `#FFFFFF` | `tosspayments` 68회(1위) `[실측]` | `20px` 카드 아일랜드, 상단 헤더, 입력 폼 |
| 헤드라인 잉크 | `{colors.ink-strong}` | `#333D4B` | `toss.im` 15회 `[실측]` | H1~H3 제목, 굵은 리스트 라벨, 금액 표기 |
| 본문 그레이 | `{colors.body}` | `#4E5968` | `toss.im` 26회(3위) `[실측]` | 일반 설명 본문, 카드 보조 문구 |
| 보조 메타 그레이 | `{colors.muted}` | `#6B7684` | `toss.im` 15회 `[실측]` | 날짜, 계좌번호 끝자리, 비활성 아이콘 |
| 캡션/힌트 그레이 | `{colors.muted-light}` | `#8B95A1` | `toss.im` 9회 `[실측]` | 법적 고지, 각주, 보조 단위 |
| 헤어라인 보더 | `{colors.hairline}` | `#E5E8EB` | `toss.im` 3회 `[실측]` | 표 구분선, 카드 외곽선, 1px 디바이더 |
| 시맨틱 레드 | `{colors.semantic-red}` | `#F04452` | `toss.im` 27회(2위) `[실측]` | 주식 상승/경고, 긴급 알림, 오류 안내 |
| 시맨틱 그린 | `{colors.semantic-green}` | `#029359` | `toss.im` 4회 (`#03B26C` 2회) `[실측]` | 이체 완료, 인증 성공, 금리 우대 배지 |

### 2.2 명암비 및 색채 절제 규칙
- **WCAG AA 대비 확보:** `#3182F6` 위에 `#FFFFFF` 글자를 14px 미만으로 올리면 대비가 약 `3.68:1`로 내려가므로, 소형 버튼·배지·본문 텍스트에는 실측된 `#1B64DA`(대비 `5.14:1`) 또는 `#E8F3FF` 배경 + `#1B64DA` 텍스트 조합을 우선 적용한다 `[실측]` `[웹조사 기반]`.
- **무채색 우선 원칙:** 한 화면에서 색채의 85% 이상은 `#FFFFFF`와 `#F2F4F6`, 그리고 그레이 스케일(`#333D4B`~`#8B95A1`)이 차지한다. `#3182F6`는 사용자가 지금 눌러야 할 단 하나의 행동에만 집중 배치한다 `[웹조사 기반]`.

---

## 3. Typography (타이포그래피 스케일 및 계층)

`toss.im`은 자체 서체 **`Toss Product Sans OTF`** 및 **`Tossface`** 이모지 폰트를 최우선으로 선언하며, `tosspayments.com`은 `--tds-t-f11-*`부터 `--tds-t-f17-*`까지 정교한 px 기반 TDS 타이포 변수를 노출한다 `[실측]`.

### 3.1 실측 폰트 스택 및 크기 분포 (`[실측]`)

| 토큰 | 실측 크기 | 실측 행간 / 빈도 | 서체 스택 | 용도 |
|---|---|---|---|---|
| `{typography.display-xl}` | `56px` | `1.20` (1회) | `Toss Product Sans` | 메인 랜딩 선언문 히어로 `[실측]` |
| `{typography.display-lg}` | `48px` | `1.24` (2회) | `Toss Product Sans` | 제품군 섹션 오프너, 핵심 KPI 숫자 `[실측]` |
| `{typography.heading-lg}` | `36px` | `1.28` (2회) | `Toss Product Sans` | 서브 히어로, 송금/결제 핵심 가치 문구 `[실측]` |
| `{typography.heading-md}` | `24px` | `1.35` (2회) | `Toss Product Sans` | 카드 섹션 제목, 잔액/한도 결과 표시 `[실측]` |
| `{typography.title-lg}` | `20px` | `1.40` (2회) | `Toss Product Sans` | 아일랜드 카드 헤드, 모달 타이틀 `[실측]` |
| `{typography.title-md}` | `17px` | `1.45` (2회) | `Toss Product Sans` | TDS 기본 강조 본문 (`--tds-t-f17`) `[실측]` |
| `{typography.body-md}` | `15px` | `1.467` (5회 최다) | `Toss Product Sans` | 표준 본문, 리스트 행 텍스트 (`--pc-font-size-15`) `[실측]` |
| `{typography.body-sm}` | `14px` | `1.429` (1회) | `Toss Product Sans` | 입력 폼 보조 설명, 내비게이션 링크 `[실측]` |
| `{typography.caption-md}` | `13px` | `1.40` (3회) | `Toss Product Sans` | 카드 하단 메타, 금리/수수료 상세 조건 `[실측]` |
| `{typography.micro-label}` | `12px` | `1.334` (2회) | `Toss Product Sans` | 배지(`--tds-t-f12-badge`), 법적 고지 캡션 `[실측]` |

### 3.2 대화형 UX 라이팅 및 숫자 규칙
- **존댓말·능동형 카피:** "송금이 완료되었습니다" 대신 **"송금을 완료했어요"**, "자세히 보기" 대신 **"내 한도 확인하기"**처럼 친근하고 즉각적인 어조를 쓴다 `[웹조사 기반]`.
- **`tabular-nums` 필수화:** 모든 금액(`1,250,000원`), 수익률(`+12.40%`), 연 이율(`연 3.20%`)에는 `font-variant-numeric: tabular-nums`를 적용해 숫자 폭 흔들림을 차단한다 `[웹조사 기반]`.

---

## 4. Layout & Spacing (레이아웃 그리드 및 여백 시스템)

`toss.im`의 `--pc-font-size-*-adaptive-gap` 변수는 글자 크기에 비례해 간격(`2px`→`5px`→`9px`→`11px`)과 아이콘 크기(`12px`→`20px`)가 자동으로 확장되는 **적응형 스케일 시스템**을 보여준다 `[실측]`.

- **컨테이너 폭:** 데스크톱 `1200px~1280px` 중앙 정렬, 모바일 `390px` 기준 좌우 `20px` 패딩.
- **아일랜드 여백 리듬:**
  - `#F2F4F6` 쿨 미스트 바탕 위 `#FFFFFF` 순백 아일랜드 카드 사이 간격은 `16px~24px`로 유지한다.
  - 카드 내부 패딩은 데스크톱 `28px~32px`, 모바일 `20px~24px`로 넉넉히 열어 두어 정보 밀도를 낮춘다.
  - 리스트 행(`flow-row`)의 최소 높이는 `52px` 이상으로 설계해 엄지 터치 오차를 없앤다 `[웹조사 기반]`.

---

## 5. Elevation & Shapes (입체감, 테두리 및 곡률 문법)

### 5.1 실측 Border Radius 분포 (`[실측]`)
`toss.im`과 `tosspayments.com` 모두 **`100px` 완전 필(Pill)**이 최다 빈도로 측정되며, 카드 아일랜드와 리스트 컨테이너는 `12px~20px`의 부드러운 곡률을 사용한다 `[실측]`:

- **`100px` (16회, 최다 실측):** 주요 필 CTA 버튼, 상태 배지, 세그먼트 칩 (`toss.im` 16회 / `tosspayments` 8회) `[실측]`
- **`6px` / `8px` / `10px` (12회 / 9회 / 10회):** 소형 액션 버튼(`--pc-component-height-40_border-radius: 10px`), 입력 필드, 툴팁 `[실측]`
- **`12px` / `16px` (6회 / 4회):** 내부 리스트 행 타일, 이미지 섬네일, 결제 위젯 패널 `[실측]`
- **`20px` (3회):** 토스의 상징적인 **순백 카드 아일랜드(Soft Island Card)** `[실측]`

### 5.2 표면 분리 전략
- 그림자(`box-shadow`)를 거의 쓰지 않고 **명도 차이(`#F2F4F6` ↔ `#FFFFFF` ↔ `#E8F3FF`)**와 `1px solid #E5E8EB` 경계선만으로 평면적인 깨끗함을 유지한다 `[실측]`.

---

## 6. Components (핵심 컴포넌트 스펙)

1. **토스 필 CTA (`pill-cta`)**
   - `border-radius: 100px`, 높이 `48px~52px`, 배경 `#1B64DA`(또는 `#3182F6` 대형 볼드), 텍스트 `#FFFFFF`, 내부 좌우 패딩 `22px~28px`.
2. **순백 아일랜드 카드 (`soft-island`)**
   - 배경 `#FFFFFF`, `border-radius: 20px`, `border: 1px solid #E5E8EB`, 패딩 `24px~32px`. 하나의 아일랜드는 하나의 금융 과업만 담당한다.
3. **대화형 리스트 행 (`list-row`)**
   - 배경 `#F2F4F6`, `border-radius: 12px`, 최소 높이 `52px`, 좌측 아이콘+텍스트 / 우측 금액(`tabular-nums`) 또는 `›` 셰브론 배치.
4. **TDS 배지 & 상태 칩 (`tds-badge`)**
   - `#E8F3FF` 배경 + `#1B64DA` 텍스트, `border-radius: 100px`, `--tds-t-f12-badge` 규격(`12px`, `600` weight).
5. **스펙 & 수수료 비교 테이블 (`tds-table`)**
   - `1px solid #E5E8EB` 가로 구분선만 두고 세로선을 없애며, 모든 수치 셀에 `tabular-nums`를 적용한다.

---

## 7. Interactive & Motion (인터랙션, 상태 변화 및 모션)

- **원-탭 피드백:** 버튼과 리스트 행은 `160ms cubic-bezier(0.2, 0.8, 0.2, 1)`로 미세한 배경 명도 전환(`#FFFFFF` → `#F2F4F6` 또는 `#3182F6` → `#1B64DA`)과 `scale(0.985)` 프레스 피드백만 제공한다 `[웹조사 기반]`.
- **실시간 시뮬레이터:** 송금·적금·환전 프리뷰에서는 사용자가 금액이나 옵션을 바꿀 때 즉시 수수료 0원, 예상 이자, 처리 지연 시간(`0.8s`)을 숫자 흔들림 없이(`tabular-nums`) 갱신한다.
- **모션 저감:** `@media (prefers-reduced-motion: reduce)` 환경에서는 모든 트랜지션과 숫자 카운트 애니메이션을 즉시 비활성화한다.

---

## 8. Responsive Behavior (반응형 브레이크포인트 및 터치 타겟)

| 브레이크포인트 | 너비 구간 | 레이아웃 변환 |
|---|---|---|
| Mobile | `< 640px` (`390px` 기준) | 단일 컬럼 아일랜드 스택(`gap: 16px`), 44px+ 상단 내비 가로 스크롤, 풀와이드 `100px` 필 CTA |
| Tablet | `640px ~ 1023px` | 2열 서비스 카드 그리드, 2열 스펙 비교 테이블 |
| Desktop | `1024px ~ 1440px` (`1440px` 기준) | 히어로 2열 분할(좌측 카피+액션 / 우측 제품 비주얼), 3열 아일랜드 그리드, 최대 폭 `1200px` |

---

## 9. Do's, Don'ts & Known Gaps (실무 적용 원칙 및 실측 공백)

### Do
- `#F2F4F6` 쿨 미스트 바탕 위에 `#FFFFFF` `20px` 아일랜드 카드를 올려 명도 분리만으로 영역을 나눈다 `[실측]`.
- 핵심 CTA와 필터 칩에 `100px` 필 라운드를 적용하고, 모든 터치 타겟을 `44px` 이상으로 보장한다 `[실측]`.
- 어려운 약관/금융 용어 대신 능동적이고 친절한 1줄 대화형 한국어 문장을 사용한다 `[웹조사 기반]`.

### Don't
- 무거운 드롭 섀도우(`0 20px 40px ...`)나 화려한 그라데이션 네온 글로우로 핀테크 신뢰감을 훼손하지 않는다.
- 한 화면 안에 여러 개의 경합하는 `#3182F6` 원색 버튼을 동시에 배치하지 않는다.

### Known Gaps (`[실측]` 한계)
- **`toss.im` 정적 HTML 헤딩 부재:** `toss.im` 정적 크롤링 응답에서 `headings: []`로 수집되었으며, 실제 서비스는 Next.js 클라이언트 하이드레이션과 모션 섹션을 통해 헤드라인을 동적 렌더링한다 `[실측]`.
- **`Toss Product Sans` 라이선스:** 토스 전용 폰트는 외부 공개 CDN 배포 대상이 아니므로, 프리뷰 HTML에서는 `Toss Product Sans`를 1순위로 두되 `Pretendard Variable`을 공식 대체 서체로 페어링한다 `[웹조사 기반]`.
