---
id: kr-hlth-amore
name: 아모레퍼시픽 헤리티지 & R&D 브랜드 저널 (아모레퍼시픽 벤치마크)
tagline: 순백(#FFFFFF) 갤러리 캔버스와 아모레 헤리티지 블루(#005295/#0464B3/#062C5E), 부리 명조(Buri Serif)와 아리따돋움/Pretendard, 9px~30px 우아한 곡률로 1945년 이후 연구 헤리티지와 설화수·라네즈 스토리를 서술하는 기업 브랜드 허브
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "healthcare_lifestyle"
benchmark_brand: "아모레퍼시픽 (Amorepacific Stories)"
benchmark_platform: "국내 글로벌 뷰티 기업 브랜드 허브"
benchmark_rank_note: "아모레퍼시픽 (Amorepacific Stories) 공식 웹·앱 대표 UX 레퍼런스"
domains:
  - 헬스케어·라이프
  - 기업 브랜드 저널
  - 지속가능성·건축
tags:
  - design-theme
  - theme/kr-hlth-amore
  - region/kr
  - type/brand-app
  - industry/healthcare_lifestyle
default_mode: light
custom_preview: true
version: apgroup-telemetry-v1
colors:
  heritage-blue: "#005295"
  cobalt-blue: "#0464B3"
  deep-navy: "#062C5E"
  navy-hover: "#00437A"
  slate-blue-1: "#295187"
  slate-blue-2: "#173E73"
  canvas: "#FFFFFF"
  surface-mist: "#F5F5F5"
  surface-tint: "#F8F9FB"
  surface-blue-wash: "#E8ECF1"
  surface-soft: "#F3F3F3"
  hairline: "#E0E0E0"
  border-cool: "#CCD0D9"
  ink: "#1E2228"
  ink-warm: "#292724"
  body: "#505050"
  muted: "#707070"
  slate-muted: "#5B6A7E"
  slate-light: "#687687"
  taupe-stone: "#ADA8A4"
  esg-emerald: "#007F4D"
  esg-bright: "#12C17C"
  alert-crimson: "#D92C12"
  dark-canvas: "#08121E"
  dark-surface: "#0F1D2E"
  dark-elevated: "#162940"
  dark-border: "#233C59"
  dark-ink: "#F4F7FA"
  dark-muted: "#A9BACD"
typography:
  display-serif:
    fontFamily: "'Buri', 'Noto Serif KR', Georgia, serif"
    fontSize: "30px"
    fontWeight: 600
    lineHeight: 1.32
    letterSpacing: "-0.02em"
  heading-lg:
    fontFamily: "'Buri', 'Noto Serif KR', Georgia, serif"
    fontSize: "26px"
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: "-0.015em"
  heading-md:
    fontFamily: "'AritaDotum', 'Pretendard', 'Noto Sans KR', sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.4
  body-lg:
    fontFamily: "'AritaDotum', 'Pretendard', 'Noto Sans KR', sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.65
  body-md:
    fontFamily: "'AritaDotum', 'Pretendard', 'Noto Sans KR', sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.6
  body-sm:
    fontFamily: "'AritaDotum', 'Pretendard', 'Noto Sans KR', sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.5
  caption-xs:
    fontFamily: "'AritaDotum', 'Pretendard', 'Noto Sans KR', sans-serif"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.4
rounded:
  none: "0px"
  xs: "5px"
  sm: "9px"
  md: "10px"
  lg: "15px"
  xl: "25px"
  xxl: "30px"
  pill: "50px"
  full: "100%"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "36px"
  xxl: "56px"
  section: "80px"
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline}"
    height: "72px"
  heritage-pill-btn:
    backgroundColor: "{colors.heritage-blue}"
    hoverBackgroundColor: "{colors.navy-hover}"
    textColor: "{colors.canvas}"
    rounded: "{rounded.xxl}"
    height: "44px"
  story-card:
    backgroundColor: "{colors.canvas}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.lg}"
  milestone-chip:
    backgroundColor: "{colors.surface-mist}"
    activeBackgroundColor: "{colors.heritage-blue}"
    activeTextColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
  esg-badge:
    backgroundColor: "{colors.surface-blue-wash}"
    textColor: "{colors.deep-navy}"
    accentColor: "{colors.esg-emerald}"
    rounded: "{rounded.xs}"
