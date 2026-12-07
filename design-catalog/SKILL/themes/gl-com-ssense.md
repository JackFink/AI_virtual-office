---
id: gl-com-ssense
name: 아방가르드 스위스 패션 그리드 (SSENSE 벤치마크)
catalog_track: "benchmark"
region: "global"
page_type: "brand-app"
industry_group: "commerce"
benchmark_brand: "SSENSE"
benchmark_platform: "글로벌 웹·앱 · 하이패션 편집샵"
benchmark_rank_note: "SSENSE 공식 웹·앱 대표 UX 레퍼런스 (실측 텔레메트리 기반)"
domains:
  - 커머스·리테일
  - 하이패션·부티크
  - 스위스 그리드
tags:
  - design-theme
  - theme/gl-com-ssense
  - region/global
  - type/brand-app
  - industry/commerce
default_mode: light
custom_preview: true
tagline: '순백(#FFFFFF) 브루탈리스트 캔버스, #B6B6B6/#E8E8E8 1px 헤어라인, Favorit SSENSE 소형 타이포(11px–13px)와 0px 스튜디오 컷아웃, #FF2B00 세일 시그널을 결합한 글로벌 하이패션·문화 평론 편집샵 시스템'
font_display: "\"Inter\", \"Helvetica Neue\", \"Pretendard\", sans-serif"
font_body: "\"Inter\", \"Helvetica Neue\", \"Pretendard\", sans-serif"
radius_card: 0px
radius_btn: 0px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F9F9F9"
light_text_main: "#0A0A0A"
light_text_muted: "#595959"
light_border: "#E8E8E8"
light_primary: "#0A0A0A"
dark_bg_base: "#0B0B0B"
dark_bg_subtle: "#161616"
dark_text_main: "#F5F5F5"
dark_text_muted: "#A8A8A8"
dark_border: "#2A2A2A"
dark_primary: "#F5F5F5"
colors:
  canvas: "#FFFFFF"
  surface-studio: "#F4F4F4"
  surface-subtle: "#F9F9F9"
  surface-muted: "#F2F2F2"
  ink: "#0A0A0A"
  ink-muted: "#595959"
  ink-silver: "#979797"
  hairline: "#E8E8E8"
  hairline-strong: "#B6B6B6"
  hairline-border: "#D0D0D0"
  sale-signal: "#FF2B00"
  sale-deep: "#A30001"
  on-ink: "#FFFFFF"
typography:
  editorial-display:
    fontFamily: "Favorit SSENSE Regular, Inter, Helvetica Neue, sans-serif"
    fontSize: 70px
    fontWeight: 400
    lineHeight: 1.02
    letterSpacing: -0.025em
  editorial-headline:
    fontFamily: "Favorit SSENSE Inter, Inter, Helvetica Neue, sans-serif"
    fontSize: 40px
    fontWeight: 400
    lineHeight: 1.12
    letterSpacing: -0.015em
  section-title:
    fontFamily: "Favorit SSENSE Inter, Inter, Helvetica Neue, sans-serif"
    fontSize: 22px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: -0.01em
  body-editorial:
    fontFamily: "Favorit SSENSE Inter, Inter, Pretendard, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  catalog-designer:
    fontFamily: "Favorit SSENSE Inter, Inter, sans-serif"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: 0.05em
    textTransform: uppercase
  catalog-meta:
    fontFamily: "Favorit SSENSE Inter, Inter, Pretendard, sans-serif"
    fontSize: 11px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0.01em
  nav-utility:
    fontFamily: "Favorit SSENSE Inter, Inter, sans-serif"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: 0.04em
    textTransform: uppercase
  price-tabular:
    fontFamily: "Favorit SSENSE Inter, JetBrains Mono, monospace"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    fontVariantNumeric: tabular-nums
rounded:
  none: 0px
  chip-sm: 4px
  badge-md: 12px
  pill-dialog: 14px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 40px
  section: 64px
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline}"
    height: 52px
    rounded: "{rounded.none}"
  catalog-card:
    backgroundColor: "{colors.canvas}"
    imageBackground: "{colors.surface-studio}"
    rounded: "{rounded.none}"
    padding: 0px
  button-brutalist:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-ink}"
    rounded: "{rounded.none}"
    height: 44px
    padding: "0 20px"
  button-outline:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    border: "1px solid {colors.hairline-strong}"
    rounded: "{rounded.none}"
    height: 44px
  sale-badge:
    backgroundColor: "{colors.sale-deep}"
    textColor: "{colors.on-ink}"
    accentMarker: "{colors.sale-signal}"
    rounded: "{rounded.none}"
  filter-input:
    backgroundColor: "{colors.canvas}"
    border: "1px solid {colors.hairline-strong}"
    rounded: "{rounded.none}"
    height: 44px
