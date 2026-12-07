---
id: opal-hardware
name: 매크로 하드웨어 랜딩 (Opal Camera 벤치마크)
tagline: 순백 스튜디오(#FFFFFF), 옵시디언(#0A0A0A), 버밀리온 레코드(#EA3323)·세이프티 옐로우(#FFDB01)와 정밀 제원 그리드의 하드웨어 디자인 시스템
catalog_track: "benchmark"
region: "global"
page_type: "startup-landing"
industry_group: "startup_landing"
benchmark_brand: "Opal Camera (Tadpole / C1)"
benchmark_platform: "글로벌 하드웨어 런칭 웹 (Awwwards SOTD)"
benchmark_rank_note: "Opal Electronics (op.al) 실측 CSS 변수 + 하드웨어 매크로 티어다운 & 제원 그리드"
domains:
  - 컨슈머 하드웨어·가전
  - 테크 제품 런칭 쇼룸
  - 산업 디자인 랜딩
tags:
  - design-theme
  - theme/opal-hardware
  - region/global
  - type/startup-landing
  - industry/startup_landing
custom_preview: true
default_mode: light
version: opalcamera-telemetry-v2
font_display: "\"Die Grotesk C\", \"Plus Jakarta Sans\", Pretendard, sans-serif"
font_body: "Pretendard, -apple-system, BlinkMacSystemFont, \"SF Pro Display\", sans-serif"
radius_card: 10px
radius_btn: 4px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F5F5F7"
light_text_main: "#0A0A0A"
light_text_muted: "#525252"
light_border: "#E5E5E5"
light_primary: "#0A0A0A"
dark_bg_base: "#0D0D0D"
dark_bg_subtle: "#1A1A1A"
dark_text_main: "#FFFFFF"
dark_text_muted: "#B3B3B3"
dark_border: "#2E2E2E"
dark_primary: "#FFDB01"
colors:
  canvas: "#FFFFFF"
  surface-studio: "#F5F5F7"
  surface-stone: "#F6F6F6"
  surface-paper: "#F5F4EF"
  obsidian: "#0A0A0A"
  obsidian-elevated: "#1E1E1E"
  ink: "#111111"
  ink-muted: "#767676"
  ink-silver: "#959595"
  hairline: "#E6E6E6"
  hairline-strong: "#C7C7C7"
  accent-vermilion: "#EA3323"
  accent-vermilion-aa: "#C82315"
  accent-yellow: "#FFDB01"
  accent-yellow-alt: "#FFDB00"
  accent-olive: "#886501"
  dark-canvas: "#0D0D0D"
  dark-surface: "#1A1A1A"
  dark-border: "#2E2E2E"
typography:
  hero-oversize:
    fontFamily: "\"Die Grotesk C\", \"Plus Jakarta Sans\", Pretendard, sans-serif"
    fontSize: "80px"
    fontWeight: 500
    lineHeight: 0.98
    letterSpacing: "-0.04em"
  display-xl:
    fontFamily: "\"Die Grotesk C\", \"Plus Jakarta Sans\", Pretendard, sans-serif"
    fontSize: "48px"
    fontWeight: 700
    lineHeight: 1.06
    letterSpacing: "-0.03em"
  display-lg:
    fontFamily: "\"Die Grotesk C\", \"Plus Jakarta Sans\", Pretendard, sans-serif"
    fontSize: "34px"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.025em"
  heading-md:
    fontFamily: "\"Plus Jakarta Sans\", Pretendard, sans-serif"
    fontSize: "24px"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.02em"
  body-lg:
    fontFamily: "Pretendard, -apple-system, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
  body-md:
    fontFamily: "Pretendard, -apple-system, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.6
  caption:
    fontFamily: "Pretendard, -apple-system, sans-serif"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1.45
  mono-spec:
    fontFamily: "\"JetBrains Mono\", ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.5
rounded:
  none: "0px"
  sm: "4px"
  md: "8px"
  lg: "10px"
  pill: "28px"
  full: "9999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  xxl: "48px"
  section: "80px"
components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderBottom: "1px solid {colors.hairline}"
    height: "64px"
  button-obsidian:
    backgroundColor: "{colors.obsidian}"
    textColor: "#FFFFFF"
    rounded: "{rounded.sm}"
    padding: "10px 20px"
  button-yellow:
    backgroundColor: "{colors.accent-yellow}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "10px 20px"
  rec-indicator:
    backgroundColor: "{colors.accent-vermilion}"
    size: "10px"
    rounded: "{rounded.full}"
  spec-card:
    backgroundColor: "{colors.surface-studio}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "24px"
  teardown-tab:
    backgroundColor: "{colors.canvas}"
    activeBackgroundColor: "{colors.obsidian}"
    rounded: "{rounded.sm}"
---

# 매크로 하드웨어 랜딩 — Opal Camera (`opal-hardware`)

- **기준 브랜드:** Opal Electronics / Opal Camera (`https://opalcamera.com` → `https://op.al/`) `[실측]`
- **문서 성격:** `live_site_telemetry.json`의 `opalcamera` 실측 CSS 토큰(`--color-opal-yellow-digital`, `--color-opal-grey1`, `Die Grotesk C`)과 하드웨어 제품 라인업(Opal Tadpole · Opal C1 · Composer) 기반 명세
- **참고 범위:** HTTP 200 실측 (`html_bytes: 46,165`, CSS 2블록, 변수 40개, hex 25종, 실측 내비게이션 `Support · Terms · Privacy · Jobs · Contact`) `[실측]`

---

## 1. Overview (개요 및 하드웨어 디자인 철학)

Opal Electronics(Opal Camera)는 캘리포니아에 본사를 둔 오리지널 하드웨어·디자인 엔지니어링 기업으로, DSLR급 웹캠 **Opal C1**, 초소형 노트북 전용 웹캠 **Opal Tadpole**, 실시간 색보정·심도 소프트웨어 **Composer**를 통해 컨슈머 하드웨어 런칭 웹의 기준을 제시한다 `[실측]`.

시각 구조는 **순백 스튜디오 캔버스(`#FFFFFF`) + 쿨 라이트 스튜디오(`#F5F5F7`) + 옵시디언(`#0A0A0A`)**의 극단적 무채색 대비 위에 카메라 녹화 LED를 상징하는 **버밀리온 레코드(`#EA3323`)**와 `op.al` 실측 디지털 시그니처인 **세이프티 옐로우(`#FFDB01`)**를 정밀 계측기 눈금처럼 배치한다 `[실측]`.

- **핵심 인상:** 과장된 3D 네온 없이 실측 치수(`45g`, `30mm × 30mm`), 광학 단면(6-element glass), 직조 USB-C 케이블 등 **사물의 물성 자체를 드러내는 스튜디오 아카이브**
- **실측 타이포 DNA:** `--font-sans: "Die Grotesk C", system-ui, sans-serif`, `--font-apple: "SF Pro Display"` 및 `80px`~`132px` 대형 디스플레이 스케일 `[실측]`
- **브랜드 표기:** `Opal Camera` / `Opal Electronics` (Tadpole · C1 · Composer)

---

## 2. Colors (컬러 시스템 및 실측 토큰)

### 2.1 `opalcamera` 실측 컬러 팔레트 (`[실측]`)

| 계층 | 토큰명 | Hex | 실측 근거 | 용도 |
|---|---|---|---|---|
| 스튜디오 화이트 | `{colors.canvas}` | `#FFFFFF` | `--ring-offset-color: #fff` `[실측]` | 메인 캔버스, 제품 고립 배경 |
| 라이트 스튜디오 | `{colors.surface-studio}` | `#F5F5F7` | Top Hex `#F5F5F5` / `#F6F6F6` `[실측]` | 제원 카드, 분해(Teardown) 패널 |
| 웜 페이퍼 | `{colors.surface-paper}` | `#F5F4EF` | Top Hex `#F5F4EF` `[실측]` | 에디토리얼 섹션(`the table`) 배경 |
| 옵시디언 블랙 | `{colors.obsidian}` | `#0A0A0A` | `--job-listing-bg: #000` / `#0D0D0D` `[실측]` | 주 CTA, 다크 하드웨어 쇼룸 배너 |
| 잉크 본문 | `{colors.ink}` | `#111111` | `--legal-pages-text-emphasis: #111` `[실측]` | 헤드라인, 제원 표 수치 |
| 뮤트 그레이 2 | `{colors.ink-muted}` | `#767676` | `--color-opal-grey2: #767676` (4회) `[실측]` | 메타 레이블, 법률·사양 캡션 |
| 실버 그레이 1 | `{colors.ink-silver}` | `#959595` | `--color-opal-grey1: #959595` `[실측]` | 다크 표면 보조 텍스트, 눈금 |
| 헤어라인 보더 | `{colors.hairline}` | `#E6E6E6` | Top Hex `#E6E6E6` / `#E5E5E5` `[실측]` | `1px` 스펙 테이블 및 모듈 경계 |
| 세이프티 옐로우 | `{colors.accent-yellow}` | `#FFDB01` | `--color-opal-yellow-digital: #ffdb01` `[실측]` | 주요 하이라이트 배지, 다크모드 CTA |
| 버밀리온 레코드 | `{colors.accent-vermilion}` | `#EA3323` | 하드웨어 녹화/활성 LED 포인트 | 라이브 LED 점(`10px`), 탭투뮤트 표시 |
| 버밀리온 텍스트용 | `{colors.accent-vermilion-aa}` | `#C82315` | WCAG AA 보정 (`5.83:1`) | 흰 글자 배지 및 에러/경고 레이블 |

### 2.2 명암비 및 색채 절제 규칙
- `#FFDB01` 세이프티 옐로우 위에는 절대 흰 글씨를 올리지 않으며, 반드시 `#111111` 잉크 텍스트를 사용해 **14.3:1** 이상의 초고대비를 보장한다.
- `#EA3323` 버밀리온은 녹화 상태 도트나 미세 포인트에 한정하고, 텍스트를 담는 배지/버튼에는 명도를 보정한 `#C82315`(흰 글자 대비 **5.83:1**) 또는 `#0A0A0A` 옵시디언을 사용한다.
- 일반 본문 보조 텍스트는 라이트 모드에서 `#525252`(`7.7:1`), 다크 모드에서 `#B3B3B3`(`9.2:1`) 이상을 유지한다.

---

## 3. Typography (타이포그래피 스케일 및 계층)

### 3.1 실측 폰트 스택 (`[실측]`)
`op.al` 프로덕션 CSS에서 관측된 서체 스택과 폰트 크기 분포는 다음과 같다 `[실측]`:
- **디스플레이:** `"Die Grotesk C", system-ui, sans-serif` (대체 오픈소스: `"Plus Jakarta Sans"`, `"Inter"`) `[실측]`
- **UI/본문:** `SF Pro Display` / `Pretendard` (`--font-weight-300 / 400 / 500 / 700`) `[실측]`
- **제원·모노:** `ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas` (`JetBrains Mono` 폴백) `[실측]`

### 3.2 타이포그래피 계층표

| 토큰 | 실측 크기 | 굵기 | 행간 | 용도 |
|---|---|---|---|---|
| `{typography.hero-oversize}` | `80px` (`132px` 최대) `[실측]` | `500` | `0.98` | 대시보드·런칭 풀스크린 제품 타이틀 |
| `{typography.display-xl}` | `45px~48px` `[실측]` | `700` | `1.06` | 히어로 제품명(`Tadpole`, `Opal C1`) |
| `{typography.display-lg}` | `32px~34px` `[실측]` | `700` | `1.15` | 섹션 헤드라인, 분해(Teardown) 제목 |
| `{typography.heading-md}` | `24px~28px` `[실측]` | `600` | `1.25` | 라인업 카드 제목, 가격 표기 |
| `{typography.body-lg}` | `16px~18px` `[실측]` | `400` | `1.6` | 제품 엔지니어링 리드 문구 |
| `{typography.body-md}` | `14px` (최다 3회) `[실측]` | `400` | `1.6` | 기본 본문, 내비게이션, 테이블 셀 |
| `{typography.caption}` | `12px~13px` `[실측]` | `500` | `1.45` | `AI 생성 이미지` 캡션, 단위 안내 |
| `{typography.mono-spec}` | `12px` | `500` | `1.5` | 센서 모델명, 해상도(`4K 30fps`), 무게(`45g`) |

- 모든 치수(`30 × 30 mm`), 무게(`45g`), 조리개(`f/1.8`), 가격(`$149`, `$299`)에는 `font-variant-numeric: tabular-nums`를 적용한다.

---

## 4. Layout & Spacing (레이아웃 그리드 및 여백 시스템)

- **최대 콘텐츠 폭:** `1280px` 중앙 스튜디오 컨테이너 (`24px` 좌우 패딩).
- **시그니처 모듈 구성:**
  1. **매크로 제품 히어로 + 라이브 스케일 비교 바:** 제품 사진과 함께 실측 크기(`30mm` 정사각 바디 vs 일반 웹캠 `95mm`)를 직관적인 비율 막대로 비교한다.
  2. **3단계 레이어 분해(Teardown) 탭:** `01. Unibody & Clip` / `02. 6-Element Optics` / `03. VisiMic Acoustic` 전환 시 단면 설명과 제원표가 동기 전환된다.
  3. **하드웨어 매트릭스 테이블:** 행 간격 `12px 16px`, `1px solid #E6E6E6` 하단선으로 스위스 계측 명세서처럼 정렬한다.

---

## 5. Elevation & Shapes (입체감, 테두리 및 실측 곡률)

### 5.1 실측 Border Radius 분포 (`[실측]`)
`opalcamera` CSS에서는 직각과 미세 곡률, 그리고 일부 캡슐형 버튼이 공존한다 `[실측]`:
- **`0px` (2회, 최다):** 풀블리드 제품 사진, 테이블 행, 섹션 디바이더 `[실측]`
- **`4px` (1회):** 정밀 사출 부품 모서리를 닮은 표준 버튼·배지 `[실측]`
- **`8px` (1회):** `--radius-lg: .5rem` (`8px`) 제원 카드·입력창 `[실측]`
- **`28px` / `pill`:** 대형 런칭 CTA 캡슐 및 원형 컬러 스와치 `[실측]`

### 5.2 표면 분리 전략
- 그림자(`box-shadow: none`)를 배제하고 `#FFFFFF` ↔ `#F5F5F7` ↔ `#0A0A0A` 명도 단계와 `1px solid #E6E6E6` 헤어라인으로 물리적 단차를 표현한다.

---

## 6. Components (핵심 컴포넌트 스펙)

1. **스튜디오 헤더 (`top-nav`)**
   - 높이 `64px`, `#FFFFFF` 배경(`1px solid #E6E6E6` 하단선), 좌측에 버밀리온 레코드 LED 점(`10px`) + `Opal Camera` 워드마크, 우측에 4개 페이지 링크와 주요 CTA를 배치한다.
2. **하드웨어 라인업 카드 (`spec-card`)**
   - `#F5F5F7` 배경, `1px solid #E6E6E6` 보더, `10px` 라운드(`8px~10px`), 상단 `16:10` 스튜디오 이미지 + 하단 고정폭 스펙 태그 + 상세 링크.
3. **3단계 티어다운 전환기 (`teardown-tab`)**
   - `44px` 이상 높이의 직사각 탭(`4px` 모서리). 비활성은 `#FFFFFF`/`#767676`, 활성이면 `#0A0A0A` 솔리드 반전(`#FFFFFF` 텍스트)으로 전환된다.
4. **세이프티 옐로우 / 옵시디언 CTA (`button-obsidian`, `button-yellow`)**
   - 라이트 모드 주 CTA는 `#0A0A0A` 바탕에 `#FFFFFF`, 보조 하이라이트는 `#FFDB01` 바탕에 `#111111` 검정 글씨를 사용한다.

---

## 7. Interactive & Motion (인터랙션 및 모션 성격)

- **하드웨어 라인업 전환:** `Opal Tadpole` · `Opal C1` · `Composer` 선택 시 센서 크기, 무게, 가격, USB-C/VisiMic 특징이 즉시 갱신된다.
- **피니시 & 티어다운 제어:** 컬러 피니시(`Obsidian Black`, `Studio White`, `Vermilion Edition`) 및 분해 레이어 클릭 시 미리보기 설명과 사양표가 동기화된다.
- **모션 속도:** `160ms ease-out`의 기계적이고 절도 있는 스냅 전환(`prefers-reduced-motion: reduce` 대응).

---

## 8. Responsive Behavior (반응형 브레이크포인트 및 터치 타겟)

| 브레이크포인트 | 너비 | 레이아웃 전환 |
|---|---|---|
| Mobile | `390px` (`< 768px`) | 히어로 1열 스택, 4열/3열 스펙 그리드 → 1열, 테이블 가로 overflow 없이 2단/줄바꿈, 모든 버튼 최소 `44px` |
| Tablet | `768px ~ 1023px` | 2열 스펙 카드 그리드, 상단 내비게이션 랩핑 정렬 |
| Desktop | `1024px ~ 1440px` | 2열 히어로(`1fr 1.12fr`), 3~4열 라인업 그리드, 최대 폭 `1280px` |

---

## 9. Do's, Don'ts & Known Gaps (실무 적용 원칙 및 실측 공백)

### Do
- 순백 `#FFFFFF`와 라이트 스튜디오 `#F5F5F7` 바탕 위에 제품의 실측 숫자(`45g`, `4K`, `f/1.8`)를 `tabular-nums`로 정갈하게 배치한다.
- `#FFDB01` 위에는 항상 `#111111` 어두운 텍스트를 사용해 높은 시인성을 지킨다.
- `gen-*.jpg` AI 합성 하드웨어 이미지를 사용할 경우 `alt`와 `<figcaption>`에 `AI 생성 이미지`를 명시하고, 예시/시뮬레이션 수치는 `Sample dataset` / `예시 데이터`로 표기한다.

### Don't
- 보라·청록 네온 그라데이션이나 과도한 블러 글래스모피즘으로 스튜디오 하드웨어 톤을 흐리지 않는다.
- `#FFDB01` 바탕에 흰색 글씨를 배치해 대비 기준(`4.5:1`)을 위반하지 않는다.

### Known Gaps (`[실측]` 한계)
- `Die Grotesk C`는 상용 폰트이므로 웹 프리뷰에서는 `"Plus Jakarta Sans"` 및 `"Inter"`, `"Pretendard"`를 폴백 스택으로 사용한다 `[실측]`.
- `op.al` 정적 HTML에서 `headings`는 `t h e t a b l e` 1종만 노출되고 제품 상세 페이지는 JS로 렌더링되므로, 본 명세서의 다중 페이지 시맨틱 계층은 `Tadpole / C1 / Composer` 실제품 정보와 웹 조사 기반으로 구성하였다 `[실측]`.
