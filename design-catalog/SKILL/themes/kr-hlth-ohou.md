---
id: kr-hlth-ohou
name: 공간 사진 속 상품 태그 핀 (오늘의집 벤치마크)
tagline: 시그니처 스카이 시안(#35C5F0)과 순백(#FFFFFF) 캔버스, 다크 슬레이트 잉크(#2F3438), 클릭 가능한 + 상품 태그 핀 및 평수·스타일 필터가 결합된 라이프스타일 콘텐츠-커머스 디자인 시스템
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "healthcare_lifestyle"
benchmark_brand: "오늘의집 (Ohouse)"
benchmark_platform: "국내 1위 인테리어·라이프스타일 플랫폼"
benchmark_rank_note: "오늘의집 (Ohouse) 공식 웹·앱 대표 UX 레퍼런스"
domains:
  - 헬스케어·라이프
  - 인테리어·리빙
  - 커뮤니티 커머스
tags:
  - design-theme
  - theme/kr-hlth-ohou
  - region/kr
  - type/brand-app
  - industry/healthcare_lifestyle
default_mode: light
custom_preview: true
version: ohouse-web-research-v1
colors:
  primary: "#35C5F0"
  primary-hover: "#26AEE0"
  primary-aa: "#0277BD"
  primary-tint: "#EFFBFF"
  primary-border: "#BDEBF9"
  on-primary-aa: "#FFFFFF"
  on-primary-brand: "#0C2D38"
  canvas: "#FFFFFF"
  surface-warm: "#F7F8FA"
  surface-subtle: "#F0F2F5"
  hairline: "#EAEDEF"
  border-strong: "#DADFE4"
  ink: "#2F3438"
  body: "#42494F"
  muted: "#656E75"
  caption: "#828C94"
  deal-coral: "#F77D60"
  deal-coral-text: "#B83B1D"
  wood-warm: "#B88A5A"
  dark-canvas: "#121619"
  dark-surface: "#1A2025"
  dark-elevated: "#222A31"
  dark-border: "#2E3942"
  dark-ink: "#F2F6F8"
  dark-muted: "#9EB0BC"
typography:
  display-xl:
    fontFamily: "'Pretendard', -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "32px"
    fontWeight: 700
    lineHeight: 1.28
    letterSpacing: "-0.025em"
  heading-lg:
    fontFamily: "'Pretendard', -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "24px"
    fontWeight: 700
    lineHeight: 1.32
    letterSpacing: "-0.02em"
  heading-md:
    fontFamily: "'Pretendard', -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "18px"
    fontWeight: 700
    lineHeight: 1.38
    letterSpacing: "-0.015em"
  body-lg:
    fontFamily: "'Pretendard', -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "16px"
    fontWeight: 500
    lineHeight: 1.5
  body-md:
    fontFamily: "'Pretendard', -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.55
  body-sm:
    fontFamily: "'Pretendard', -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.45
  caption-xs:
    fontFamily: "'Pretendard', -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', sans-serif"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.35
rounded:
  none: "0px"
  xs: "4px"
  sm: "6px"
  md: "8px"
  lg: "12px"
  xl: "16px"
  pill: "9999px"
spacing:
  xxs: "4px"
  xs: "8px"
  sm: "12px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  xxl: "48px"
  section: "56px"
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline}"
    height: "64px"
  hotspot-pin:
    backgroundColor: "{colors.primary}"
    hoverBackgroundColor: "{colors.primary-hover}"
    ringColor: "rgba(255, 255, 255, 0.92)"
    size: "28px"
    rounded: "{rounded.pill}"
  filter-chip:
    backgroundColor: "{colors.surface-warm}"
    activeBackgroundColor: "{colors.primary-tint}"
    activeTextColor: "{colors.primary-aa}"
    activeBorderColor: "{colors.primary}"
    rounded: "{rounded.pill}"
    height: "40px"
  photo-card:
    backgroundColor: "{colors.canvas}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.md}"
  popover-card:
    backgroundColor: "{colors.canvas}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.lg}"
    shadow: "0 10px 28px rgba(47, 52, 56, 0.14)"
---

# 공간 사진 속 상품 태그 핀 — 오늘의집 (Ohouse) (`kr-hlth-ohou`)

- **기준 브랜드:** 오늘의집 (Ohouse) · `https://ohou.se` `[실측: HTTP 403]` · `[웹조사 기반]`
- **문서 성격:** `ohou.se` 라이브 응답 텔레메트리 검증 결과(HTTP 403)와 공개 웹 브랜드 자산·UI 리서치(`[웹조사 기반]`)를 결합한 디자인 시스템 명세
- **참고 범위:** `2026-12` 기준 실측 프로브(`http_status: 403`, `html_bytes: 353`) 확인 후 오늘의집 공식 웹 인터페이스 토큰으로 보강 `[웹조사 기반]`