---

# 아모레퍼시픽 헤리티지 & R&D 브랜드 저널 — 아모레퍼시픽 (`kr-hlth-amore`)

- **기준 브랜드:** 아모레퍼시픽 (AMOREPACIFIC / AP Group) · `https://www.apgroup.com/int/ko/` `[실측]`
- **문서 성격:** 아모레퍼시픽 공식 사이트(`apgroup.com/int/ko/`) CSS 6블록 및 hex 35종 실측 기반 기업 브랜드·R&D 저널 디자인 시스템 명세
- **참고 범위:** `2026-12` 기준 HTTP 200 실측 (`html_bytes: 119,805`, CSS 6블록, `Buri` 16회 / `AritaDotum` 5회 / `#005295` 91회 실측) `[실측]`

---

## 1. Overview (개요 및 브랜드 정체성)

아모레퍼시픽(AMOREPACIFIC)은 "Create New Beauty"를 기치로 인삼·녹차 등 한국 고유의 보태니컬 원료 연구와 설화수·라네즈·이니스프리 등 브랜드 서사, 지속가능경영(Sustainability)을 통합 서술하는 글로벌 뷰티 기업 허브다 `[실측]`.

실측 결과에서 드러나는 아모레퍼시픽 디지털 시스템의 핵심은 두 가지다. 첫째, 순백(`#FFFFFF`)과 밝은 석고 그레이(`#F5F5F5`, `#E0E0E0`) 갤러리 캔버스 위에 **아모레 헤리티지 블루(`#005295` 91회, `#0464B3` 44회, `#062C5E` 15회)** 를 깊이감 있게 배치해 연구 기업으로서의 지적인 신뢰와 '아모레퍼시픽 블루' 유산을 동시에 각인시킨다 `[실측]`. 둘째, 기업 고유 서체인 **`Buri, serif`(부리 명조, 15회 실측)** 와 **`AritaDotum`(아리따돋움, 5회 실측)** 을 `9px~30px`의 우아한 곡률 카드(`border-radius: 9px / 15px / 30px`)와 결합해 딱딱한 보고서가 아닌 현대 미술관 도록 같은 호흡을 구현한다 `[실측]`.

- **디자인 철학:** "순백의 갤러리 여백 위에서 부리 명조와 아모레 헤리티지 블루가 빚어내는 New Beauty 연대기"
- **핵심 시각 토큰:** `#005295` 아모레 블루, `#0464B3` 코발트 블루, `#062C5E` 딥 네이비, `#E0E0E0`/`#F5F5F5` 스톤 그레이, `Buri` 세리프 + `Pretendard`/`AritaDotum`, `9px~30px` 반경 `[실측]`
- **브랜드 표기 원칙:** 라이브 프리뷰 워드마크·내비게이션·스토리 카드에 **아모레퍼시픽 (AMOREPACIFIC)** 및 산하 브랜드(**설화수 Sulwhasoo**, **라네즈 LANEIGE**) 명칭을 직접 표기한다.

---

## 2. Colors (컬러 시스템 및 대비 규칙)

### 2.1 실측 컬러 빈도 분포 (`[실측]`)
`apgroup.com/int/ko/` CSS 6블록에서 추출한 35종 hex 중 핵심 컬러 분포는 다음과 같다 `[실측]`:

