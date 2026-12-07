---
id: plusx-bxgrid
name: 플러스엑스 (Plus X) — 브루탈리스트 스위스 BX 그리드
tagline: 순백(#FFFFFF)과 옵시디언 블랙(#121212) 대비, 크림슨 마커(#DB1010)와 0px 스위스 직교 좌표(+)·9999px 필 태그가 결합된 Awwwards SOTD · GDWEB 1위 브랜드 경험 아키텍처
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "healthcare_lifestyle"
benchmark_brand: "플러스엑스 (Plus X)"
benchmark_platform: "국내 BX·UX 스튜디오 웹 (GDWEB 1위 · Awwwards SOTD)"
benchmark_rank_note: "plus-ex.com 실측 텔레메트리 기반 · 국내 브랜드 경험(BX) Top 스튜디오 기준"
domains:
  - 브랜드 에이전시·스튜디오
  - 디자인 시스템 아카이브
  - 포트폴리오·전시
tags:
  - design-theme
  - theme/plusx-bxgrid
  - region/kr
  - type/brand-app
  - industry/healthcare_lifestyle
default_mode: light
custom_preview: true
version: plusx-bx-v2-telemetry
colors:
  primary: "#121212"
  on-primary: "#FFFFFF"
  signal-crimson: "#DB1010"
  signal-crimson-hover: "#D92222"
  signal-rose: "#FF697D"
  focus-blue: "#007AFF"
  focus-sky: "#0094FF"
  accent-amber: "#FFC800"
  accent-mint: "#00FFA3"
  canvas: "#FFFFFF"
  surface-subtle: "#F5F5F5"
  surface-obsidian: "#121212"
  surface-obsidian-card: "#1B1B1B"
  ink: "#121212"
  ink-pure: "#000000"
  body: "#5D5D5D"
  muted: "#898989"
  hairline: "#D1D1D1"
  hairline-light: "#E0E0E0"
  hairline-soft: "#DFDFDF"
  hairline-strong: "#BDBDBD"
  hairline-mid: "#C4C4C4"
typography:
  mega-display:
    fontFamily: "'Noto Sans KR', 'Inter', sans-serif"
    fontSize: "130px"
    fontWeight: 800
    lineHeight: 0.96
    letterSpacing: "-0.04em"
  display-lg:
    fontFamily: "'Noto Sans KR', 'Inter', sans-serif"
    fontSize: "48px"
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: "-0.03em"
  heading-lg:
    fontFamily: "'Noto Sans KR', 'Inter', sans-serif"
    fontSize: "30px"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.02em"
  heading-md:
    fontFamily: "'Noto Sans KR', 'Inter', sans-serif"
    fontSize: "24px"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.015em"
  title-md:
    fontFamily: "'Noto Sans KR', 'Inter', sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.35
  body-md:
    fontFamily: "'Noto Sans KR', 'Inter', sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
  body-sm:
    fontFamily: "'Noto Sans KR', 'Inter', sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.55
  micro-mono:
    fontFamily: "'JetBrains Mono', ui-monospace, monospace"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0.06em"
rounded:
  none: "0px"
  media: "10px"
  chip: "25px"
  pill: "9999px"
spacing:
  xxs: "4px"
  xs: "8px"
  sm: "12px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  xxl: "48px"
  section: "72px"
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline}"
    height: "64px"
  swiss-grid-frame:
    backgroundColor: "{colors.canvas}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.none}"
  obsidian-band:
    backgroundColor: "{colors.surface-obsidian}"
    textColor: "{colors.on-primary}"
    border: "1px solid #2A2A2A"
    rounded: "{rounded.none}"
  crimson-marker:
    backgroundColor: "{colors.signal-crimson}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
  pill-tag:
    backgroundColor: "transparent"
    activeBackgroundColor: "{colors.primary}"
    activeTextColor: "{colors.on-primary}"
    border: "1px solid {colors.hairline-strong}"
    rounded: "{rounded.pill}"
  focus-outline:
    outline: "2px solid {colors.focus-blue}"
    outlineOffset: "2px"
---

# 플러스엑스 (Plus X) — 브루탈리스트 스위스 BX 그리드 (`plusx-bxgrid`)

- **기준 브랜드:** 플러스엑스 (Plus X Creative Partner) · `https://www.plus-ex.com` `[실측]`
- **문서 성격:** `plus-ex.com` 프로덕션 CSS(`main.85fed6ec.css`) 실측 텔레메트리 및 GDWEB·Awwwards 수상작 구조 분석 기반 디자인 명세 `[실측]` `[웹조사 기반]`
- **실측 스냅샷 (`2026-12`):** `plus-ex.com` HTTP 200 (`html_bytes: 3,371`, `title: "Plus X Creative Partner"`, CSS 1블록, hex 23종, 서체 `Noto Sans KR`, 곡률 `0` + `9999px` 이중 체계) `[실측]`