---

## 1. Overview (개요 및 브랜드 정체성)

오늘의집(Ohouse)은 주거 공간 사진 탐색(커뮤니티·집들이)과 가구·소품 구매(스토어), 인테리어 시공을 하나의 플로우로 연결한 국내 대표 라이프스타일 플랫폼이다 `[웹조사 기반]`.

시각 언어의 핵심은 **"사진이 주인공이고 UI는 투명하게 뒤로 물러나는 절제된 캔버스"**다. 순백(`#FFFFFF`) 바탕과 옅은 `#EAEDEF` 헤어라인 구분선, 차분한 슬레이트 차콜(`#2F3438`) 타이포그래피가 자연광 인테리어 사진의 우드·패브릭 색감을 왜곡하지 않도록 받쳐주며, 그 위에서 시그니처 **스카이 시안(`#35C5F0`)** 이 `+` 상품 태그 핀과 활성 탭, 브랜드 포인트로 작동한다 `[웹조사 기반]`.

- **디자인 철학:** "남의 집 자연광 사진 속 가구를 `+` 핀 하나로 즉시 내 장바구니로 연결하는 커뮤니티 커머스"
- **핵심 시각 토큰:** `#35C5F0` 스카이 시안, `#26AEE0` 호버 시안, `#FFFFFF` 캔버스, `#2F3438` 슬레이트 잉크, `#EAEDEF` 소프트 디바이더, `Pretendard`, 4열 사진 그리드 `[웹조사 기반]`
- **브랜드 표기 원칙:** 라이브 프리뷰 헤더, 타이틀, 내비게이션 전반에 **오늘의집 (Ohouse)** 실명을 직접 표기한다.

---

## 2. Colors (컬러 시스템 및 대비 규칙)

### 2.1 브랜드 및 UI 컬러 팔레트 (`[웹조사 기반]`)

| 역할 | 토큰명 | Hex | 근거 | 용도 |
|---|---|---|---|---|
| 스카이 시안 (Primary) | `{colors.primary}` | `#35C5F0` | `[웹조사 기반]` | 브랜드 로고 포인트, `+` 핫스팟 핀, 활성 언더라인 |
| 시안 호버 | `{colors.primary-hover}` | `#26AEE0` | `[웹조사 기반]` | 핀 호버, 브랜드 배지 강조 |
| AA 보정 딥 스카이 | `{colors.primary-aa}` | `#0277BD` | 접근성 보정 | `#FFFFFF` 흰 텍스트 CTA·텍스트 링크(대비 `4.80:1`) |
| 스카이 틴트 | `{colors.primary-tint}` | `#EFFBFF` | `[웹조사 기반]` | 선택된 평수/스타일 필터 칩 배경, 핀 선택 하이라이트 |
| 순백 캔버스 | `{colors.canvas}` | `#FFFFFF` | `[웹조사 기반]` | 전역 페이지 바탕, 상품 팝오버 카드 |
| 쿨 커뮤니티 서피스 | `{colors.surface-warm}` | `#F7F8FA` | `[웹조사 기반]` | 필터 바 배경, 에디토리얼 메타 스트립 |
| 소프트 디바이더 | `{colors.hairline}` | `#EAEDEF` | `[웹조사 기반]` | 1px 헤더 하단선, 그리드 카드 경계선 |
| 슬레이트 잉크 | `{colors.ink}` | `#2F3438` | `[웹조사 기반]` | 제목, 상품명, 가격 수치, 활성 내비게이션 |
| 보조 본문 | `{colors.muted}` | `#656E75` | `[웹조사 기반]` | 작성자 핸들, 평수·주거형태 메타데이터 |
| 캡션 그레이 | `{colors.caption}` | `#828C94` | `[웹조사 기반]` | 스크랩 수, 조회수, 리뷰 카운트 보조 표기 |
| 특가 코럴 | `{colors.deal-coral}` | `#F77D60` | `[웹조사 기반]` | 오늘의딜 할인율 배지(텍스트용 `#B83B1D` 분리) |

### 2.2 명암비 및 색채 안전 규칙
- **`#35C5F0` 스카이 시안 사용 경계:** `#35C5F0` 위에 `#FFFFFF` 작은 본문 글씨를 얹으면 명암비가 `2.05:1` 수준으로 떨어져 WCAG AA(`4.5:1`)를 충족하지 못한다. 따라서 `#35C5F0`은 **흰 `+` 아이콘(두께 `2px` 이상 그래픽 마크), 1px~2px 보더, 다크 잉크(`#0C2D38`) 배지**에만 사용하고, 흰 텍스트가 들어가는 버튼·텍스트 링크·활성 칩 글씨는 **`#0277BD` (`{colors.primary-aa}`)** 로 보정해 `4.80:1` 이상을 확보한다.
- **사진 왜곡 방지 원칙:** 베이지·핑크 등 채도 있는 배경을 쓰지 않고 `#FFFFFF` + `#F7F8FA` 무채색 캔버스를 유지해야 원목 가구와 패브릭 색감이 정확히 전달된다.

