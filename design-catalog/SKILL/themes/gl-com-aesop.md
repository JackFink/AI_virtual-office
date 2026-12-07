---
id: gl-com-aesop
name: 아포테케리 보태니컬 리테일 (Aesop 벤치마크)
catalog_track: "benchmark"
region: "global"
page_type: "brand-app"
industry_group: "commerce"
benchmark_brand: "Aesop"
benchmark_platform: "글로벌 웹 · 보태니컬 럭셔리 리테일"
benchmark_rank_note: "Aesop 공식 웹·앱 대표 UX 레퍼런스 (HTTP 404 웹조사 보완)"
domains:
  - 커머스·리테일
  - 보태니컬 스킨케어
  - 아포테케리 럭셔리
tags:
  - design-theme
  - theme/gl-com-aesop
  - region/global
  - type/brand-app
  - industry/commerce
default_mode: light
custom_preview: true
tagline: 'Apothecary Cream Paper(#FFFEF2)와 Warm Parchment(#F6F5E8) 바탕 위에 #333333 차콜 잉크(순흑 #000 배제), Zapf Humanist 세리프와 Suisse Int''l 네오 그로테스크, 0px 샤프 헤어라인을 얹은 보태니컬 리테일 디자인 시스템'
font_display: "\"Cormorant Garamond\", \"Noto Serif KR\", Georgia, serif"
font_body: "\"Inter\", \"Pretendard\", -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 0px
radius_btn: 0px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFEF2"
light_bg_subtle: "#F6F5E8"
light_text_main: "#333333"
light_text_muted: "#666666"
light_border: "#D6D2C4"
light_primary: "#333333"
dark_bg_base: "#1B1A17"
dark_bg_subtle: "#25231F"
dark_text_main: "#F6F5E8"
dark_text_muted: "#B4B0A4"
dark_border: "#3D3A32"
dark_primary: "#F6F5E8"
colors:
  canvas: "#FFFEF2"
  surface-parchment: "#F6F5E8"
  surface-linen: "#EBEADE"
  surface-dark: "#252525"
  ink: "#333333"
  ink-muted: "#666666"
  ink-subtle: "#8C897E"
  on-dark: "#FFFEF2"
  hairline: "#D6D2C4"
  hairline-strong: "#333333"
  amber-apothecary: "#7A542E"
  botanical-olive: "#4E5B47"
  semantic-error: "#9E3B33"
typography:
  display-editorial:
    fontFamily: "Zapf Humanist 601, Cormorant Garamond, Georgia, serif"
    fontSize: 44px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: -0.015em
  heading-lg:
    fontFamily: "Zapf Humanist 601, Cormorant Garamond, Georgia, serif"
    fontSize: 30px
    fontWeight: 400
    lineHeight: 1.28
    letterSpacing: -0.01em
  heading-md:
    fontFamily: "Suisse Int'l, Inter, Pretendard, sans-serif"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "Suisse Int'l, Inter, Pretendard, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.7
    letterSpacing: 0
  body-sm:
    fontFamily: "Suisse Int'l, Inter, Pretendard, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
  nav-link:
    fontFamily: "Suisse Int'l, Inter, Pretendard, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.01em
  caption-label:
    fontFamily: "Suisse Int'l, Inter, Pretendard, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.45
    letterSpacing: 0.04em
  tabular-spec:
    fontFamily: "Suisse Int'l, Inter, Pretendard, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    fontVariantNumeric: tabular-nums
rounded:
  none: 0px
  circle-swatch: 50%
spacing:
  xxs: 4px
  xs: 8px
  sm: 16px
  md: 24px
  lg: 40px
  xl: 64px
  section: 96px
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.canvas}"
    border: "1px solid {colors.ink}"
    rounded: "{rounded.none}"
    padding: "16px 28px"
    height: 52px
  button-hairline:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    border: "1px solid {colors.hairline-strong}"
    rounded: "{rounded.none}"
    padding: "16px 28px"
    height: 52px
  formulation-tab:
    backgroundColor: "transparent"
    textColor: "{colors.ink-muted}"
    activeTextColor: "{colors.ink}"
    activeBorderBottom: "1px solid {colors.ink}"
    rounded: "{rounded.none}"
  product-shelf-card:
    backgroundColor: "{colors.surface-parchment}"
    borderBottom: "1px solid {colors.hairline}"
    rounded: "{rounded.none}"
    padding: "28px 24px"
  newsletter-input:
    backgroundColor: "transparent"
    borderBottom: "1px solid {colors.hairline-strong}"
    rounded: "{rounded.none}"
    height: 46px