| 역할 | 토큰명 | Hex | 실측 빈도 | 용도 |
|---|---|---|---|---|
| 갤러리 보더 그레이 | `{colors.hairline}` | `#E0E0E0` | 118회 (1위) | 섹션 구분선, 스토리 카드 헤어라인, 푸터 경계 `[실측]` |
| 아모레 헤리티지 블루 | `{colors.heritage-blue}` | `#005295` | 91회 (2위) | 브랜드 메인 블루, 프라이머리 CTA, 연혁 마커 `[실측]` |
| 스톤 본문 그레이 | `{colors.muted}` | `#707070` | 80회 (3위) | 메타데이터, 발행일, 연구 논문 보조 캡션 `[실측]` |
| 미스트 서피스 | `{colors.surface-mist}` | `#F5F5F5` | 73회 (4위) | 뉴스룸·연구 아카이브 카드 플레이트, 칩 배경 `[실측]` |
| 브라이트 코발트 블루 | `{colors.cobalt-blue}` | `#0464B3` | 44회 (5위) | 인터랙티브 링크 호버, 활성 탭 강조 `[실측]` |
| 슬레이트 블루-그레이 | `{colors.slate-light}` / `{colors.slate-muted}` | `#687687` / `#5B6A7E` | 36회 / 27회 | 기업 지표 레이블, 아카이브 서브텍스트 `[실측]` |
| 딥 네이비 블루 | `{colors.deep-navy}` | `#062C5E` | 15회 (8위) | 다크 블루 배너, 임원 메시지 및 R&D 하이라이트 `[실측]` |
| 쿨 보더 & 블루 워시 | `{colors.border-cool}` / `{colors.surface-blue-wash}` | `#CCD0D9` / `#E8ECF1` | 9회 / 7회 | 타임라인 트랙, 연구 지표 배지 배경 `[실측]` |
| 지속가능 ESG 그린 | `{colors.esg-emerald}` / `{colors.esg-bright}` | `#007F4D` / `#12C17C` | 2회 / 4회 | `Sustainability` 친환경·그린사이클 리포트 배지 `[실측]` |
| 크림슨 포인트 | `{colors.alert-crimson}` | `#D92C12` | 8회 | 공지·긴급 IR 배지 `[실측]` |

### 2.2 명암비 및 색채 균형 원칙
- **아모레 블루 대비:** `#005295` 배경 위 `#FFFFFF` 텍스트의 명암비는 `7.89:1`, `#062C5E` 위 `#FFFFFF`는 `13.45:1`로 모든 제목 및 버튼 크기에서 WCAG AAA 수준을 충족한다.
- **절제된 채도 배분:** 설화수의 인삼·한방 톤이나 라네즈의 맑은 수분 화보가 돋보이도록, UI 프레임은 순백(`#FFFFFF`)과 무채색(`#F5F5F5`, `#E0E0E0`)이 85% 이상을 차지하고 `#005295` / `#0464B3` 블루는 내비게이션 활성 상태와 주요 CTA에만 정갈하게 쓴다 `[실측]`.

---

## 3. Typography (타이포그래피 스케일 및 계층)

아모레퍼시픽은 전용 세리프 **`Buri`** 로 인문학적 헤리티지 제목을 조판하고, 본문 및 UI에는 **`AritaDotum`**(`NotoSans` / `Pretendard` 대체)을 사용한다 `[실측]`. 프리뷰 웹폰트 환경에서는 Google Fonts `Noto Serif KR`을 `Buri`의 폴백 세리프로, `Pretendard`를 `AritaDotum`의 고가독성 산세리프 파트너로 매핑한다.

### 3.1 실측 폰트 패밀리 및 크기 분포 (`[실측]`)

| 토큰 | 실측 크기 | 실측 빈도 | 서체 | 용도 |
|---|---|---|---|---|
| `{typography.display-serif}` | `30px` / `28px` | 5회 / 3회 | `Buri, serif` (16회 실측) | `Create New Beauty` 히어로·기획 아티클 제목 `[실측]` |
| `{typography.heading-lg}` | `26px` / `24px` | 6회 / 8회 | `Buri, serif` | `Story of Amorepacific` · 브랜드 스토리 대제목 `[실측]` |
| `{typography.heading-md}` | `20px` / `22px` | 11회 / 7회 | `AritaDotum` / `Pretendard` | `Innovation` · `Sustainability` 카드 타이틀 `[실측]` |
| `{typography.body-lg}` | `16px` / `18px` | 54회 / 28회 | `AritaDotum` / `Pretendard` | 리드 에세이 문단, 내비게이션, 연혁 본문 `[실측]` |
| `{typography.body-md}` | `14px` / `15px` | 71회(1위) / 18회 | `AritaDotum` / `Pretendard` | 기본 UI 본문, 연구 요약, 버튼 레이블 `[실측]` |
| `{typography.body-sm}` | `13px` | 19회 | `AritaDotum` / `Pretendard` | 브랜드 카드 메타, 연구 연도 태그 `[실측]` |
| `{typography.caption-xs}` | `12px` / `11px` | 11회 / 3회 | `AritaDotum` / `Pretendard` | 각주, `FOOTER MENUS` 링크 `[실측]` |

