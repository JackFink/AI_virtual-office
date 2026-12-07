---
id: gl-hlth-hims
name: 개인화 D2C 텔레헬스 & 처방 큐레이션 (Hims & Hers 벤치마크)
tagline: 웜 오트 크림(#F7F4EF) 캔버스와 차콜 잉크(#111111), 테라코타(#C86D51) · 보태니컬 세이지(#5B7A67) 에디토리얼 악센트, 16px~24px 촉각적 라운드 카드와 3단계 맞춤 문진(Treatment Matcher)을 결합한 글로벌 D2C 헬스케어 디자인 시스템
catalog_track: "benchmark"
region: "global"
page_type: "brand-app"
industry_group: "healthcare_lifestyle"
benchmark_brand: "Hims & Hers"
benchmark_platform: "글로벌 웰니스 D2C 구독 플랫폼"
benchmark_rank_note: "Hims & Hers 공식 웹·앱 대표 UX 레퍼런스"
domains:
  - 헬스케어·라이프
  - 웰니스 구독 D2C
  - 문진·맞춤 처방
tags:
  - design-theme
  - theme/gl-hlth-hims
  - region/global
  - type/brand-app
  - industry/healthcare_lifestyle
default_mode: light
custom_preview: true
version: hims-web-research-v1
colors:
  oat-cream: "#F7F4EF"
  sand-surface: "#EFEAE1"
  card-white: "#FFFFFF"
  ink: "#111111"
  body: "#3A3733"
  muted: "#645F59"
  hairline: "#E3DDD3"
  terracotta: "#C86D51"
  terracotta-aa: "#9E472D"
  terracotta-wash: "#F8ECE7"
  sage: "#5B7A67"
  sage-deep: "#3F5A4A"
  sage-wash: "#EBF1ED"
  amber-warm: "#D99B52"
  dark-canvas: "#141210"
  dark-surface: "#1E1B18"
  dark-elevated: "#27231F"
  dark-border: "#3A342E"
  dark-ink: "#F7F4EF"
  dark-muted: "#BDB5AB"
typography:
  display-xl:
    fontFamily: "'Plus Jakarta Sans', 'DM Sans', -apple-system, sans-serif"
    fontSize: "48px"
    fontWeight: 600
    lineHeight: 1.08
    letterSpacing: "-0.03em"
  display-editorial:
    fontFamily: "'Instrument Serif', 'Playfair Display', Georgia, serif"
    fontSize: "40px"
    fontWeight: 400
    lineHeight: 1.12
    letterSpacing: "-0.015em"
  heading-md:
    fontFamily: "'Plus Jakarta Sans', 'DM Sans', -apple-system, sans-serif"
    fontSize: "24px"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.02em"
  body-lg:
    fontFamily: "'Plus Jakarta Sans', 'DM Sans', -apple-system, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.55
  body-md:
    fontFamily: "'Plus Jakarta Sans', 'DM Sans', -apple-system, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.55
  body-sm:
    fontFamily: "'Plus Jakarta Sans', 'DM Sans', -apple-system, sans-serif"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1.45
  caption-xs:
    fontFamily: "'Plus Jakarta Sans', 'DM Sans', -apple-system, sans-serif"
    fontSize: "12px"
    fontWeight: 600
    lineHeight: 1.35
rounded:
  sm: "10px"
  md: "16px"
  lg: "20px"
  xl: "24px"
  pill: "9999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  xxl: "56px"
  section: "80px"
components:
  top-nav:
    backgroundColor: "{colors.oat-cream}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline}"
    height: "68px"
  category-tile:
    backgroundColor: "{colors.card-white}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.xl}"
  matcher-card:
    backgroundColor: "{colors.card-white}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.xl}"
  pill-cta:
    backgroundColor: "{colors.ink}"
    hoverBackgroundColor: "{colors.terracotta-aa}"
    textColor: "{colors.oat-cream}"
    rounded: "{rounded.pill}"
    height: "48px"
  clinical-badge:
    backgroundColor: "{colors.sage-wash}"
    textColor: "{colors.sage-deep}"
    accentColor: "{colors.sage}"
    rounded: "{rounded.pill}"
---

# 개인화 D2C 텔레헬스 & 처방 큐레이션 — Hims & Hers (`gl-hlth-hims`)

- **기준 브랜드:** Hims & Hers · `https://www.forhims.com` `[실측: HTTP 403]` · `[웹조사 기반]`
- **문서 성격:** `forhims.com` 라이브 응답 텔레메트리 검증 결과(HTTP 403)와 공개 웹 D2C 텔레헬스 UI 리서치(`[웹조사 기반]`)를 통합한 디자인 시스템 명세
- **참고 범위:** `2026-12` 기준 실측 프로브(`http_status: 403`, `html_bytes: 85`) 확인 후 Hims & Hers 공식 웹 브랜드 토큰으로 보강 `[웹조사 기반]`

---

## 1. Overview (개요 및 브랜드 정체성)

Hims & Hers는 탈모(Hair), 체중 관리(Weight Loss), 불안·멘탈 케어(Anxiety / Mental Health), 피부(Skin) 등 민감하고 개인적인 건강 고민을 **부담 없는 소비재 브랜드처럼 친근하고 투명하게 안내하는 글로벌 D2C 텔레헬스 플랫폼**이다 `[웹조사 기반]`.

시각 전략의 핵심은 **탈(脫)병원화(De-clinicalized Warmth)** 다. 차가운 흰색과 멸균 블루 대신 따뜻한 **오트 크림(`#F7F4EF`)** 을 전역 바탕에 깔고, 선명한 **차콜 잉크(`#111111`)** 와 인간적인 **테라코타(`#C86D51`) · 보태니컬 세이지(`#5B7A67`)** 를 조화시킨다 `[웹조사 기반]`. 모든 카테고리 타일과 문진 카드는 **`16px~24px`의 넉넉한 라운드 곡률**로 설계되어 "처방전"이 아니라 "나를 위한 일상 웰니스 루틴"을 고르는 감각을 만든다 `[웹조사 기반]`.

- **디자인 철학:** "따뜻한 오트 크림 위에서 한 번에 한 질문씩 답하며 내게 맞는 의료 케어를 찾는 D2C 텔레헬스"
- **핵심 시각 토큰:** `#F7F4EF` 오트 크림, `#111111` 차콜 잉크, `#C86D51` 테라코타, `#5B7A67` 세이지, `16px~24px` 카드 반경, 4대 카테고리 타일(`Hair`, `Weight Loss`, `Anxiety`, `Skin`) `[웹조사 기반]`
- **브랜드 표기 원칙:** 라이브 프리뷰 로고, 타이틀, 내비게이션 전반에 **Hims & Hers** 실명을 직접 표기한다.

---

## 2. Colors (컬러 시스템 및 대비 규칙)

### 2.1 브랜드 및 클리니컬-에디토리얼 팔레트 (`[웹조사 기반]`)

| 역할 | 토큰명 | Hex | 근거 | 용도 |
|---|---|---|---|---|
| 웜 오트 크림 | `{colors.oat-cream}` | `#F7F4EF` | `[웹조사 기반]` | 전역 페이지 캔버스, 헤더 바탕 |
| 샌드 서브 서피스 | `{colors.sand-surface}` | `#EFEAE1` | `[웹조사 기반]` | 프로그레스 트랙, 2차 정보 패널 |
| 크림 화이트 카드 | `{colors.card-white}` | `#FFFFFF` | `[웹조사 기반]` | 카테고리 타일, 3단계 문진 카드 |
| 차콜 잉크 | `{colors.ink}` | `#111111` | `[웹조사 기반]` | 헤드라인, 1차 CTA 버튼(`#111111` 바탕 `#F7F4EF` 글씨) |
| 테라코타 악센트 | `{colors.terracotta}` | `#C86D51` | `[웹조사 기반]` | Hair / Weight 카테고리 포인트, 아이콘 배경, 프로그레스 바 |
| AA 보정 테라코타 | `{colors.terracotta-aa}` | `#9E472D` | 접근성 보정 | 흰 배경 위 테라코타 텍스트 링크·강조 수치(`5.78:1`) |
| 보태니컬 세이지 | `{colors.sage}` | `#5B7A67` | `[웹조사 기반]` | Anxiety / Skin 카테고리 포인트, 의료진 검증 인디케이터 |
| 세이지 딥 & 워시 | `{colors.sage-deep}` / `{colors.sage-wash}` | `#3F5A4A` / `#EBF1ED` | `[웹조사 기반]` | `Board-Certified Provider` 배지(`7.42:1`) |
| 웜 헤어라인 | `{colors.hairline}` | `#E3DDD3` | `[웹조사 기반]` | 1px 카드 외곽선, 문진 선택지 경계 |

### 2.2 명암비 및 색채 접근성 규칙
- **오트 크림(`#F7F4EF`) 위 차콜 잉크(`#111111`):** `17.2:1` 이상의 초고대비로 긴 문진 질문과 복약 주의사항을 피로감 없이 읽을 수 있다.
- **테라코타(`#C86D51`) 텍스트 제한:** `#C86D51`은 `#FFFFFF` 위 대비가 `3.58:1`로 18px 미만 본문 텍스트에는 부족하므로, **그래픽 태그·아이콘 링·대형 포인트**에 사용하고 작은 텍스트 링크나 배지 글씨에는 **`#9E472D` (`{colors.terracotta-aa}`)** 를 적용해 `5.78:1` 이상을 확보한다.

---

## 3. Typography (타이포그래피 스케일 및 계층)

친근한 모던 지오메트릭 산세리프(`Plus Jakarta Sans` / `DM Sans`)를 주력으로 쓰되, 에디토리얼 문구 강조 부위에 얇은 세리프(`Instrument Serif` / `Playfair Display`)를 부분 결합해 라이프스타일 매거진 감성을 더한다 `[웹조사 기반]`.

### 3.1 타이포그래피 스케일 (`[웹조사 기반]`)

| 토큰 | 크기 | 굵기 | 행간 | 사용처 |
|---|---|---|---|---|
| `{typography.display-xl}` | `48px` | `600` | `1.08` | D2C 메인 히어로 헤드라인 |
| `{typography.display-editorial}` | `40px` | `400` | `1.12` | 세리프 이탤릭 키워드 강조, 웰니스 선언문 |
| `{typography.heading-md}` | `24px` | `600` | `1.25` | 4대 케어 카테고리, 3단계 매처 질문 타이틀 |
| `{typography.body-lg}` | `17px` | `400~500` | `1.55` | 히어로 서브카피, 맞춤 처방 추천 결과 요약 |
| `{typography.body-md}` | `15px` | `400~600` | `1.55` | 문진 선택 옵션, 의료진 리뷰 안내, CTA 레이블 |
| `{typography.body-sm}` | `13px` | `500` | `1.45` | 카테고리 태그(`Rx`, `Daily`, `Discreet Delivery`) |
| `{typography.caption-xs}` | `12px` | `600` | `1.35` | 임상 참고 주석, HIPAA/비대면 진료 고지 |

### 3.2 수치·구독 표기 규칙
- 월 구독료(`$29/mo`, `$49/mo`), 단계 표시(`Step 1 of 3`), 배송 주기(`Every 30 days`), 임상 만족도(`94%`)는 `font-variant-numeric: tabular-nums`로 정렬한다.

---

## 4. Layout & Spacing (레이아웃 그리드 및 여백 시스템)

- **최대 컨테이너 폭:** `1280px` 중앙 정렬(데스크톱 좌우 `28px` 패딩, 모바일 `16px`).
- **3단 D2C 텔레헬스 흐름:**
  1. **오트 크림 상단 헤더 (`68px`):** `hims & hers` 워드마크 + 4대 핵심 카테고리(`Hair`, `Weight`, `Skincare`, `Mental Health`) + `Start Assessment` 필 버튼.
  2. **카테고리 타일 & 클리닉 히어로 (`1.05fr : 0.95fr`):** 좌측은 친근한 웰니스 헤드라인과 **4대 케어 타일(`Hair`, `Weight Loss`, `Anxiety`, `Skin`)**, 우측은 정갈한 클리닉 공간 사진(`./img/med-clinic-lobby.jpg`)과 의료진 검토 보증 카드를 배치한다.
  3. **3단계 인터랙티브 트리트먼트 매처 (`3-Step Treatment Matcher`):** 한 화면에 한 단계씩(`Step 1: Focus Area` → `Step 2: Primary Goal` → `Step 3: Routine Preference`) 집중하게 하는 점진적 공개(Progressive Disclosure) 위저드를 구현해, 마지막 3단계 완료 시 맞춤형 케어 플랜 카드와 월 구독 예상 요금을 제시한다.

---

## 5. Elevation & Shapes (입체감, 테두리 및 곡률 문법)

- **촉각적 라운드 (`16px~24px`):** 카테고리 타일과 문진 카드에는 `20px`~`24px` (`{rounded.xl}`)의 넉넉한 곡률을, 문진 옵션 버튼에는 `16px` (`{rounded.md}`)을, CTA에는 `9999px` 알약 형태를 적용한다 `[웹조사 기반]`.
- **무그림자 톤 레이어링:** `#F7F4EF`(바탕) → `#FFFFFF`(카드) → `#EFEAE1`(보조 트랙) 간의 부드러운 크림 톤 차이와 `1px solid #E3DDD3` 보더로 온화한 입체감을 만든다.

---

## 6. Components (핵심 컴포넌트 스펙)

1. **4대 케어 카테고리 타일 (`category-tile`)**
   - `Hair`, `Weight Loss`, `Anxiety`, `Skin` 4열 그리드(모바일 2열). 각 타일은 테라코타(`#C86D51`) 또는 세이지(`#5B7A67`) 아이콘 원형 배지, 간결한 1줄 설명, `Rx / Daily` 칩을 포함하며 클릭 시 하단 3단계 매처의 Step 1을 자동 선택하고 스크롤 연동된다.
2. **3단계 트리트먼트 매처 (`matcher-card`)**
   - 상단 스텝 인디케이터(`Step 1 / 3` + `#C86D51` 프로그레스 바).
   - Step 1(관심 분야), Step 2(세부 목표), Step 3(선호 제형/빈도)를 선택하면 최종 추천 결과 카드(성분 조합 예시, 월 구독 예상가, 의료진 비대면 검토 안내, `Reset Matcher` 버튼)를 즉시 렌더링한다.
3. **클리니컬 트러스트 배지 (`clinical-badge`)**
   - `#EBF1ED` 세이지 워시 바탕 + `#3F5A4A` 텍스트로 `Licensed Providers` · `Discreet Delivery` 신뢰 요소를 과장 없이 전달한다.

---

## 7. Interactive & Motion (인터랙션, 상태 변화 및 모션)

- **3단계 스텝 문진 위저드:** 카테고리 타일 선택 또는 Step 1~3 버튼 클릭으로 상태가 진행되며 `Back` / `Restart` 내비게이션을 지원한다.
- **카테고리별 결과 매핑:** `Hair` 선택 시 두피·모발 케어 목표(예: 굵기 유지 vs 탈모 진행 완화)가, `Weight Loss` 선택 시 대사·식습관 관리 목표가 동적으로 바뀐다.
- **모션 제어:** `200ms cubic-bezier(0.2, 0.8, 0.2, 1)` 프로그레스 바·카드 호버 전환, `prefers-reduced-motion: reduce` 대응.

---

## 8. Responsive Behavior (반응형 브레이크포인트 및 터치 타겟)

| 브레이크포인트 | 너비 구간 | 레이아웃 변환 |
|---|---|---|
| Mobile | `< 640px` (`390px` 기준) | 카테고리 타일 `2열`(`gap: 10px`), 히어로 1열 스택, 3단계 매처 옵션 버튼 전폭(`min-height: 48px`) |
| Tablet | `640px ~ 1023px` | 카테고리 타일 `2열`, 매처 2열 옵션 그리드 |
| Desktop | `1024px ~ 1440px` (`1440px` 기준) | `1280px` 컨테이너, 카테고리 타일 `4열`, 히어로 `1.05fr : 0.95fr`, 매처 좌우 2단(문진 폼 + 실시간 프리뷰 요약) |

---

## 9. Do's, Don'ts & Known Gaps (실무 적용 원칙 및 실측 공백)

### Do
- `#F7F4EF` 웜 오트 크림 바탕과 `#111111` 잉크, `#C86D51` 테라코타, `#5B7A67` 세이지를 조합해 따뜻하고 개방적인 D2C 헬스 톤을 구축한다 `[웹조사 기반]`.
- `16px~24px` 넉넉한 라운드 카드와 단계별 문진 UI로 심리적 저항감을 낮춘다 `[웹조사 기반]`.
- 모든 처방 관련 예시 화면에 의료진 검토 필요성 및 `Sample dataset / 예시 데이터` 고지를 명확히 둔다.

### Don't
- 차가운 병원 블루나 경고성 붉은색을 남용해 민감한 건강 고민 탐색을 위축시키지 않는다.
- 한 화면에 10개 이상의 문진 질문을 한꺼번에 펼쳐 입력 피로를 주지 않는다.

### Known Gaps (`[실측]` 한계)
- **오리진 HTTP 403 차단 (`[실측]`):** `https://www.forhims.com` 대상 자동 프로브 결과 `http_status: 403`, `html_bytes: 85`로 정적 CSS/DOM 텔레메트리가 차단되었다 `[실측]`.
- **보강 출처:** 본 명세서의 `#F7F4EF` / `#111111` / `#C86D51` / `#5B7A67` 컬러 팔레트, `16px~24px` 카드 곡률, `Hair / Weight Loss / Anxiety / Skin` D2C 카테고리는 공개 웹 리서치(`[웹조사 기반]`)를 통해 보강하였으며, 프리뷰 내 요금·추천 플랜은 `Sample dataset / 예시 데이터`로 표기한다.