---

# 아포테케리 보태니컬 리테일 — Aesop Design System (`gl-com-aesop`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P2 (Quiet Apothecary Editorial)`
- **수집 상태 및 출처 표기:** `live_site_telemetry.json` 측정 시 `https://www.aesop.com/kr/` 응답이 `HTTP 404`(`[실측]` 접근 제한)로 반환되어, 본 명세서의 색상·서체·레이아웃 규격은 Aesop 글로벌 리테일 아카이브 및 디자인 시스템 문서 기반 `[웹조사 기반]` 데이터로 정밀 재구성하였습니다.
- **시안 내 가상 서비스 맥락:** `Aesop Formulation Archive (Sample dataset)` — 실제 처방·매장 경험을 손상하지 않는 편집형 보태니컬 카탈로그로 구현합니다.

---

## 1. Overview (Visual Theme & Atmosphere)

Aesop의 디지털 경험은 "유리 약병이 진열된 조용한 건축적 서점"에 가깝습니다. 화면 전체를 지배하는 것은 화려한 프로모션 배너나 높은 채도의 CTA가 아니라, **아포테케리 크림 페이퍼(`#FFFEF2`)**와 **웜 파치먼트(`#F6F5E8`)** 사이의 미세한 종이 명도 차이, 그리고 **순흑(`#000000`)을 의도적으로 배제한 차콜 잉크(`#333333`)**입니다 `[웹조사 기반]`.

모든 컨테이너와 버튼, 입력 필드는 **`0px` 직각 모서리**를 유지하며 그림자(`box-shadow`)는 단 한 픽셀도 사용하지 않습니다 `[웹조사 기반]`. 대신 섹션과 성분 목록, 용량/가격 명세는 `1px solid` 헤어라인(`#D6D2C4` 또는 `#333333`)과 넉넉한 갤러리 여백으로 구획됩니다. 세리프 헤드라인(`Zapf Humanist 601` / Georgia)이 브랜드의 문학적 어조를 담당하고, 네오 그로테스크 본문(`Suisse Int'l` / Inter)이 전성분·도포량·용량 수치를 냉철하게 정리합니다.

**핵심 디자인 원칙:**
- **순백과 순흑의 회피:** 배경은 `#FFFFFF` 대신 따뜻한 상아빛 `#FFFEF2`와 `#F6F5E8`을, 텍스트는 `#000000` 대신 부드러운 먹색 `#333333`을 사용하여 장시간 독서에도 눈부심이 없는 지면감을 확보합니다 `[웹조사 기반]`.
- **0px 직각 기하학:** 카드·버튼·탭·인풋 모두 `border-radius: 0px`를 고수해 인쇄 카탈로그와 약국 처방전의 단정함을 유지합니다 `[웹조사 기반]`.
- **갤러리 여백의 호흡:** 상단 히어로와 각 제품 선반 사이에 `64px~96px`의 여유로운 수직 호흡을 두어, 이미지와 텍스트가 서두르지 않고 독립적으로 읽히게 합니다 `[웹조사 기반]`.
- **저채도 보태니컬 스펙트럼:** 앰버 글래스(`#7A542E`), 파슬리 올리브(`#4E5B47`) 등 자연물에서 추출한 억제된 포인트만 텍스트 라벨 및 스와치 수준에서 사용합니다 `[웹조사 기반]`.

---

## 2. Colors (Color Palette & Roles)

> **출처 구분:** `live_site_telemetry.json`의 `aesop` 키는 `http_status: 404` (`html_bytes: 58456`)로 CSS 번들 추출이 차단되었으므로 `[실측]` 접근 제한 사실을 명시하며, 아래 토큰은 `[웹조사 기반]` 검증 팔레트를 따릅니다.