---

## 3. Typography (타이포그래피 스케일 및 계층)

오늘의집 웹·앱 표준 서체인 **`Pretendard`**를 중심으로 한국어 주거·가구 정보의 가독성을 극대화한다 `[웹조사 기반]`.

### 3.1 타이포그래피 스케일 (`[웹조사 기반]`)

| 토큰 | 크기 | 굵기 | 행간 | 자간 | 사용처 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | `32px` | `700` | `1.28` | `-0.025em` | 집들이 커버 타이틀, 주간 베스트 공간 헤드라인 |
| `{typography.heading-lg}` | `24px` | `700` | `1.32` | `-0.02em` | 섹션 헤더(`오늘의 집들이`, `공간 태그 쇼핑`) |
| `{typography.heading-md}` | `18px` | `700` | `1.38` | `-0.015em` | 공간 상세 모달, 선택 상품 팝오버 타이틀 |
| `{typography.body-lg}` | `16px` | `500~600` | `1.50` | `-0.01em` | 집들이 에디토리얼 리드 카피, 상품 가격 |
| `{typography.body-md}` | `15px` | `400~600` | `1.55` | `0` | 글로벌 내비게이션, 필터 탭, 본문 설명 |
| `{typography.body-sm}` | `13px` | `400~500` | `1.45` | `0` | 평수/예산 태그, 사용자 닉네임, 스크랩 수 |
| `{typography.caption-xs}` | `12px` | `500` | `1.35` | `0` | 가구 치수(`W 2100 × D 920 mm`), 배송 안내 |

### 3.2 수치·한국어 조판 규칙
- 모든 평수(`32평`), 가구 치수(`mm`), 가격(`890,000원`), 할인율(`28%`), 스크랩(`14,280`) 수치는 `font-variant-numeric: tabular-nums`로 정렬한다.
- 한국어 제목과 설명 문장은 `word-break: keep-all`을 적용해 조사 단절을 방지한다.

---

## 4. Layout & Spacing (레이아웃 그리드 및 여백 시스템)

- **최대 컨테이너 폭:** `1256px` ~ `1320px` 중앙 정렬(데스크톱 좌우 `24px` 패딩, 모바일 `16px`).
- **3단 콘텐츠-커머스 구조:**
  1. **글로벌 상단 헤더 (`64px`):** `오늘의집` 로고 + `커뮤니티 | 쇼핑 | 인테리어/생활` 1차 채널 + 통합 검색바 + `글쓰기` 스카이 시안 CTA.
  2. **인터랙티브 공간 핀 히어로 (`7:5` 비대칭):** 좌측은 대형 자연광 거실 사진 위에 clickable `+` 핫스팟 핀 3개를 배치하고, 핀 클릭 시 우측 또는 인라인 팝오버 카드가 즉시 해당 가구 썸네일·가격·치수·`장바구니 담기`를 노출한다.
  3. **평수·스타일 필터 + 4열 공간 영감 그리드:** `전체`, `30평대 모던`, `15평 원룸`, `내추럴 우드` 필터 칩을 누르면 아래 **4열 사진 카드 그리드**(`grid-template-columns: repeat(4, 1fr)`, 모바일 2열/1열)가 실시간 필터링된다 `[웹조사 기반]`.

---

## 5. Elevation & Shapes (입체감, 테두리 및 곡률 문법)

- **카드 반경:** 사진 카드 `8px` (`{rounded.md}`), 필터 칩 및 `+` 핀 `9999px` (`{rounded.pill}`), 플로팅 상품 팝오버 `12px` (`{rounded.lg}`) `[웹조사 기반]`.
- **구분선 중심의 저부하 계층:** 카드에는 무거운 드롭 섀도우를 주지 않고 `#EAEDEF` `1px` 테두리와 `#F7F8FA` 서피스 명도 차이로 구획한다. 단, **사진 위를 떠다니는 상품 태그 팝오버**에만 예외적으로 `0 10px 28px rgba(47, 52, 56, 0.14)` 섀도우를 허용해 사진과의 전경·배경 분리를 명확히 한다.

---

## 6. Components (핵심 컴포넌트 스펙)