### 3.2 수치·연혁 조판 원칙
- `1945`, `1966`, `1997`, `2026` 등 연구 마일스톤 연도와 특허·임상 수치는 `font-variant-numeric: tabular-nums`로 정렬해 연대기 타임라인이 수직으로 깔끔히 맞물리게 한다.

---

## 4. Layout & Spacing (레이아웃 그리드 및 여백 시스템)

- **최대 컨테이너 폭:** `1280px` ~ `1360px` (갤러리형 넓은 좌우 여백 `32px`, 모바일 `16px`).
- **4단 아키텍처 (실측 헤딩 기반 `[실측]`):**
  1. **상단 헤더 (`72px`):** `AMOREPACIFIC` 워드마크 + 실측 헤딩 기반 메뉴(`Create New Beauty`, `Sustainability`, `Innovation`, `Story of Amorepacific`, `Brands`) + 글로벌 언어/리포트 버튼.
  2. **에디토리얼 커버 히어로:** 숲·보태니컬 원료 연구 현장 사진과 `Buri Serif` 대형 명조 헤드라인, 그리고 `Create New Beauty` 핵심 지표(1945년 창업, R&D 특허, ESG 목표)를 배치한다.
  3. **인터랙티브 R&D 헤리티지 마일스톤 셀렉터:** `1945 동백·태평양`, `1966 ABC 인삼크림`, `1997 설화수 한방바이오`, `2008 라네즈 워터뱅크`, `2024 초정밀 AI 피부진단` 연도를 클릭하면 좌측 아카이브 이미지/특허 요약과 우측 서사가 부드럽게 전환된다.
  4. **브랜드 포트폴리오(`설화수 Sulwhasoo` · `라네즈 LANEIGE`) & 지속가능성 뉴스룸:** `9px~30px` 라운드 카드에 세라믹 장인정신과 임상 데이터를 나란히 전시한다.

---

## 5. Elevation & Shapes (입체감, 테두리 및 곡률 문법)

### 5.1 실측 Border Radius 분포 (`[실측]`)
단순 직각(`0px`)이 아니라 **유기적이고 부드러운 곡률 스펙트럼**이 실측되었다 `[실측]`:

- **`30px` (9회) & `50px` (6회):** 대형 배너 프레임, 주요 필 버튼(`radius: 30px`) `[실측]`
- **`15px` (9회) & `9px` (9회):** 브랜드 스토리 카드, 아티클 썸네일, R&D 마일스톤 패널 `[실측]`
- **`5px` (6회) & `10px` (5회):** 카테고리 배지, 콤팩트 필터 버튼 `[실측]`
- **`100%` (16회) & `50%` (8회):** 타임라인 노드 인디케이터, 원형 화살표 컨트롤 `[실측]`

---

## 6. Components (핵심 컴포넌트 스펙)

1. **R&D 연구 마일스톤 셀렉터 (`milestone-chip`)**
   - 연도·핵심 기술 칩 목록(`9px` 반경, `#F5F5F5` 바탕). 활성 칩은 `#005295` 아모레 블루로 전환되고, 하단 디테일 카드(`15px` 반경, `1px solid #E0E0E0`)에 연구 배경, 핵심 성분, 적용 브랜드, 특허/성과(`tabular-nums`)가 갱신된다.