### Surface & Paper Hierarchy (Light Mode Default)
| Token | Hex | Role | Contrast vs `#333333` |
|---|---|---|---|
| `{colors.canvas}` | `#FFFEF2` | 기본 페이지 바탕 (Apothecary Cream Paper) `[웹조사 기반]` | `12.48:1` (AAA) |
| `{colors.surface-parchment}` | `#F6F5E8` | 교차 섹션 및 제품 선반(Shelf) 배경 `[웹조사 기반]` | `11.56:1` (AAA) |
| `{colors.surface-linen}` | `#EBEADE` | 폼 호버, 성분 메타 박스, 테이블 헤더 `[웹조사 기반]` | `10.42:1` (AAA) |
| `{colors.surface-dark}` | `#252525` | 풋터 및 다크 에디토리얼 밴드 `[웹조사 기반]` | `#FFFEF2` 대비 `14.90:1` |

### Ink & Hairline
- **Charcoal Ink** (`{colors.ink}` — `#333333`): 주 헤드라인, 본문, 활성 내비게이션, 버튼 테두리 및 솔리드 버튼 배경. **순수 `#000000` 사용 금지** `[웹조사 기반]`.
- **Muted Charcoal** (`{colors.ink-muted}` — `#666666`): 성분 설명 부제, 아로마 노트, 보조 캡션 (`#FFFEF2` 대비 `5.68:1` AA 준수) `[웹조사 기반]`.
- **Subtle Taupe** (`{colors.ink-subtle}` — `#8C897E`): 비활성 라벨 및 장식적 메타 구분 기호(고대비 요구 본문에는 사용 지양) `[웹조사 기반]`.
- **Hairline Divider** (`{colors.hairline}` — `#D6D2C4`): `1px solid` 선반 구획선, 표 행 구분선 `[웹조사 기반]`.
- **Hairline Strong** (`{colors.hairline-strong}` — `#333333`): 버튼 외곽선, 폼 하단 보더, 활성 탭 언더라인 `[웹조사 기반]`.

### Botanical & Dark Mode Tokens
- **Amber Apothecary** (`{colors.amber-apothecary}` — `#7A542E`): 앰버 차광 유리병과 항산화 세럼 계열을 상징하는 보조 라벨 악센트 (`#FFFEF2` 대비 `6.45:1` AA) `[웹조사 기반]`.
- **Botanical Olive** (`{colors.botanical-olive}` — `#4E5B47`): 식물 추출물·리필 스테이션 안내 배지 (`#FFFEF2` 대비 `7.12:1` AA) `[웹조사 기반]`.
- **Dark Mode (`[data-mode="dark"]`)**: 바탕 `#1B1A17`, 보조 서피스 `#25231F`, 주 텍스트 `#F6F5E8` (`14.78:1` AAA), 보조 텍스트 `#B4B0A4` (`7.82:1` AAA), 보더 `#3D3A32`.

---

## 3. Typography (Font Family, Hierarchy & Principles)

### Font Family
- **Display Serif (`[웹조사 기반]`):** `Zapf Humanist 601`을 핵심 디스플레이 서체로 사용하여 문학적·아포테케리 정체성을 구축합니다. 라이선스 환경에 따라 웹 프리뷰에서는 **Cormorant Garamond** / **Georgia** + **Noto Serif KR**을 대체 스택으로 조합합니다.
- **UI & Body Sans (`[웹조사 기반]`):** `Suisse Int'l` 네오 그로테스크가 내비게이션, 성분 목록, 장바구니·용량 스펙을 담당합니다. 오픈소스 대체 폰트는 **Inter** 및 **Pretendard**입니다.

