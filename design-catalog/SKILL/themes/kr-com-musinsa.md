---
id: kr-com-musinsa
name: 모노크롬 패션 랭킹 쇼룸 (무신사 벤치마크)
tagline: 쿨 콘크리트(#F5F5F5/#EBEBEB)와 볼드 잉크(#111111), 코발트 블루(#245EFF/#3A6EFF), 드롭 레드(#F31110)로 고밀도 실시간 랭킹과 스냅 코디를 전개하는 국내 1위 패션 플랫폼 디자인 시스템
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "commerce"
benchmark_brand: "무신사 (MUSINSA)"
benchmark_platform: "국내 1위 패션 플랫폼 웹·앱"
benchmark_rank_note: "무신사 (MUSINSA) 공식 웹·앱 대표 UX 레퍼런스"
domains:
  - 커머스·리테일
  - 패션 플랫폼
  - 실시간 랭킹
tags:
  - design-theme
  - theme/kr-com-musinsa
  - region/kr
  - type/brand-app
  - industry/commerce
default_mode: light
custom_preview: true
version: mds-2.0-telemetry
colors:
  primary: "#111111"
  on-primary: "#FFFFFF"
  cobalt: "#245EFF"
  cobalt-bright: "#3A6EFF"
  drop-red: "#F31110"
  drop-red-soft: "#F73C3B"
  drop-crimson: "#B90000"
  amber-accent: "#FA9200"
  canvas: "#FAFAFA"
  surface-concrete: "#F5F5F5"
  surface-tile: "#EBEBEB"
  surface-panel: "#F0F0F0"
  surface-card: "#FFFFFF"
  ink: "#171717"
  ink-strong: "#111111"
  body: "#2A2A2A"
  slate-body: "#4A4A4A"
  muted: "#5E646A"
  muted-soft: "#8A8A8A"
  hairline: "#E4E4E4"
  hairline-strong: "#E0E0E0"
  dark-canvas: "#0E0F12"
  dark-surface: "#17181D"
  dark-elevated: "#202229"
  dark-border: "#2E313B"
typography:
  display-xl:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "22px"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.025em"
  display-lg:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "19px"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.02em"
  heading-md:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "16px"
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: "-0.015em"
  body-md:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: "-0.01em"
  body-sm:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: "0"
  caption-md:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.33
    letterSpacing: "0"
  badge-micro:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "11px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0"
  micro-rank:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "10px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0"
  mono-sku:
    fontFamily: "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
    fontSize: "12px"
    fontWeight: 600
    lineHeight: 1.4
rounded:
  none: "0px"
  xxs: "1.5px"
  xs: "2px"
  sm: "4px"
  md: "8px"
  lg: "10px"
  xl: "18px"
  pill: "100px"
  full: "9999px"
spacing:
  xxs: "2px"
  xs: "4px"
  sm: "8px"
  md: "12px"
  base: "16px"
  lg: "20px"
  xl: "24px"
  xxl: "32px"
  section: "48px"
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-strong}"
    borderBottom: "1px solid {colors.hairline}"
    height: "56px"
  mds-tab-bar:
    backgroundColor: "{colors.surface-concrete}"
    textColor: "{colors.muted}"
    activeTextColor: "{colors.ink-strong}"
    fontSize: "12px"
  filter-pill:
    backgroundColor: "{colors.surface-concrete}"
    activeBackgroundColor: "{colors.ink-strong}"
    textColor: "{colors.body}"
    activeTextColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
    height: "36px"
  product-card:
    backgroundColor: "{colors.surface-card}"
    mediaBackground: "{colors.surface-tile}"
    rounded: "{rounded.sm}"
    border: "1px solid {colors.hairline}"
  rank-badge:
    backgroundColor: "{colors.ink-strong}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xs}"
  drop-badge:
    backgroundColor: "{colors.drop-red}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xs}"
  cobalt-cta:
    backgroundColor: "{colors.cobalt}"
    hoverBackgroundColor: "{colors.cobalt-bright}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    height: "44px"
  snap-card:
    backgroundColor: "{colors.surface-tile}"
    rounded: "{rounded.md}"
    border: "1px solid {colors.hairline-strong}"
---

# 모노크롬 패션 랭킹 쇼룸 — 무신사 (`kr-com-musinsa`)