---

# 아방가르드 스위스 패션 그리드 — SSENSE Design System (`gl-com-ssense`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P11 (Swiss Brutalist Fashion Grid)`
- **라이브 텔레메트리 출처:** `https://www.ssense.com/en-kr` (`HTTP 200`, `html_bytes: 340,762`, CSS 2블록, 변수 1개, hex 10종 `[실측]`).
- **시안 내 브랜드 맥락:** `SSENSE 대한민국 (Sample dataset)` — 하이패션 커머스 그리드와 아방가르드 문화 평론(Editorial)이 동등한 비중으로 공존하는 스위스 그리드 인터페이스입니다.

---

## 1. Overview (Visual Theme & Atmosphere)

SSENSE의 디지털 공간은 "화이트 큐브 현대미술관과 스위스 인쇄 카탈로그의 냉정한 결합"입니다. `live_site_telemetry.json` `[실측]` 결과에 따르면 `border-radius: 0`이 전체 스타일 선언 중 압도적 다수(28회 빈도 1위)를 차지하며, 순백 캔버스(`#FFFFFF`) 위에 중성 그레이 헤어라인(`#B6B6B6` 14회, `#E8E8E8` 2회)과 스튜디오 배경(`#F4F4F4` / `#F9F9F9`)만으로 공간을 분할합니다.

화려한 드롭 섀도우나 마케팅 배너는 존재하지 않습니다. 대신 **에디토리얼 평론과 상품 카탈로그가 동일한 1px 격자 위에서 교차**합니다. 상단에는 `Menswear | Womenswear | Everything else | sale` (`[실측]` 내비게이션 항목)이 극도로 절제된 `11px` 대문자 산세리프로 고정되며, 화면 전체에서 유일하게 강렬한 원색을 띠는 요소는 세일 시그널인 `#FF2B00` (`[실측]` 4회)과 딥 레드 `#A30001` (`[실측]` 1회)뿐입니다.

**핵심 디자인 원칙:**
- **0px 브루탈리스트 엣지:** 룩북 프레임, 상품 컷아웃 타일, 버튼, 필터 박스 모두 직각(`0px`)으로 재단되어 그래픽 포스터 같은 긴장감을 유지합니다 `[실측]`.
- **극단적 스케일 대비:** 에디토리얼 헤드라인(`4.375rem` / `70px`, `2.5rem` / `40px`)과 카탈로그 메타데이터(`11px` / `13px`) 사이의 거대한 크기 격차가 시각적 리듬을 만듭니다 `[실측]`.
- **무채색 통제와 단일 레드 시그널:** 배경·보더·본문을 `#FFFFFF`~`#B6B6B6`~`#0A0A0A` 무채색으로 억제해 디자이너 의류의 색채와 실루엣이 100% 주인공이 되게 합니다 `[실측]`.
- **편집과 커머스의 등가성:** 비대칭 2단 문화 평론 피처가 4열 하이패션 카탈로그 그리드 위에 당당히 자리 잡아 브랜드의 문화적 큐레이션 권위를 구축합니다.

---

## 2. Colors (Color Palette & Roles)

> **실측 근거:** `ssense` (`https://www.ssense.com/en-kr`, `HTTP 200`) CSS 번들에서 추출한 10종 hex 실측 데이터 기반.

### Canvas & Studio Surfaces
| Token | Hex | Telemetry Count | Role |
|---|---|---|---|
| `{colors.canvas}` | `#FFFFFF` | 기본 캔버스 `[실측]` | 전체 페이지 배경, 상단 내비게이션, 에디토리얼 여백 |
| `{colors.surface-subtle}` | `#F9F9F9` | 3회 `[실측]` | 필터 스트립 및 보조 정보 블록 바탕 |
| `{colors.surface-studio}` | `#F4F4F4` | 1회 `[실측]` | 스튜디오 의류·풋웨어 컷아웃 타일 배경 |
| `{colors.surface-muted}` | `#F2F2F2` | 3회 `[실측]` | 호버 상태, 비활성 칩, 사이드바 패널 |