---

## 1. Overview (개요 및 브랜드 정체성)

플러스엑스(Plus X)는 **"Beyond Design Into Experience"**를 기치로 브랜드 전략(BX)·UI/UX·디자인 시스템(Share X)·공간 경험을 통합 설계하는 대한민국 대표 크리에이티브 파트너다 `[웹조사 기반]`. 공식 사이트 `plus-ex.com` 실측 결과, **옵시디언 블랙(`#121212`, 26회 최다 등장)**과 **순백(`#FFFFFF`)**의 압도적 무채색 대비 위에 **플러스엑스 크림슨 마커(`#DB1010`, 10회)**와 **포커스 블루(`#007AFF`, 2회)**만 얹는 날카로운 스위스 에디토리얼 그리드를 사용한다 `[실측]`.

형태 체계는 의도적으로 이원화되어 있다. **레이아웃 프레임과 카드 셀은 `0px` 완전 직각**으로 직교 좌표(`+`)를 드러내고, **카테고리·디시플린 태그는 `9999px` 완전 필(Pill)**로 둥글게 대비시켜 정보 위계와 클릭 가능 요소를 즉각 구별한다 `[실측]`.

- **핵심 디자인 문법:** `0px` 직교 좌표(`+`) 그리드 + `#121212` 옵시디언 블랙 대비 밴드 + `#DB1010` 크림슨 마커 + `Noto Sans KR` 극단적 스케일 대비(`12px` ↔ `130px~200px`) `[실측]`
- **프리뷰 구성(4페이지):** `Overview` (`plusx-bxgrid.html`) · `BX Archive` (`plusx-bxgrid-category.html`) · `Case Detail` (`plusx-bxgrid-detail.html`) · `About Plus X` (`plusx-bxgrid-company.html`)

---

## 2. Colors (컬러 시스템 및 명암비 규칙)

### 2.1 실측 Hex 빈도 및 역할 정의 (`[실측]`)
`plus-ex.com` CSS 번들에서 추출된 23종 hex 중 핵심 컬러 토큰은 다음과 같다 `[실측]`:

| 계층 | 토큰명 | Hex | 실측 빈도 | 용도 |
|---|---|---|---|---|
| 옵시디언 블랙 | `{colors.surface-obsidian}` | `#121212` | 26회 (1위) `[실측]` | 다크 대비 밴드, 주 CTA, 고대비 케이스 섹션 |
| 크림슨 마커 | `{colors.signal-crimson}` | `#DB1010` | 10회 (2위) `[실측]` | 브랜드 포인트 도트, 라이브 좌표 마커, 챕터 인덱스 |
| 딥 그레이 보더 | `{colors.hairline-strong}` | `#BDBDBD` / `#C4C4C4` | 5회 / 4회 `[실측]` | 활성 필 태그 테두리, 그리드 외곽선 |
| 크림슨 호버 | `{colors.signal-crimson-hover}` | `#D92222` | 3회 `[실측]` | 마커·시그널 버튼 활성 상태 |
| 포커스 블루 | `{colors.focus-blue}` | `#007AFF` | 2회 (`#0094FF` 2회) `[실측]` | 키보드 접근성 포커스 링, 기술 사양 링크 |
| 순백 캔버스 | `{colors.canvas}` | `#FFFFFF` | 2회 `[실측]` | 라이트 모드 에디토리얼 지면 |
| 그리드 보더 | `{colors.hairline}` | `#D1D1D1` / `#E0E0E0` | 2회 / 1회 `[실측]` | 1px 스위스 직교 분할선 |
| 소프트 스튜디오 | `{colors.surface-subtle}` | `#F5F5F5` | 1회 `[실측]` | 메타 바, 표 헤더, 서브 셀 배경 |
| 본문 그레이 | `{colors.body}` | `#5D5D5D` | 1회 `[실측]` | 케이스 설명 본문, 캡션 |
| 보조 그레이 | `{colors.muted}` | `#898989` | 1회 `[실측]` | 좌표 번호, 연도/수상 메타 |
| 시그널 엠버/민트 | `{colors.accent-amber}` / `{colors.accent-mint}` | `#FFC800` / `#00FFA3` | 2회 / 1회 `[실측]` | 케이스 상태 인디케이터(옵시디언 밴드 내부 한정) |