### Hierarchy Table
| Token | Font Family | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|---|
| `{typography.display-editorial}` | Zapf Humanist / Cormorant Garamond | `44px` (`clamp(28px, 3.4vw, 44px)`) | 400 | `1.20` | `-0.015em` | 히어로 에디토리얼 선언문 `[웹조사 기반]` |
| `{typography.heading-lg}` | Zapf Humanist / Cormorant Garamond | `30px` | 400 | `1.28` | `-0.01em` | 조제 라인업·스토어 철학 제목 `[웹조사 기반]` |
| `{typography.heading-md}` | Suisse Int'l / Inter | `18px` | 500 | `1.40` | `0` | 제품명, 성분 매트릭스 소제목 `[웹조사 기반]` |
| `{typography.body-md}` | Suisse Int'l / Inter | `15px` | 400 | `1.70` | `0` | 에디토리얼 설명, 도포 가이드 본문 `[웹조사 기반]` |
| `{typography.body-sm}` | Suisse Int'l / Inter | `14px` | 400 | `1.60` | `0` | 성분 요약, 스토어 정보, 풋터 링크 `[웹조사 기반]` |
| `{typography.nav-link}` | Suisse Int'l / Inter | `14px` | 500 | `1.40` | `0.01em` | 상단 글로벌 내비게이션 항목 `[웹조사 기반]` |
| `{typography.caption-label}` | Suisse Int'l / Inter | `12px` | 500 | `1.45` | `0.04em` | 아로마 노트, 카테고리 인덱스 `[웹조사 기반]` |
| `{typography.tabular-spec}` | Suisse Int'l / Inter | `13px` | 400 | `1.50` | `0` | `mL` / `₩` 용량·가격 표(`tabular-nums`) |

### Typographic Principles
- **Weight 400 중심의 절제:** 세리프 디스플레이에 700(Bold)을 적용하지 않으며, 400 레귤러 웨이트와 넓은 행간(`1.20~1.30`)으로 조용한 권위를 드러냅니다 `[웹조사 기반]`.
- **한·영 혼용 균형:** 한글은 `word-break: keep-all`로 어절 끊김을 방지하고, 용량(`60 mL`, `100 mL`, `500 mL`) 및 금액(`₩105,000`)에는 반드시 `font-variant-numeric: tabular-nums`를 적용합니다.

---

## 4. Layout (Spacing System, Grid & Whitespace Philosophy)

### Spacing System
- **Base Unit:** `8px` 모듈 기반 (`4px / 8px / 16px / 24px / 40px / 64px / 96px`) `[웹조사 기반]`.
- **Section Rhythm:** 주요 밴드 간 간격은 `{spacing.section}` (`96px` 데스크톱 / `56px` 모바일)으로 설정하여 각 컬렉션과 스토어 이야기가 독립적인 전시 공간처럼 분리됩니다.

### Grid & Container
- **Max Width:** `1440px` 풀-블리드 캔버스 내 `1320px` 콘텐츠 안전 영역(좌우 여백 데스크톱 `40px~60px`, 모바일 `20px`) `[웹조사 기반]`.
- **Asymmetric Editorial Split:** 히어로는 `5 : 7` 비대칭 분할(좌측 서체 선언 + 우측 풀-블리드 정물 사진)로 시작해, 하단에서 **3열 보태니컬 선반 그리드**와 **2열 조제 처방 명세(Dossier)**로 전환됩니다.
- **Horizontal Shelf Rhythm:** 제품 선반 카드는 둥근 테두리 없이 하단 `1px` 헤어라인 위에 병(Vessel)이 나란히 놓인 듯한 가로 흐름을 만듭니다.

### Whitespace Philosophy
여백은 빈 공간이 아니라 **처방전과 약병 사이의 호흡**입니다 `[웹조사 기반]`. 카드 내부를 빽빽한 스펙 배지로 채우지 않고, 제품 사진 상하단에 충분한 크림 파치먼트 여백을 남김으로써 촉각과 향에 대한 상상력을 유도합니다.

---

## 5. Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| 0 — Cream Floor | 그림자 없음, 보더 없음 | 기본 본문, 히어로 텍스트 영역 `#FFFEF2` `[웹조사 기반]` |
| 1 — Parchment Plane | 면 색상 전환(`#F6F5E8` / `#EBEADE`), `box-shadow: none` | 제품 선반 밴드, 성분 메타 패널 `[웹조사 기반]` |
| 2 — Hairline Rule | `1px solid #D6D2C4` 또는 `#333333` | 내비게이션 하단, 탭 언더라인, 테이블 행, 버튼 외곽선 `[웹조사 기반]` |
| 3 — Inverted Dark Band | `#252525` 배경 + `#FFFEF2` 잉크 | 글로벌 풋터 및 야간 다크 모드 캔버스 `[웹조사 기반]` |