2. **브랜드 스토리 카드 (`story-card`)**
   - 상단 사진(`radius: 15px 15px 0 0` 또는 내부 `9px` 인셋) + `Buri Serif` 브랜드명(`설화수 Sulwhasoo` / `라네즈 LANEIGE`) + `#E8ECF1` 블루 워시 배지(`HERITAGE` / `WATER SCIENCE`).
3. **지속가능성 & 뉴스룸 카드 (`esg-badge`)**
   - `#007F4D` / `#12C17C` 실측 그린을 활용한 `Sustainability` 지표 배지와 `#0464B3` 코발트 블루 아티클 링크.

---

## 7. Interactive & Motion (인터랙션, 상태 변화 및 모션)

- **연구 연대기 마일스톤 전환:** `1954` 화장품 연구실 설립부터 `1966` 인삼 연구, `1997` 설화수 론칭, `2008` 라네즈 수분 과학, `2025` 바이오·AI 피부 솔루션까지 5단계 연혁 탭이 연구 스토리와 수치를 즉시 바꾼다.
- **브랜드 & ESG 아젠다 필터:** `전체 보기`, `설화수 · 헤리티지`, `라네즈 · 워터사이언스`, `지속가능성` 필터로 뉴스·아카이브 그리드를 전환한다.
- **모션 제어:** `220ms ease-out` 페이드·보더 전환, `prefers-reduced-motion: reduce` 완벽 준수.

---

## 8. Responsive Behavior (반응형 브레이크포인트 및 터치 타겟)

| 브레이크포인트 | 너비 구간 | 레이아웃 변환 |
|---|---|---|
| Mobile | `< 640px` (`390px` 기준) | 히어로·마일스톤 1열 수직 스택, 연혁 셀렉터 가로 스크롤 칩(`>= 44px` 높이), 브랜드 스토리 카드 1열, `Buri` 제목 `24px` 축소 |
| Tablet | `640px ~ 1023px` | 브랜드 스토리 2열, 마일스톤 좌우 분할 또는 상하 2단 |
| Desktop | `1024px ~ 1440px` (`1440px` 기준) | `1280px` 갤러리 컨테이너, 히어로 비대칭 2열, 3열 아카이브 그리드 |

---

## 9. Do's, Don'ts & Known Gaps (실무 적용 원칙 및 실측 공백)

### Do
- `#FFFFFF` 캔버스와 `#E0E0E0`/`#F5F5F5` 무채색 프레임 위에 `#005295` · `#0464B3` · `#062C5E` 아모레 블루 계열을 계층적으로 사용한다 `[실측]`.
- `Buri` 명조 계열 세리프 제목과 `AritaDotum`/`Pretendard` 본문을 조합해 뷰티 R&D 기업의 품격을 유지한다 `[실측]`.
- 실측된 `9px`, `15px`, `30px` 곡률 단계를 일관되게 적용해 딱딱한 직각(`0px`) 일변도를 피한다 `[실측]`.

### Don't
- `0px` 직각만 고집해 실측된 `9px~30px` 아모레퍼시픽 공식 곡률 정체성과 어긋나게 설계하지 않는다.
- 웜 베이지(`#FAF9F6`)나 저대비 회색 텍스트를 남용해 `#005295` 아모레 블루의 선명한 기업 정체성을 지우지 않는다.

### Known Gaps (`[실측]` 한계)
- **오리진 HTML 메타 타이틀 상태 (`[실측]`):** `https://www.apgroup.com/int/ko/` 실측 시 `nav_items` 배열이 빈 값(`[]`)으로 반환되었고 `<title>` 태그에 `"TEST International Main Homepage | LANEIGE"` 테스트 문자열이 잔존하였다 `[실측]`. 이에 본 명세서에서는 동일 응답에서 실측된 `headings` 9개(`Create New Beauty`, `Sustainability`, `Innovation`, `Story of Amorepacific` 등)와 35종 hex 및 서체 데이터를 중심으로 정규화하였다 `[실측]`.
- **예시 수치 표기:** 프리뷰 내 연도별 임상/특허 요약 문구의 일부 예시 지표는 `예시 데이터 (Sample dataset)`로 명시한다.