- **기준 브랜드:** 무신사 (MUSINSA) · `https://www.musinsa.com/main/musinsa/recommend` `[실측]`
- **문서 성격:** `MDS 2.0` (`mds@1da2919514f3.css`) 및 Next.js 프로덕션 CSS 번들 실측 기반 디자인 시스템 명세
- **참고 범위:** `2026-12` 기준 HTTP 200 실측 (`html_bytes: 147,157`, CSS 5블록, CSS 변수 17개, hex 35종 분석) `[실측]`

---

## 1. Overview (개요 및 브랜드 정체성)

무신사(MUSINSA)의 웹·앱 인터페이스는 수천 개 입점 브랜드의 의류, 스니커즈, 스냅 화보가 색감 왜곡 없이 공존할 수 있도록 **극도로 중립적인 쿨 콘크리트 무채색 무대(`#FAFAFA` / `#F5F5F5` / `#EBEBEB`)**를 기본 바닥으로 삼는다 `[실측]`. 배경과 카드 프레임을 무채색으로 억제함으로써, 제품 사진 자체의 워싱 데님, 네온 스니커즈, 가죽 질감이 UI 크롬과 충돌하지 않고 즉각적인 시각 우선순위를 확보한다.

여기에 무신사 특유의 역동성을 부여하는 두 가지 기능성 컬러 볼티지가 **코발트 블루(`#245EFF` / `#3A6EFF`)**와 **드롭 레드(`#F31110` / `#F73C3B`)**다 `[실측]`. 코발트는 멤버십·큐레이션 액션과 선택적 포커스를 담당하고, 레드는 실시간 할인율·한정 드롭·품절 임박 신호에만 정밀하게 투여된다.

- **디자인 철학:** "무채색 쇼룸 위에 올리는 고밀도 랭킹과 스트리트 스냅"
- **핵심 시각 토큰:** `--layout-bg-color: #fafafa`, `--layout-bg-contents-color: #f5f5f5`, 1px `--mds-border-*` 헤어라인, `4px` 중심의 스퀘어 카드 반경 + `100px` 필 필터 공존 `[실측]`
- **시안 가상 브랜드명:** `MONO ARCHIVE SEOUL` *(라이브 프리뷰 내 가상 예시 표기)*

---

## 2. Colors (컬러 시스템 및 대비 규칙)

### 2.1 실측 컬러 빈도 분포 (`[실측]`)
프로덕션 CSS 5개 블록에서 추출된 상위 컬러는 쿨 그레이 계열의 압도적 비중과 블루/레드 포인트의 이분화를 보여준다 `[실측]`:

| 역할 | 토큰명 | Hex | 실측 빈도 | 용도 |
|---|---|---|---|---|
| 콘텐츠 서피스 | `{colors.surface-concrete}` | `#F5F5F5` | 11회 | `--layout-bg-contents-color`, 랭킹 컨테이너 배경 `[실측]` |
| 타일·스냅 바탕 | `{colors.surface-tile}` | `#EBEBEB` | 8회 | 상품 썸네일 플레이트, 비활성 칩 배경 `[실측]` |
| 페이지 캔버스 | `{colors.canvas}` | `#FAFAFA` | CSS 변수 | `--layout-bg-color`, 전체 페이지 바닥 `[실측]` |
| 코발트 액센트 | `{colors.cobalt}` | `#245EFF` | 7회 | 큐레이션 CTA, 멤버십·쿠폰 링크 `[실측]` |
| 브라이트 코발트 | `{colors.cobalt-bright}` | `#3A6EFF` | 5회 | 인터랙션 강조, 선택 링, 배지 보조 `[실측]` |
| 헤어라인 보더 | `{colors.hairline-strong}` | `#E0E0E0` | 5회 | 그리드 구분선, 인풋 경계선 `[실측]` |
| 소프트 헤어라인 | `{colors.hairline}` | `#E4E4E4` | 2회 | 내부 카드 경계선, 표 행 구분 `[실측]` |
| 보조 텍스트 | `{colors.muted-soft}` | `#8A8A8A` | 5회 | 정가 취소선, 조회수, 브랜드 서브 메타 `[실측]` |
| 슬레이트 본문 | `{colors.slate-body}` | `#4A4A4A` | 4회 | 필터 보조 텍스트, 상세 설명 `[실측]` |
| 볼드 잉크 | `{colors.body}` / `{colors.ink}` | `#2A2A2A` / `#171717` | 3회 / 1회 | 상품명, 가격 수치, 헤딩 본문 `[실측]` |
| 드롭 레드 | `{colors.drop-red}` | `#F31110` | 3회 | 할인율(`30%`), 라이브 드롭 카운트다운 `[실측]` |
| 세컨더리 레드 | `{colors.drop-red-soft}` | `#F73C3B` | 2회 | 한정 수량 알림, 타임세일 배지 `[실측]` |
| 앰버 포인트 | `{colors.amber-accent}` | `#FA9200` | 2회 | 별점·리뷰 평점 아이콘 `[실측]` |