> **그림자 금지 원칙:** `box-shadow`, `backdrop-filter` 네온 글로우, 그라데이션 오버레이를 배제하고 종이 톤의 명도 단계와 `1px` 선만으로 위계를 구축합니다 `[웹조사 기반]`.

---

## 6. Shapes & Photography Geometry

### Border Radius Scale
| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | `0px` | 버튼, 카드, 입력 필드, 탭, 아코디언, 이미지 컨테이너 전체 `[웹조사 기반]` |
| `{rounded.circle-swatch}` | `50%` | 극소형 향조 인디케이터 점(필요 시 `8px` 도트 한정) |

### Photography & Art Direction
- **보태니컬 정물(Still Life):** 앰버 차광 유리병, 트래버틴 석재, 물방울과 잎맥 등 자연 소재가 정제된 자연광 아래 배치됩니다. AI 생성 이미지를 시안에 활용할 경우 `alt`와 캡션에 `AI 생성 이미지`를 명시합니다.
- **비율 규칙:** 히어로 사진은 `4:3` 또는 `16:11` 와이드 프레임, 제품 선반 썸네일은 `3:4` 또는 `4:3` 정물 크롭을 사용하며 이미지 모서리 라운딩은 `0px`입니다.
- **건축 공간 컷:** Aesop 스토어 특유의 현무암·수공간·원목 선반 사진을 통해 디지털 리테일을 물리적 감각 공간으로 연결합니다.

---

## 7. Components

### Navigation (`top-nav` + `utility-bar`)
- **Utility Strip:** 최상단 `#252525` 다크 바(`#FFFEF2` 텍스트, `36px` 높이)에 무료 배송 기준 및 샘플 안내를 간결히 배치합니다 `[웹조사 기반]`.
- **Primary Nav:** `#FFFEF2` 바탕, `68px` 높이, 하단 `1px solid #D6D2C4` 헤어라인. 좌측 워드마크 + 중앙 카테고리(`Skin Care`, `Body & Hand`, `Hair`, `Fragrance`, `Home`, `Kits & Travel`, `Read`, `Stores`) + 우측 `Search` / `Cabinet (n)`.

### Buttons (`button-primary`, `button-hairline`)
- **`button-primary`**: 배경 `#333333`, 텍스트 `#FFFEF2`, `0px` 모서리, `16px 28px` 패딩, 최소 높이 `48px~52px`, 양방향 화살표(`→`) 정렬.
- **`button-hairline`**: 투명 배경, `1px solid #333333` 보더, `0px` 모서리. 호버 시 배경 `#333333` / 텍스트 `#FFFEF2`로 즉각 반전됩니다(모션은 `180ms ease` 절제).

### Formulation Switcher (`formulation-tab` & Dossier)
- `Parsley Seed` / `Resurrection` / `Geranium Leaf` 세 가지 시그니처 보태니컬 라인을 전환하는 인터랙티브 탭.
- 선택 시 하단 `1px solid #333333` 인디케이터가 활성화되며, 핵심 유효 성분(Key Ingredients), 피부 타입(Suited to), 향조(Aroma), 사용량(Dosage), 용량별 가격(`60 mL` / `100 mL` / `500 mL`)이 실시간으로 갱신됩니다.

### Product Shelf Card (`product-shelf-card`)
- 배경 `#F6F5E8`, `0px` 모서리, 하단 `1px solid #D6D2C4` 라인.
- 상단 이미지(`0px` 크롭) 아래 **제품명(세리프/산스 조합) → 아로마 노트 → 용량 토글(`50 mL` / `100 mL`) → `tabular-nums` 가격 → `Add to Cabinet` 풀-와이드 헤어라인 버튼** 순으로 적층합니다.