### 2.2 대비 규칙
- **흑백 대비 극대화:** `#121212`와 `#FFFFFF` 명암비는 `18.8:1`로 브루탈리스트 타이포의 선명도를 극대화한다 `[실측]`.
- **크림슨(`#DB1010`) 절제:** `#DB1010`은 흰 바탕 대비 `5.44:1`의 WCAG AA를 통과하지만, 면 채우기 배경보다는 **인덱스 점(Marker), 1px 강조선, 챕터 태그**에 집중 배치해 스위스 포스터 특유의 긴장감을 지킨다 `[실측]` `[웹조사 기반]`.

---

## 3. Typography (타이포그래피 스케일 및 계층)

`plus-ex.com`은 단일 한글·영문 산세리프 **`Noto Sans KR, sans-serif`**를 사용하면서, 글꼴 종류를 늘리는 대신 **`12px` 마이크로 인덱스부터 `130px~200px` 메가 디스플레이까지 극적인 크기 비례**로 조형성을 만든다 `[실측]`.

### 3.1 실측 타이포그래피 스케일 (`[실측]`)

| 토큰 | 실측 크기 | 실측 빈도 | 서체 | 용도 |
|---|---|---|---|---|
| `{typography.mega-display}` | `100px ~ 200px` | `130px`(3)·`100px`(2)·`200px`(2) | `Noto Sans KR` | 챕터 넘버(`01`), 브랜드 선언 워드마크 `[실측]` |
| `{typography.display-lg}` | `48px` | 2회 `[실측]` | `Noto Sans KR` | 히어로 선언문, 케이스 스터디 타이틀 `[실측]` |
| `{typography.heading-lg}` | `28px ~ 30px` | `28px`(8회 최다)·`30px`(2) | `Noto Sans KR` | 섹션 타이틀, 주요 방법론 명제 `[실측]` |
| `{typography.heading-md}` | `24px ~ 26px` | `24px`(7회)·`26px`(2) | `Noto Sans KR` | 프로젝트 카드 타이틀, 스튜디오 핵심 지표 `[실측]` |
| `{typography.title-md}` | `20px ~ 22px` | `20px`(6회)·`22px`(3) | `Noto Sans KR` | 서브 아키텍처 타이틀, 연표 헤더 `[실측]` |
| `{typography.body-md}` | `16px ~ 18px` | `16px`(6회)·`18px`(2) | `Noto Sans KR` | 리드 문장, 케이스 스토리 본문 `[실측]` |
| `{typography.body-sm}` | `14px` | 7회 `[실측]` | `Noto Sans KR` | UI 내비게이션, 테이블 데이터, 설명 `[실측]` |
| `{typography.micro-mono}` | `12px` | 7회 `[실측]` | `Noto Sans KR` / `JetBrains Mono` | 직교 좌표(`X:01 Y:02`), 필 태그, 수상 연도 `[실측]` |

---

## 4. Layout & Spacing (레이아웃 그리드 및 여백 시스템)

- **스위스 직교 그리드(`swiss-grid-frame`):** 최대 폭 `1400px` 컨테이너 내부를 여백 없는(gap `0`) `1px solid #D1D1D1` 셀 경계선으로 분할하고, 교차점마다 `+` 십자 마커를 노출해 블루프린트(청사진) 구조를 드러낸다 `[웹조사 기반]`.
- **흑백 교차 밴드(Band Rhythm):** 상단 순백(`#FFFFFF`) 에디토리얼 섹션 → 옵시디언 블랙(`#121212`) 대비 밴드 → 순백 아카이브 테이블 순으로 시각 리듬을 교차한다 `[실측]` `[웹조사 기반]`.
- **내부 패딩:** 그리드 셀 내부는 `24px~36px`의 균일한 패딩을 유지해 `0px` 직각 선과 콘텐츠 사이의 호흡을 확보한다.

---

## 5. Elevation & Shapes (입체감, 테두리 및 곡률 문법)

### 5.1 실측 Border Radius 이중 체계 (`[실측]`)
`plus-ex.com`은 `0px` 직각과 `9999px` 완전 필을 의도적으로 대조시킨다 `[실측]`:

- **`0px` (`0`, 3회):** 모든 그리드 프레임, 버튼 바, 옵시디언 블랙 대비 밴드, 표 셀 `[실측]`
- **`9999px` / `5000px` / `100em` (총 8회+):** 디시플린 태그(`BX`, `UI/UX`, `SPACE`), 필터 필 칩, 원형 크림슨 마커 `[실측]`
- **`10px` (2회):** 내부 케이스 아티클 미디어 컨테이너(필요 시 직각 `0px` 또는 절제된 `10px` 선택 적용) `[실측]`