### 2.2 접근성 및 명암비 원칙
- **라이트 모드:** `#171717` / `#111111` 잉크와 `#FAFAFA` 바닥 간 명암비는 `17.5:1` 이상이며, `#245EFF` 코발트 버튼 위 `#FFFFFF` 텍스트 명암비는 `5.21:1`로 WCAG AA(4.5:1)를 충족한다.
- **드롭 레드 사용 제한:** `#F31110`은 흰 배경 위 `4.33:1` 수준이므로 12px 이하 본문에는 직접 쓰지 않고, `700` 굵기의 할인율(`14px+`)이나 흰 글씨가 올라간 솔리드 배지(`#B90000` 보강 또는 `14px bold`)로만 운용한다.
- **다크 모드 대응:** 쇼룸 프리뷰 및 야간 탐색에서는 `#0E0F12` 딥 차콜 바닥과 `#17181D` 서피스 위에 `#3A6EFF` 코발트와 `#F73C3B` 레드를 유지하여 야간 가독성을 확보한다.

---

## 3. Typography (타이포그래피 스케일 및 계층)

무신사는 `Pretendard`를 단일 주력 서체로 삼아(`Pretendard` 15회, `Pretendard, Apple SD Gothic Neo, sans-serif` 4회, `Pretendard Variable` 1회 실측) 전 세계 다국어 확장(`Hiragino Sans`, `PingFang SC/TC`)까지 동일한 골격으로 유지한다 `[실측]`.

### 3.1 실측 폰트 스케일 (`[실측]`)
대형 히어로 텍스트보다 **11px~14px 고밀도 커머스 스펙 구간**이 전체 선언의 60% 이상을 차지한다 `[실측]`:

| 토큰 | 실측 크기 | 실측 빈도 | 권장 굵기 | 행간 | 주 사용처 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | `22px` | 4회 | `700` | `1.25` | 섹션 대제목, 기획전 타이틀 `[실측]` |
| `{typography.display-lg}` | `19px` / `21px` | 4회 / 4회 | `700` | `1.30` | 스냅 쇼케이스, 브랜드 관 헤더 `[실측]` |
| `{typography.heading-md}` | `16px` / `18px` | 7회 / 4회 | `700` | `1.35` | 랭킹 카드 가격, 탭 그룹 헤더 `[실측]` |
| `{typography.body-md}` | `14px` / `15px` | 18회 / 4회 | `400~600` | `1.45` | 상품명 2줄, 브랜드명, 필터 라벨 `[실측]` |
| `{typography.body-sm}` | `13px` | 22회 (최다) | `400~500` | `1.40` | 본문 리스트, 리뷰 요약, 스펙 메타 `[실측]` |
| `{typography.caption-md}` | `12px` | 13회 | `500~600` | `1.33` | `--mds-tab-text-item-size`, 카테고리 탭 `[실측]` |
| `{typography.badge-micro}` | `11px` | 15회 | `700` | `1.20` | 쿠폰 적용가, 무신사 단독 배지 `[실측]` |
| `{typography.micro-rank}` | `8px~10px` | 5~6회 | `700` | `1.20` | 초소형 상태 점/태그, 순위 변동 화살표 `[실측]` |

### 3.2 수치 정렬 및 줄바꿈 규칙
- **가격·할인율·카운트다운:** 모든 원화 가격(`₩149,000`), 할인율(`25%`), 랭킹 순위(`01`~`12`), 드롭 타이머(`02:14:09`)에는 반드시 `font-variant-numeric: tabular-nums`를 적용해 실시간 업데이트 시 레이아웃 흔들림을 차단한다.
- **한국어 어절 보호:** 상품명과 에디토리얼 헤드라인에 `word-break: keep-all`을 적용해 조사·단어가 중간에 끊기는 현상을 방지한다.