1. **공간 사진 `+` 핫스팟 핀 (`hotspot-pin`)**
   - 직경 `28px` 원형 버튼, `#35C5F0` 바탕 + `#FFFFFF` `2px` 링 보더 + 중앙 `+` 아이콘.
   - 활성/선택 상태(`aria-pressed="true"`)에서는 `#26AEE0` 배경 + 펄스 링 대신 차분한 외곽 포커스 링(`0 0 0 4px rgba(53, 197, 240, 0.28)`)을 표시하며, 연결된 가구 상세 패널(브랜드, 제품명, 가격, 소재/치수, 스크랩/장바구니)을 동기화한다.
2. **평수·스타일 필터 바 (`filter-chip`)**
   - `height: 40px`~`44px` 터치 영역, `#F7F8FA` 기본 배경 + `#EAEDEF` 보더. 활성 시 `#EFFBFF` 배경 + `#35C5F0` 보더 + `#0277BD` 볼드 텍스트로 전환된다.
3. **4열 공간 영감 카드 (`photo-card`)**
   - `4:3` 또는 `1:1` 사진 썸네일(`border-radius: 8px`, `overflow: hidden`) 좌측 하단에 평수·주거형태 반투명 배지(`32평 · 아파트`), 우측 하단에 북마크 토글 버튼을 둔다. 하단에는 제목 2줄 말줄임, 작성자 핸들, 태그된 상품 수(`태그 상품 6개`)를 간결히 배치한다.

---

## 7. Interactive & Motion (인터랙션, 상태 변화 및 모션)

- **클릭 가능한 사진 내 상품 핀:** 거실 사진의 부클레 소파(`pin-sofa`), 오크 사이드보드(`pin-shelf`), 한지 펜던트 조명(`pin-lamp`) 핀을 클릭하면 우측 인스펙터 카드와 사진 내 미니 툴팁이 즉시 전환된다.
- **평수·스타일 필터링:** `전체`, `30평대 모던`, `15평 원룸`, `내추럴 우드` 칩 선택 시 4열 영감 그리드의 카드 노출과 매칭 건수 카운터가 즉시 업데이트된다.
- **북마크 & 장바구니 카운터:** 각 공간 카드의 스크랩 버튼과 핀 상세의 담기 버튼이 실시간으로 상태를 토글한다.
- **모션 제어:** `180ms cubic-bezier(0.2, 0.8, 0.2, 1)` 호버·팝오버 전환, `prefers-reduced-motion: reduce` 대응.

---

## 8. Responsive Behavior (반응형 브레이크포인트 및 터치 타겟)

| 브레이크포인트 | 너비 구간 | 레이아웃 변환 |
|---|---|---|
| Mobile | `< 640px` (`390px` 기준) | 4열 사진 그리드 → `1열` 또는 `2열` 전환, 히어로 사진 + 선택 상품 패널 수직 스택, 필터 칩 가로 스크롤/래핑, 모든 터치 타겟 `>= 44px` |
| Tablet | `640px ~ 1023px` | 4열 사진 그리드 → `2열` 전환, 히어로 `1:1` 배치 |
| Desktop | `1024px ~ 1440px` (`1440px` 기준) | `1280px` 컨테이너, 히어로 `7:5` 비대칭 + `4열` 공간 영감 그리드 |

---

## 9. Do's, Don'ts & Known Gaps (실무 적용 원칙 및 실측 공백)

### Do
- `#FFFFFF` 순백 캔버스와 `#EAEDEF` 소프트 디바이더를 유지해 원목·패브릭 인테리어 사진의 색 재현력을 최우선으로 보장한다 `[웹조사 기반]`.
- `#35C5F0` 스카이 시안은 핀·활성 보더·그래픽 악센트에 쓰고, 흰 텍스트 버튼에는 AA 보정 `#0277BD`를 사용해 가독성을 확보한다.
- 사진 위 `+` 핀은 시선을 가리지 않도록 한 프레임에 `2~4개`로 제한하고, 클릭 시에만 상세 스펙 카드를 노출한다.

### Don't
- `#35C5F0` 배경 위에 흰색 `12px` 텍스트를 직접 얹어 저대비 경고를 유발하지 않는다.
- 사진 카드 아래에 장문의 스펙 테이블을 나열해 커뮤니티 탐색 리듬을 무겁게 만들지 않는다.

### Known Gaps (`[실측]` 한계)
- **오리진 HTTP 403 차단 (`[실측]`):** `https://ohou.se` 대상 자동 프로브 결과 `http_status: 403`, `html_bytes: 353`으로 정적 CSS/DOM 텔레메트리가 차단되었다 `[실측]`.
- **보강 출처:** 본 명세서의 `#35C5F0` / `#26AEE0` / `#2F3438` / `#EAEDEF` 컬러, `Pretendard`, 4열 그리드 및 `+` 핀 인터랙션은 공개 웹 디자인 시스템 리서치(`[웹조사 기반]`)를 통해 보강하였으며, 프리뷰 내 수치·상품 가격·평수 정보는 `예시 데이터 (Sample dataset)`로 표기한다.