### 5.2 입체감 원칙
- 2차원 스위스 포스터 철학에 따라 그림자(`box-shadow`)는 `none`을 원칙으로 하며, 흑(`#121212`)과 백(`#FFFFFF`)의 반전만으로 극적인 공간감을 만든다.

---

## 6. Components (핵심 컴포넌트 스펙)

1. **직교 좌표 축 바 (`axis-bar`)**
   - 상단·섹션 경계에 배치되는 `36px` 높이 바. 좌측 `+ X-AXIS`, 중앙 수상/메타 배지, 우측 `+ Y-AXIS` 좌표를 고정폭으로 표기한다.
2. **옵시디언 대비 밴드 (`obsidian-band`)**
   - `#121212` 배경 위 `#FFFFFF` 대형 타이포와 `#DB1010` 크림슨 마커, `1px solid #2E2E2E` 내부 그리드 셀로 구성된 시그니처 섹션.
3. **필 디시플린 태그 (`pill-tag`)**
   - `border-radius: 9999px`, `1px solid #BDBDBD`, 높이 `36px~44px`, 활성 시 `#121212` 배경 + `#FFFFFF` 텍스트(또는 `#DB1010` 도트 동반).
4. **케이스 아카이브 셀 (`case-cell`)**
   - `border-right` & `border-bottom: 1px solid #D1D1D1`로 이어지는 gap-0 셀. 상단 프로젝트 번호(`01`~`06`) + `16:10` 이미지 + 필 태그 + 클라이언트/수상 이력 표시.

---

## 7. Interactive & Motion (인터랙션, 상태 변화 및 모션)

- **디시플린 필터링 & 챕터 전환:** 필 태그 클릭 시 아카이브 카드가 즉시 필터링되며, 상세 페이지의 3단계 방법론 전환 시 deliverables와 그리드 규격(`tabular-nums`)이 전환된다.
- **접근성 포커스 링(`#007AFF`):** 키보드 내비게이션(`:focus-visible`) 시 실측된 `#007AFF` `2px` 솔리드 아웃라인을 표시해 브루탈리스트 무채색 UI에서도 초점 가시성을 놓치지 않는다 `[실측]`.
- **모션 속도:** `160ms cubic-bezier(0.16, 1, 0.3, 1)`의 기민하고 절도 있는 스냅 전환.

---

## 8. Responsive Behavior (반응형 브레이크포인트 및 터치 타겟)

| 브레이크포인트 | 너비 구간 | 레이아웃 변환 |
|---|---|---|
| Mobile | `< 640px` (`390px` 기준) | 모든 그리드 셀 1열 직교 스택(우측 보더 제거), 디스플레이 크기 `130px → 40px` 축소, `44px` 터치 영역 보장 |
| Tablet | `640px ~ 1023px` | 2열 그리드 셀, 필터 필 줄바꿈 래핑 |
| Desktop | `1024px ~ 1440px` (`1440px` 기준) | 3열/2열 스위스 직교 그리드, 옵시디언 블랙 풀와이드 밴드, 최대 폭 `1400px` |

---

## 9. Do's, Don'ts & Known Gaps (실무 적용 원칙 및 실측 공백)

### Do
- `#FFFFFF`와 `#121212`의 강한 면 대비 위에 `#DB1010` 크림슨 마커와 `+` 직교 교차점을 배치해 플러스엑스 고유의 구조감을 살린다 `[실측]`.
- 구조 컨테이너는 `0px` 직각, 분류 태그는 `9999px` 필로 명확히 구분한다 `[실측]`.
- 모든 키보드 포커스 상태에 `#007AFF` 2px 아웃라인을 적용한다 `[실측]`.

### Don't
- `20px` 둥근 카드 아일랜드나 부드러운 파스텔 배경, 드롭 섀도우를 섞어 스위스 그리드의 날카로움을 무디게 만들지 않는다.
- 크림슨(`#DB1010`)이나 옐로우(`#FFC800`)를 페이지 전체 배경으로 남용하지 않는다.

### Known Gaps (`[실측]` 한계)
- **CSR(React) 정적 HTML 한계:** `plus-ex.com`은 React SPA(`html_bytes: 3,371`) 구조여서 정적 HTML 크롤링 단계에서는 `nav_items: []`, `headings: []`로 수집되었다 `[실측]`. CSS 번들(`main.85fed6ec.css`)에서 hex 23종, 서체 `Noto Sans KR`, 곡률·폰트 크기 분포는 완전 실측되었으며, 내비게이션과 케이스 구조는 공개 포트폴리오 아카이브(`[웹조사 기반]`)로 보완하였다.