---

## 4. Layout & Spacing (레이아웃 그리드 및 여백 시스템)

- **최대 컨테이너 폭:** `1360px` 중앙 정렬(좌우 `24px` 패딩, 모바일 `16px`).
- **4px 모듈러 간격:** `4px` / `8px` / `12px` / `16px` / `24px` / `32px`의 촘촘한 격자 단위를 따른다.
- **고밀도 쇼룸 분할:**
  1. **상단 카테고리 & 검색 유틸리티 바 (`56px`)**: 브랜드 워드마크 + `추천 | 랭킹 | 스냅 | 드롭 | 브랜드` 내비게이션 + 실시간 장바구니 카운트.
  2. **에디토리얼 스냅 & 드롭 히어로 (`7:5` 비대칭 2열)**: 좌측은 시즌 스냅 룩북 풀블리드 이미지 + 드롭 카운트다운/액션, 우측은 오늘의 아카이브 스니커즈·스냅 쇼케이스 카드 2종 스택.
  3. **실시간 랭킹 필터 리본 + 4열(모바일 2열) 상품 그리드**: `전체` / `아우터` / `스니커즈` 알약 필(`100px`)과 가격대·정렬 토글이 즉각 반응하는 고밀도 그리드.
  4. **스냅 코디 스트립 & 브랜드 큐레이션 테이블**: 모델 착장 신장/사이즈 스펙을 `tabular-nums` 12px 모노스페이스/산세리프로 나열.

---

## 5. Elevation & Shapes (입체감, 테두리 및 곡률 문법)

### 5.1 실측 Border Radius 분포 (`[실측]`)
무신사의 조형 언어는 **`4px`의 직각에 가까운 상품 카드**와 **`100px`의 알약형 필터 칩**이 공존하는 이중 반경 시스템이다 `[실측]`:

- **`4px` (16회, 최다 실측):** 상품 썸네일 컨테이너, 드롭다운 메뉴, 랭킹 카드, 툴팁 `[실측]`
- **`8px` (6회):** 대형 기획전 배너 카드, 스냅 코디 모달, 룩북 프레임 `[실측]`
- **`100px` / `9999px` (6회 / 2회):** 카테고리 필터 필, 검색 바, 퀵 태그 버튼 `[실측]`
- **`0px` (4회):** 풀블리드 구분 바, 상단 스티키 내비게이션 경계선 `[실측]`
- **`2px` (2회):** 초소형 순위 배지(`1위`, `단독`, `쿠폰`) `[실측]`

### 5.2 평면적 깊이 계층
- 그림자(`box-shadow`)는 플로팅 드롭다운을 제외하면 사실상 `none`이다.
- 계층은 `#FAFAFA`(바탕) → `#FFFFFF`(카드) → `#F5F5F5`(콘텐츠 구획) → `#EBEBEB`(이미지 플레이트)의 **4단계 명도 스텝**과 `1px solid #E4E4E4` 경계선만으로 분리한다 `[실측]`.

---

## 6. Components (핵심 컴포넌트 스펙)

1. **실시간 랭킹 상품 카드 (`product-card`)**
   - 비율 `3:4` 또는 `4:5` 이미지 플레이트(`#EBEBEB`, `radius: 4px`), 좌상단 순위 배지(`#111111` 배경 `#FFFFFF` `tabular-nums` 숫자), 우하단 위시 하트 토글.
   - 이미지 하단 메타 3단 구조: ① 브랜드명(`12px bold #171717`) → ② 상품명 2줄 말줄임(`13px #4A4A4A`) → ③ 할인율(`#F31110` bold) + 최종가(`15px bold #111111`).
2. **스냅 코디 룩북 카드 (`snap-card`)**
   - `radius: 8px`, 모델 착장 사진 위에 착장 아이템 태그 수(`3개 아이템`)와 크리에이터 핸들(`12px`), 키/사이즈 메타(`178cm · L 착용`)를 오버레이 하단 바에 정갈하게 배치한다.
3. **드롭 릴리즈 티커 배너 (`drop-ticker`)**
   - `#111111` 다크 바 또는 `#F5F5F5` 콘크리트 바 위에 `#F31110` `LIVE DROP` 배지, 발매 시각(`11:00 KST`), 남은 시간 `tabular-nums` 카운트다운, 코발트 블루(`#245EFF`) 알림 신청 버튼을 결합한다.