### Ink & Hairline Hierarchy
- **Brutalist Ink** (`{colors.ink}` — `#0A0A0A`): 주 헤드라인, 디자이너명, 가격, 솔리드 CTA 버튼 (`#FFFFFF` 대비 `19.80:1` AAA).
- **Muted Gray** (`{colors.ink-muted}` — `#595959`): 에디토리얼 요약, 상품 상세 카테고리 설명 (`#FFFFFF` 대비 `7.00:1` AAA).
- **Silver Meta** (`{colors.ink-silver}` — `#979797`, 6회 `[실측]`): 취소선 원가, 비활성 카운터(고대비 요구 본문 외 보조 표시 한정).
- **Hairline Strong** (`{colors.hairline-strong}` — `#B6B6B6`, 14회 `[실측]`): 입력 필드 외곽선, 아웃라인 버튼, 굵은 그리드 구분선.
- **Hairline Soft** (`{colors.hairline}` — `#E8E8E8`, 2회 `[실측]`) & **Border Gray** (`#D0D0D0`, 1회 `[실측]`): 상단 헤더 하단 보더, 4열 카탈로그 셀 경계선.

### Semantic Sale Signal
- **SSENSE Sale Red** (`{colors.sale-signal}` — `#FF2B00`, 4회 `[실측]`): 세일 네비게이션 인디케이터 도트, 대형 할인율 강조, 장바구니 세일 하이라이트.
- **Sale Deep Crimson** (`{colors.sale-deep}` — `#A30001`, 1회 `[실측]`): 소형 `11px` 세일 텍스트 및 솔리드 세일 배지 배경(`#FFFFFF` 대비 `8.21:1` AAA — 소형 텍스트 가독성 보장).
- **Dark Mode (`[data-mode="dark"]`)**: 바탕 `#0B0B0B`, 스튜디오 타일 `#161616`, 텍스트 `#F5F5F5` (`18.86:1`), 보더 `#2A2A2A`, 세일 텍스트 `#FF6B4A` (`#0B0B0B` 대비 `6.45:1`).

---

## 3. Typography (Font Family, Hierarchy & Principles)

### Font Family (`[실측]`)
`live_site_telemetry.json`에서 실측된 전용 서체 스택은 **`"Favorit SSENSE Inter"`** (166회), **`"Favorit SSENSE Regular"`** (3회)이며, 다국어 환경에서는 `"Apple SD Gothic Neo"`, `"Malgun Gothic"`, `"Noto Sans KR"`, `"Helvetica Neue"`로 폴백합니다. 오픈소스 프리뷰 환경에서는 기하학적·네오 그로테스크 비례가 유사한 **Inter** + **Pretendard** + **JetBrains Mono**를 대체 스택으로 사용합니다.

### Hierarchy Table (`[실측]` font_sizes 반영)
| Token | Font Size | Telemetry Source | Weight | Line Height | Use |
|---|---|---|---|---|---|
| `{typography.editorial-display}` | `70px` (`4.375rem`) | 13회 `[실측]` | 400 | `1.02` | 비대칭 에디토리얼 커버 헤드라인 |
| `{typography.editorial-headline}` | `40px` (`2.5rem`) | 21회 `[실측]` | 400 | `1.12` | 문화 평론 피처 아티클 제목 |
| `{typography.section-title}` | `22px` (`1.4rem`) | 25회 `[실측]` | 400 | `1.25` | 룩북·카탈로그 섹션 헤더 |
| `{typography.body-editorial}` | `15px` (`.9375rem`) | 25회 `[실측]` | 400 | `1.55` | 에디토리얼 리드 문단, 평론 발췌 |
| `{typography.nav-utility}` | `11px` | 26회 `[실측]` | 500 | `1.30` | 상단 글로벌 내비게이션 (`Menswear`, `Womenswear`) |
| `{typography.catalog-designer}` | `11px` | 26회 `[실측]` | 600 | `1.35` | 카탈로그 카드 디자이너 브랜드명 (Uppercase) |
| `{typography.catalog-meta}` | `13px` / `11px` | 12회 / 26회 `[실측]` | 400 | `1.45` | 아이템 명칭, 통화 가격, 필터 칩 |
| `{typography.price-tabular}` | `12px` | `tabular-nums` | 400 | `1.40` | `₩` / `$` 통화 환산 가격, 장바구니 수량 |