### Newsletter & Footer Input (`newsletter-input`)
- 사방 테두리 없이 `border-bottom: 1px solid #333333`만 두어 종이 위에 펜으로 기입하는 듯한 미니멀한 입력 경험을 제공합니다.

---

## 8. Do's and Don'ts

### Do
- `#FFFEF2`와 `#F6F5E8` 크림 페이퍼 위에 `#333333` 차콜 잉크를 사용하여 종이 인쇄물 같은 온기를 유지하십시오 `[웹조사 기반]`.
- 모든 버튼·카드·입력창·이미지에 `border-radius: 0px`를 일관되게 적용하십시오 `[웹조사 기반]`.
- 세리프(`Cormorant Garamond` / `Georgia`)는 선언적 제목과 제품 서사에만 쓰고, 성분표·용량·가격·네비게이션은 산세리프(`Inter` / `Pretendard`)로 명확히 분리하십시오.
- 용량과 가격(`60 mL`, `₩105,000`)에는 `font-variant-numeric: tabular-nums`를 적용하여 선반 간 수치 정렬을 맞추십시오.

### Don't
- 순백(`#FFFFFF`)이나 순흑(`#000000`)을 기본 캔버스·주 잉크로 사용하지 마십시오 — Aesop의 온기가 즉시 깨집니다 `[웹조사 기반]`.
- 필(Pill) 버튼(`9999px`), 둥근 카드(`12px`), 드롭 섀도우(`box-shadow`)를 절대 도입하지 마십시오 `[웹조사 기반]`.
- "50% SALE!", 깜빡이는 배지, 네온 그라데이션 등 공격적인 커머스 프로모션 문법을 사용하지 마십시오.
- AI 생성 이미지를 출처 표기 없이 실제 매장/제품 사진처럼 위장하지 말고, 반드시 `AI 생성 이미지`를 `alt`와 캡션에 병기하십시오.

---

## 9. Responsive Behavior, Iteration Guide & Known Gaps

### Breakpoints & Collapsing Strategy
| Breakpoint | Width | Key Behavior |
|---|---|---|
| Desktop Wide | `>= 1200px` | `5:7` 비대칭 히어로, 3열 보태니컬 선반 그리드, 4열 풋터 `[웹조사 기반]` |
| Tablet | `768px – 1199px` | 히어로 1:1 분할, 선반 그리드 2열 전환, 상단 카테고리 축약 |
| Mobile | `<= 767px` (`390px` 검증) | 1열 적층, 햄버거 메뉴 드로어, 모든 탭·버튼 터치 영역 `>= 44px` 보장 |

### Touch Targets & Overflow Discipline
- 모바일(`390px`)에서 모든 내비게이션 링크, 용량 선택 버튼, `Add to Cabinet` CTA는 최소 높이 `44px` 이상을 확보하고, `html, body { overflow-x: hidden; }` 및 `box-sizing: border-box`로 가로 스크롤을 원천 차단합니다.

### Iteration Guide
1. 새로운 성분·제품 라인업을 추가할 때는 YAML `components.product-shelf-card`의 `0px` 구조와 `#F6F5E8` 배경을 그대로 복제하십시오.
2. 다크 모드 검증 시 `#1B1A17` 바탕 위에서 `#F6F5E8` 텍스트와 `#B4B0A4` 보조 텍스트가 모두 WCAG AA(`>= 4.5:1`)를 충족하는지 확인하십시오.
3. 가격/용량 토글 등 상태 변화는 `200ms ease` 색상 반전으로만 표현하고 과장된 스프링 모션을 쓰지 마십시오.

### Known Gaps
- `live_site_telemetry.json` 수집 당시 `https://www.aesop.com/kr/`이 `HTTP 404`를 반환하여, 런타임 DOM의 정확한 CSS 변수명(`css_vars`)과 프로덕션 폰트 파일 해시 URL은 실측되지 못했습니다.
- 향후 라이브 도메인 접근이 재개될 경우 `Zapf Humanist 601` 및 `Suisse Int'l` 웹폰트 서브셋 로딩 규칙과 스토어 파인더 지도 오버레이 토큰을 보완할 예정입니다.