4. **MDS 필터 필 그룹 (`filter-pill`)**
   - `height: 36px` (터치 최소 영역 확장을 위해 패딩 포함 `40~44px` 확보), `border-radius: 100px`, 비활성 `#EBEBEB` / `#4A4A4A`, 활성 `#111111` / `#FFFFFF`.

---

## 7. Interactive & Motion (인터랙션, 상태 변화 및 모션)

- **필터 전환:** `전체` / `아우터` / `스니커즈` 탭 클릭 시 페이지 리로드 없이 랭킹 카드 그리드와 결과 카운터가 즉시 재정렬된다.
- **호버 및 이미지 스케일:** 카드 호버 시 외곽 그림자를 띄우지 않고 이미지 내부만 `transform: scale(1.03)` (`180ms cubic-bezier(0.2, 0.8, 0.2, 1)`)으로 미세 확대한다.
- **상태 피드백:** `장바구니 담기` 및 `알림 신청` 클릭 시 버튼 상태가 즉시 `담김 ✓` 또는 `알림 설정됨`으로 토글되며 상단 카운터가 동기화된다.
- **접근성 모션 제어:** `@media (prefers-reduced-motion: reduce)` 환경에서는 모든 이미지 확대·카운트 애니메이션을 `0ms`로 비활성화한다.

---

## 8. Responsive Behavior (반응형 브레이크포인트 및 터치 타겟)

| 브레이크포인트 | 너비 구간 | 그리드 및 내비게이션 변화 |
|---|---|---|
| Mobile | `< 640px` (`390px` 기준) | 랭킹 카드 2열(`gap: 10px`), 히어로 1열 스택, 필터 필 가로 스크롤, 하단/상단 버튼 최소 `44px` 터치 높이 보장 |
| Tablet | `640px ~ 1023px` | 랭킹 카드 3열(`gap: 14px`), 스냅+드롭 히어로 1:1 분할 |
| Desktop | `1024px ~ 1440px` (`1440px` 기준) | 랭킹 카드 4열(`gap: 16px`), 히어로 `7:5` 비대칭, 전체 내비게이션 노출 |

- **수평 넘침 방지:** `html, body { overflow-x: hidden; }` 및 모바일 필터 스트립 내부 `overflow-x: auto; scrollbar-width: none;` 처리로 390px 뷰포트 깨짐을 원천 차단한다.

---

## 9. Do's, Don'ts & Known Gaps (실무 적용 원칙 및 실측 공백)

### Do
- 상품 썸네일 배경을 `#EBEBEB` 또는 `#F5F5F5`의 순수 무채색으로 유지하여 의류 원단의 실제 색감을 왜곡하지 않는다 `[실측]`.
- `#245EFF` 코발트 블루는 멤버십·드롭 알림 등 고의도 전환 CTA에만 절제해 사용한다 `[실측]`.
- 랭킹 순위, 할인율, 가격은 모두 `tabular-nums`로 정렬하여 시선이 수직으로 빠르게 훑어지도록 설계한다.

### Don't
- 카드에 무거운 드롭 섀도우나 보라/네온 그라데이션을 얹지 않는다.
- 상품 카드의 `4px` 반경을 `20px` 이상 둥글게 깎지 않는다(`100px` 반경은 오직 필터 필과 배지에만 허용) `[실측]`.
- 한 카드 안에 배지를 4개 이상 난립시키지 않고 `순위(좌상)` + `할인/단독(하단 1개)`으로 제한한다.

### Known Gaps (`[실측]` 한계)
- **정적 DOM 내비게이션:** `https://www.musinsa.com/main/musinsa/recommend` 정적 HTML 초기 응답에서는 `nav_items`와 `headings`가 클라이언트 하이드레이션 영역에 포함되어 빈 배열로 관측되었다 `[실측]`.
- **다크 모드 토큰:** 무신사 공식 웹(`MDS 2.0`)의 메인 추천 페이지는 라이트 모드(`#FAFAFA` / `#F5F5F5`)를 기본으로 제공하므로, 본 명세서의 다크 모드 팔레트(`#0E0F12`)는 시안 프리뷰 호환을 위해 설계된 파생 토큰이다.