### Typographic Principles
- **Micro-Typographic Precision:** `11px`와 `13px` 소형 산세리프가 상품 카드와 내비게이션 전체를 통제하여 수백 개 디자이너 브랜드를 한 화면에 정갈하게 정렬합니다 `[실측]`.
- **Uppercase vs Sentence Case:** 카테고리 및 디자이너 레이블은 `uppercase`와 미세한 자간(`0.04em~0.05em`)으로 표기하고, 문화 평론 제목과 상품명은 자연스러운 Sentence Case로 대조합니다.

---

## 4. Layout (Spacing System, Grid & Whitespace Philosophy)

### Spacing System
- **Base Unit:** `4px` / `8px` (`4px`, `8px`, `12px`, `16px`, `24px`, `40px`, `64px`).
- **Dense Gutter Control:** 4열 카탈로그 그리드의 셀 간격은 `1px` 헤어라인 경계 또는 `16px` 균일 여백으로 유지하여 스튜디오 실루엣이 끊김 없이 연속되게 합니다.

### Grid & Container
- **Max Width:** `1440px` 풀-와이드 스위스 그리드(데스크톱 좌우 패딩 `24px~32px`, 모바일 `16px`).
- **Asymmetric Editorial Feature:** 상단 커버는 `7 : 5` 비대칭 비율로 좌측에 대형 룩북 화보(`gen-fashion-lookbook.jpg`)와 70px 선언문을, 우측에 문화 평론 에세이 카드(`neo-zine-desk.jpg`)와 아카이브 색인을 배치합니다.
- **4-Column Catalog Grid:** `repeat(4, minmax(0, 1fr))` 구조(태블릿 2열, 모바일 1~2열). 각 셀은 동일한 이미지 종횡비(`3:4`)와 하단 3행 메타데이터(디자이너명 / 아이템명 / 가격)로 정렬됩니다.

### Whitespace Philosophy
SSENSE의 여백은 장식적 여유가 아니라 **스위스 그리드의 여백(Negative Space)**입니다. 상단 내비게이션(`52px`)과 에디토리얼 헤드라인 주변의 순백 공백이 고밀도 4열 상품 목록의 시각적 피로를 중화합니다.

---

## 5. Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| 0 — White Void | `#FFFFFF` 배경, 그림자 없음 | 전체 캔버스 및 에디토리얼 영역 `[실측]` |
| 1 — Studio Matte | `#F4F4F4` / `#F9F9F9` 면 분리 | 스튜디오 상품 컷아웃 배경, 툴바 영역 `[실측]` |
| 2 — Hairline Grid | `1px solid #E8E8E8` / `#B6B6B6` | 헤더 바닥선, 4열 카탈로그 분할선, 필터 컨트롤 `[실측]` |
| 3 — Brutalist Solid | `#0A0A0A` 또는 `#A30001` 솔리드 채움 | 활성 필터, `Add to Bag`, `Sale` 배지 |

> SSENSE는 어떠한 카드나 모달에도 드롭 섀도우를 두지 않으며, `1px` 회색선과 컷아웃 배경색(`#F4F4F4`)만으로 깊이를 표현합니다 `[실측]`.

---

## 6. Shapes & Photography Geometry

### Border Radius Scale (`[실측]` border_radii 반영)
| Token | Value | Telemetry Count | Use |
|---|---|---|---|
| `{rounded.none}` | `0px` | 28회 `[실측]` | 카드, 버튼, 입력창, 화보 프레임, 세일 배지 등 시스템 전체의 지배적 모서리 |
| `{rounded.chip-sm}` | `4px` | 1회 `[실측]` | 특수 유틸리티 토글(필요 시 한정) |
| `{rounded.pill-dialog}` | `14px` | 2회 `[실측]` | 시스템 알림 토스트/플로팅 모달 보조 예외 |

### Photography & Art Direction
- **Editorial Lookbook:** 정면/측면 포즈의 아방가르드 테일러링 화보. AI 생성 이미지를 사용할 경우 반드시 `AI 생성 이미지`를 `alt`와 캡션에 명시합니다.
- **Studio Cutout Grid:** 3:4 세로 비율의 깔끔한 `#F4F4F4` 스튜디오 컷아웃. 상품 좌상단 또는 가격 우측에 소형 `Sale` 마크(`#A30001` / `#FF2B00`)를 배치합니다.

---

## 7. Components

