---
id: kr-fin-hyundaicard
name: 모놀리식 직각 메탈 카드 (현대카드 벤치마크)
tagline: 순흑(#000000)·순백(#FFFFFF)·웜 스톤(#EDE9E9) 무채색 건축 그리드와 0px~4px 직각, 1:1.58 세로형 메탈 플레이트 중심의 현대카드 DIVE 벤치마크
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "fintech"
benchmark_brand: "현대카드 (Hyundai Card DIVE)"
benchmark_platform: "웹 · 카드 큐레이션 · 컬처 앱"
benchmark_rank_note: "현대카드 CSR 실측 확인 + Hyundai Card DIVE/공식 디자인 시스템 웹조사 기반 레퍼런스"
domains:
  - 금융·핀테크
  - 프리미엄 카드
  - 컬처·큐레이션
tags:
  - design-theme
  - theme/kr-fin-hyundaicard
  - region/kr
  - type/brand-app
  - industry/fintech
  - web-research-grounded
default_mode: dark
custom_preview: true
font_display: "\"Space Grotesk\", \"Pretendard\", -apple-system, BlinkMacSystemFont, sans-serif"
font_body: "\"Pretendard\", -apple-system, BlinkMacSystemFont, sans-serif"
radius_card: 4px
radius_btn: 2px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#EDE9E9"
light_text_main: "#000000"
light_text_muted: "#52525B"
light_border: "#D4D4D8"
light_primary: "#000000"
dark_bg_base: "#000000"
dark_bg_subtle: "#141417"
dark_text_main: "#FFFFFF"
dark_text_muted: "#A1A1AA"
dark_border: "#27272A"
dark_primary: "#FFFFFF"
description: >
  현대카드(https://www.hyundaicard.com CSR 쉘 확인) 및 Hyundai Card DIVE 디자인 아키텍처 기반 스펙.
  순흑(#000000), 순백(#FFFFFF), 웜 스톤(#EDE9E9)의 무채색 트라이어드와 Youandi 지오메트릭 그로테스크 정신,
  0px~4px 직각 그리드, 그리고 신용카드 고유 비율(1:1.58) 세로형 플레이트 및 DIVE 컬처 블록을 결합합니다.
colors:
  canvas-dark: "#000000"
  surface-dark-elevated: "#141417"
  surface-dark-plate: "#1C1C20"
  canvas-light: "#FFFFFF"
  warm-stone: "#EDE9E9"
  surface-soft: "#F4F4F5"
  ink: "#000000"
  on-dark: "#FFFFFF"
  on-dark-mute: "#A1A1AA"
  text-muted: "#52525B"
  hairline-dark: "#27272A"
  hairline-light: "#D4D4D8"
  hairline-stone: "#D6D0D0"
  platinum-silver: "#E4E4E7"
  accent-crimson: "#D92B2B"
  accent-brass: "#9E8458"
typography:
  display-hero:
    fontFamily: "Space Grotesk, Pretendard"
    fontSize: 64px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: -0.04em
  display-lg:
    fontFamily: "Space Grotesk, Pretendard"
    fontSize: 44px
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: -0.03em
  heading-lg:
    fontFamily: "Space Grotesk, Pretendard"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.025em
  heading-md:
    fontFamily: "Space Grotesk, Pretendard"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.28
    letterSpacing: -0.02em
  title-card:
    fontFamily: "Space Grotesk, Pretendard"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: -0.015em
  body-lg:
    fontFamily: "Pretendard"
    fontSize: 17px
    fontWeight: 400
    lineHeight: 1.6
  body-md:
    fontFamily: "Pretendard"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.6
  body-sm:
    fontFamily: "Pretendard"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
  micro-spec:
    fontFamily: "Space Grotesk, Pretendard"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: 0.08em
rounded:
  none: 0px
  btn: 2px
  card: 4px
  plate: 4px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 88px
  band: 120px
components:
  button-monolith-primary:
    backgroundColor: "#FFFFFF"
    textColor: "#000000"
    typography: "{typography.body-sm}"
    rounded: "{rounded.btn}"
    padding: 12px 24px
    height: 46px
  button-monolith-outline:
    backgroundColor: "transparent"
    textColor: "#FFFFFF"
    border: "1px solid {colors.hairline-dark}"
    rounded: "{rounded.btn}"
    padding: 12px 22px
    height: 46px
  card-plate-vertical:
    aspectRatio: "1 / 1.58"
    rounded: "{rounded.plate}"
    border: "1px solid {colors.hairline-dark}"
  culture-dive-block:
    backgroundColor: "{colors.warm-stone}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    border: "1px solid {colors.hairline-stone}"
    padding: 28px
  spec-table-row:
    borderBottom: "1px solid {colors.hairline-dark}"
    padding: "16px 0"
  nav-bar:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    borderBottom: "1px solid {colors.hairline-dark}"
    height: 68px
---

# 모놀리식 직각 메탈 카드 (현대카드 벤치마크) (`kr-fin-hyundaicard`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P1` (아키텍처 모놀리스 그리드)
- **실측 및 웹조사 출처:**
  - `[실측]` `https://www.hyundaicard.com` (HTTP 200 · HTML 546 bytes — CSR SPA 쉘 응답으로 정적 CSS 미노출)
  - `[웹조사 기반]` **Hyundai Card DIVE** 및 현대카드 공식 디자인 아이덴티티(Youandi 서체 기하학, `1:1.58` 세로형 플레이트, `#000000` · `#FFFFFF` · `#EDE9E9` 웜 스톤 조합, 라이브러리·언더스테이지 컬처 큐레이션 블록)
- **권역 · 유형:** 국내 (KR) · 프리미엄 카드 · 컬처 큐레이션 벤치마크
- **시안 내 가상 서비스명:** `아르콘 카드 (Archon Card)` *(상표권 보호를 위해 라이브 HTML 프리뷰 내부에서는 가상 브랜드명을 사용합니다.)*

---

## 1. Overview (개요 · 브랜드 조형 철학)

`[실측]` 현대카드 공식 도메인(`hyundaicard.com`)은 546바이트의 CSR(SPA) 엔트리로 외부 정적 번들을 차단하고 있으나, `[웹조사 기반]` **현대카드 & DIVE** 디자인 체계는 국내 금융권에서 가장 극단적이고 일관된 **건축적 무채색 미니멀리즘**을 구사합니다.

대부분의 핀테크 앱이 16px~24px의 둥근 모서리와 블루·그린 포인트 컬러를 사용할 때, 이 시스템은 **`0px~4px` 직각 모서리**, **순흑(`#000000`)과 순백(`#FFFFFF`)의 풀블리드 밴드 교차**, 그리고 **웜 스톤(`#EDE9E9`) 컬처 매거진 지면**으로 카드 그 자체를 하나의 오브제(Object)처럼 전시합니다. 신용카드 국제 규격(ISO/IEC 7810 ID-1)의 비율을 세로로 세운 **`1:1.58` 플레이트 비율**이 레이아웃의 모든 비례 기준점입니다.

**핵심 특징 (`[웹조사 기반]`):**
- **무채색 3단 극성:** `#000000`(다크 쇼룸) · `#FFFFFF`(스펙 카탈로그) · `#EDE9E9`(웜 스톤 DIVE 컬처 섹션)가 그라데이션 없이 1px 직선으로 절단·교차.
- **Youandi 지오메트릭 정신:** 19° 각도와 직선적 획 마감으로 유명한 `Youandi` 전용 서체의 기하학적 긴장감을 웹 표준 **`Space Grotesk` + `Pretendard`** 조합과 타이트한 자간(`-0.04em`)으로 재현.
- **카드 플레이트 중심 위계:** 화려한 일러스트나 이모티콘 대신 브러시드 메탈 질감 사진과 `M`, `ZERO`, `Summit` 등급별 혜택 스위처가 페이지의 중심을 점유.

---

## 2. Colors (색상 시스템)

### Architectural Triad (`[웹조사 기반]`)
- **Pure Black (`{colors.canvas-dark}` — `#000000`)**: 기본 다크 캔버스. 메탈 카드 플레이트와 음악·전시 공간을 부각하는 무대 역할.
- **Pure White (`{colors.canvas-light}` — `#FFFFFF`)**: 라이트 모드 캔버스 및 혜택 비교표·사양 그리드 배경.
- **Warm Stone (`{colors.warm-stone}` — `#EDE9E9`)**: 현대카드 DIVE·라이브러리(뮤직·디자인·쿠킹) 컬처 큐레이션 섹션 전용 오프화이트 스톤 톤. 종이 인쇄물 같은 따뜻한 물리감을 부여.

### Surface & Hairline (`[웹조사 기반]`)
- **Surface Dark Elevated (`#141417`)**: 다크 캔버스 위 스펙 카드·비교 패널 바탕.
- **Surface Dark Plate (`#1C1C20`)**: 세로형 카드 플레이트 내부 다크 메탈 프레임.
- **Hairline Dark (`#27272A`) / Light (`#D4D4D8`) / Stone (`#D6D0D0`)**: 모든 그리드 셀을 가르는 `1px solid` 건축 보조선.
- **Platinum Silver (`#E4E4E7`)**: 메탈 플레이트 하이라이트 및 다크 모드 보조 배지 테두리.
- **Accent Crimson (`#D92B2B`) / Brass (`#9E8458`)**: 등급 표식(예: Red/M 계열 라인) 및 특수 에디션 엣지 선에만 1~2px 수준으로 극소량 사용.

### Text Scale
- **On-Dark (`#FFFFFF`) / Ink (`#000000`)**: 흑백 극한 대비(`21:1`)로 조형적 선명도 극대화.
- **On-Dark Mute (`#A1A1AA`) / Text Muted (`#52525B`)**: 연회비·전월실적 조건·공간 운영시간 등 보조 사양 텍스트(`>= 4.6:1` 대비 확보).

---

## 3. Typography (타이포그래피)

### Font Family (`[웹조사 기반]`)
- **Display (`Space Grotesk` + `Pretendard`)**: 현대카드 전용 서체 `Youandi`의 직선적 비례·기하학적 모서리를 웹에서 가장 근접하게 대체하는 조합.
- **Body (`Pretendard`)**: 한글 가독성과 `tabular-nums` 연회비·적립률 숫자 정렬 담당.

### Hierarchy
| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-hero}` | `64px` | 700 | 1.05 | -0.04em | 플래그십 히어로 ("Designed as an Object") |
| `{typography.display-lg}` | `44px` | 700 | 1.12 | -0.03em | 섹션 오프너 ("Plate Series", "DIVE Space") |
| `{typography.heading-lg}` | `32px` | 600 | 1.20 | -0.025em | 선택한 카드 등급 타이틀 (`M` / `ZERO` / `Summit`) |
| `{typography.heading-md}` | `24px` | 600 | 1.28 | -0.02em | 컬처 라이브러리 아티클 제목 |
| `{typography.title-card}` | `18px` | 600 | 1.35 | -0.015em | 혜택 그리드 셀 헤딩 |
| `{typography.body-lg}` | `17px` | 400 | 1.60 | 0 | 리드 카피 |
| `{typography.body-md}` | `15px` | 400 | 1.60 | 0 | 혜택 상세 및 공간 설명 |
| `{typography.body-sm}` | `13px` | 400 | 1.50 | 0 | 연회비 주석, 약관 고지 |
| `{typography.micro-spec}` | `12px` | 600 | 1.35 | 0.08em | 영문 대문자 카탈로그 코드 (`PLATE 01 · RATIO 1:1.58`) |

### Principles
- 영문 모델명(`M`, `ZERO`, `Summit`)과 수치(`1.5%`, `300,000 KRW`)는 `Space Grotesk` + `tabular-nums`로 출력하고, 국문 혜택 설명은 `Pretendard` + `word-break: keep-all`로 줄바꿈 균형을 맞춥니다.

---

## 4. Layout (레이아웃 · 여백 그리드)

### Spacing System
- **4px 단위 건축 그리드**: `4px` · `8px` · `12px` · `16px` · `24px` · `32px` · `48px` · `88px` · `120px`.
- **노출형 1px 셀 분할**: 여백(Gap)을 넓게 벌려 카드를 띄우기보다, `gap: 1px; background: var(--hairline)` 기법으로 정교한 매트릭스 격자를 만듭니다.

### Grid & Container
- **컨테이너 최대 폭**: `1240px`.
- **플레이트 쇼케이스**: 좌측 `1:1.58` 세로형 카드 플레이트(대형 비주얼) + 우측 `M` / `ZERO` / `Summit` 인터랙티브 혜택 스위처 및 사양 매트릭스.
- **DIVE 컬처 밴드**: `#EDE9E9` 웜 스톤 풀블리드 배경 위에 `2열` 또는 `3열` 직각(`0px`) 에디토리얼 그리드 배치.

---

## 5. Elevation & Depth (입체감 · 깊이 체계)

| Level | Treatment | Use |
|---|---|---|
| 0 — Monolith Void | `#000000` 평면 캔버스 | 히어로 및 플레이트 쇼룸 바탕 |
| 1 — Hairline Grid | `1px solid #27272A` 또는 `#D4D4D8` 선 구획 | 혜택 매트릭스·스펙 테이블 |
| 2 — Warm Stone Band | `#EDE9E9` 풀블리드 명도 전환 | DIVE 컬처 큐레이션 영역 |
| 3 — Physical Plate | 메탈 텍스처 이미지(`1:1.58`) + 미세 1px 림 | 실물 카드 오브제 표현 |

- **그림자 제로 정책:** 드롭 섀도우(`box-shadow`)를 완전히 제거하고, 흑/백/웜스톤의 면 분할과 1px 직선 테두리만으로 깊이를 전달합니다.

---

## 6. Shapes (모서리 · 도형 기하학)

### Border Radius Scale (`[웹조사 기반]`)
| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | `0px` | 풀블리드 밴드, DIVE 컬처 블록, 테이블 행, 구분선 |
| `{rounded.btn}` | `2px` | 모든 버튼, 등급 선택 탭, 직각 배지 |
| `{rounded.card}` | `4px` | 스펙 컨테이너, 메탈 카드 플레이트 모서리(`1:1.58`) |

### Photography Geometry
- **카드 오브제 비주얼**: `./img/gen-fintech-metal-card.jpg` (`AI 생성 이미지` 표기 필수) — 세로형 `1:1.58` 또는 정밀 스튜디오 프레임(`4px` 모서리).
- **컬처 공간 사진**: `./img/ths-listening-room.jpg` — `16:10` 또는 `4:3` 직각(`0px`) 프레임으로 뮤직 라이브러리·바이닐 감상실 분위기 전달.

---

## 7. Components (컴포넌트 스펙)

### Buttons & Switchers
- **`button-monolith-primary`**: 다크 모드에서 `#FFFFFF` 배경 / `#000000` 텍스트(`border-radius: 2px`, 높이 `46px`), 라이트 모드에서 `#000000` 배경 / `#FFFFFF` 텍스트.
- **`tier-switcher-tab`**: `M` · `ZERO` · `Summit` 3단 직각 탭(`2px`, `min-height: 44px`). 선택 시 배경과 텍스트 극성이 즉시 반전됩니다.

### Cards & Containers
- **`card-plate-vertical`**: `aspect-ratio: 1 / 1.58`, `border-radius: 4px`, 1px 메탈릭 보더. 등급 전환 시 플레이트 표면 색상(Obsidian M / Matte Chalk ZERO / Brushed Titanium Summit)과 적립률 사양이 동기화됩니다.
- **`culture-dive-block`**: `#EDE9E9` 배경, `#000000` 잉크, `0px` 모서리, `1px solid #D6D0D0`. 공간 주소·입장 조건·전시 일정 큐레이션.

### Navigation
- **`nav-bar`**: 높이 `68px`, `#000000` 배경(라이트 모드 `#FFFFFF`), `1px solid #27272A` 하단선. 좌측 미니멀 워드마크, 중앙 `Cards` · `Benefits` · `DIVE Culture` · `Library`, 우측 단일 `Apply` 버튼.

---

## 8. Do's and Don'ts (실무 규칙)

### Do
- 모든 모서리를 `0px~4px` 범위 내에 가두어 현대카드 특유의 날카로운 건축적 긴장감을 유지하세요.
- 카드 모형이나 쇼케이스 영역에 **`1:1.58` 세로 비율**을 적용해 일반 둥근 대시보드와 완전히 차별화하세요.
- DIVE/라이브러리 컬처 영역에는 `#EDE9E9`(웜 스톤) 밴드를 배치해 무채색 시스템에 온기를 더하세요.
- `gen-fintech-metal-card.jpg` 사용 시 `alt`와 화면 캡션에 `AI 생성 이미지`를 반드시 명시하세요.

### Don't
- `12px~24px` 둥근 모서리나 알약형(`9999px`) 버튼을 남발해 타 인터넷은행 테마와 섞이지 않게 하세요.
- 3개 이상의 원색 포인트를 한 화면에 동시에 배치하지 마세요.
- 카드 그림자나 블러 글로우로 입체감을 흉내 내지 마세요.

---

## 9. Responsive Behavior (반응형 동작)

| Breakpoint | Width | Key Changes |
|---|---|---|
| Desktop | `>= 1024px` | `1240px` 격자, 좌측 `1:1.58` 플레이트 + 우측 혜택 스위처, 3열 DIVE 블록 |
| Tablet | `768px ~ 1023px` | 플레이트·혜택 2열 유지, DIVE 블록 2열 축소 |
| Mobile | `<= 767px` (`390px` 기준) | 1열 수직 스택, 플레이트 최대 폭 `260px` 중앙 정렬, `64px → 36px` 헤드라인 클램프 |

- **터치 타겟**: 등급 탭(`M`, `ZERO`, `Summit`)과 CTA 모두 `>= 44px` 확보.

---

## 10. Iteration Guide & Known Gaps

- **검수 기준:** `0px~4px` 모서리 준수, `#000000`/`#FFFFFF`/`#EDE9E9` 3색 구조, `1:1.58` 세로 플레이트 비율 유지.
- **Known Gaps:** `https://www.hyundaicard.com`이 CSR SPA 쉘(`546 bytes`)만 반환하므로, CSS 수치 토큰은 `[웹조사 기반]` Hyundai Card DIVE 디자인 언어 및 ISO 카드 비례를 기반으로 구조화했습니다.