### Global Navigation (`top-nav`)
- **Left Cluster (`[실측]`):** `Menswear` · `Womenswear` · `Everything else` · `Sale` (클릭 시 카탈로그 필터와 연동).
- **Center Wordmark:** `SSENSE` (자간 `0.16em`, 대문자, 정적 무게감).
- **Right Cluster (`[실측]`):** 통화 토글(`KRW ₩` / `USD $`), `Wishlist (n)`, `Bag (n)`.

### Currency & Designer Filter Bar
- 디자이너/카테고리 필터(`All`, `Outerwear`, `Tailoring`, `Footwear`, `Objects`, `Sale`) + 실시간 검색 인풋(`1px solid #B6B6B6`, `0px` 모서리, `44px` 높이) + 통화 실시간 전환기(`KRW ₩` ↔ `USD $`, `tabular-nums` 적용).

### Catalog Product Tile (`catalog-card`)
- `3:4` 스튜디오 이미지 영역 + 하단 `12px` 여백 위 3행 구성:
  1. 디자이너명 (`11px` uppercase bold) + 세일 배지(`-30%` `#A30001`)
  2. 제품명 (`13px` regular)
  3. 가격(`tabular-nums`, 세일 시 원가 취소선 `#979797` + 할인가 `#A30001`)
- 하단에 `0px` 헤어라인 `Wishlist` 토글 및 `Add to Bag` 액션 버튼 제공.

---

## 8. Do's and Don'ts

### Do
- `[실측]` 데이터에 따라 모든 주요 컨테이너와 버튼에 `border-radius: 0px`를 일관 적용하십시오.
- `#B6B6B6`과 `#E8E8E8` `1px` 헤어라인으로 에디토리얼과 카탈로그의 스위스 격자를 명확히 구획하십시오 `[실측]`.
- `#FF2B00` 세일 컬러는 오직 `Sale` 내비게이션과 할인 가격 신호에만 사용하십시오(소형 텍스트 가독성을 위해 `#A30001`과 병용) `[실측]`.
- 통화 금액(`₩840,000`, `$620`)과 장바구니 수량에는 반드시 `tabular-nums`를 적용하십시오.

### Don't
- 파스텔 그라데이션, 둥근 필 버튼(`9999px`), 부드러운 카드 그림자를 추가하지 마십시오 — SSENSE의 브루탈리스트 정체성이 훼손됩니다.
- 소형 메타 텍스트(`11px`)에 저대비 은회색(`#979797`)을 본문으로 남용하지 마십시오(본문/보조 설명은 `#595959` 이상 유지).
- 에디토리얼 화보 위에 불투명한 쇼핑몰 팝업이나 뱃지를 덕지덕지 덮지 마십시오.

---

## 9. Responsive Behavior, Iteration Guide & Known Gaps

### Breakpoints & Collapsing Strategy
| Breakpoint | Width | Key Behavior |
|---|---|---|
| Desktop | `>= 1200px` | 4열 스튜디오 카탈로그 그리드, 7:5 비대칭 에디토리얼 커버 `[실측]` |
| Tablet | `768px – 1199px` | 2열 카탈로그 그리드, 1열 에디토리얼 커버 전환 |
| Mobile | `<= 767px` (`390px` 검증) | 2열 또는 1열 상품 타일, 햄버거 메뉴 드로어, 모든 버튼 `>= 44px` 터치 영역 보장 |

### Iteration Guide
1. 새로운 디자이너 캡슐을 추가할 때 카탈로그 카드 내부에 설명 문단을 늘리지 말고 `디자이너명 / 아이템명 / 가격` 3행 구조를 엄수하십시오.
2. 다크 모드(`#0B0B0B`)에서는 스튜디오 배경을 `#161616`으로, 헤어라인을 `#2A2A2A`로 전환하여 야간 브라우징 시 눈부심을 방지하십시오.
3. 모든 금액/수량 상태 변경은 `tabular-nums`로 폭 흔들림(layout shift) 없이 렌더링하십시오.

### Known Gaps
- `live_site_telemetry.json` 수집 시 CSS 변수는 `--font-family-regular: lang(ja)` 1건만 노출되었고, 다수의 스타일이 번들 클래스로 컴파일되어 있어 상세 상태 토큰(`hover`/`disabled`)은 `[실측]` hex 10종과 `border-radii` 분포를 기준으로 보완하였습니다.
- 전용 상용 폰트 `Favorit SSENSE Inter` / `Favorit SSENSE Regular`는 라이선스 제한으로 인해 웹 프리뷰에서 `Inter` + `Pretendard` 스택으로 대체 렌더링합니다.
