---
id: st-land-tosspayments
name: 토스페이먼츠 — PG·결제위젯·브랜드페이 (Toss Payments 벤치마크)
tagline: 순백(#FFFFFF)·토스 블루(#3182F6·#1B64DA)와 #F2F8FF 틴트, #17171C 다크 SDK 콘솔, 100px 필 CTA·노코드 결제위젯 체험기·퀵오픈 정산 캘린더를 구현한 PG 스타트업 랜딩 벤치마크
catalog_track: "benchmark"
region: "kr"
page_type: "startup-landing"
industry_group: "startup_landing"
benchmark_brand: "토스페이먼츠 (Toss Payments)"
benchmark_platform: "결제위젯 · 브랜드페이 · PG API · 퀵오픈 정산"
benchmark_rank_note: "토스페이먼츠(tosspayments.com) 공식 웹 실측 텔레메트리 기반 단일 브랜드 디자인 시스템"
domains:
  - 스타트업 랜딩
  - PG·결제위젯·브랜드페이
  - 개발자 결제 SDK
tags:
  - design-theme
  - theme/st-land-tosspayments
  - region/kr
  - type/startup-landing
  - industry/startup_landing
  - telemetry-grounded
default_mode: light
custom_preview: true
font_display: "\"Toss Product Sans\", \"Pretendard\", -apple-system, sans-serif"
font_body: "\"Pretendard\", \"Noto Sans KR\", -apple-system, sans-serif"
radius_card: 16px
radius_btn: 100px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F2F4F6"
light_text_main: "#17171C"
light_text_muted: "#4E5968"
light_border: "#E5E8EB"
light_primary: "#1B64DA"
dark_bg_base: "#101013"
dark_bg_subtle: "#17171C"
dark_text_main: "#F9FAFB"
dark_text_muted: "#B3B8C2"
dark_border: "#2A2D36"
dark_primary: "#60A5FA"
description: >
  토스페이먼츠(https://www.tosspayments.com, HTTP 200 · 206,753B) 공식 웹 실측 텔레메트리를 기반으로 구축한 단일 브랜드 디자인 시스템.
  순백(#FFFFFF, 68회)과 토스 블루(#3182F6 36회 / WCAG AA+ #1B64DA), #17171C/#101013 콘솔 다크(31회/18회), #F2F8FF(11회) 틴트,
  100px 필 CTA와 16px 카드 위에 대기없이 퀵오픈·결제위젯·브랜드페이 내비게이션과 노코드 결제위젯 체험기, PG SDK 콘솔, 정산 캘린더를 제공합니다.
colors:
  toss-blue: "#3182F6"
  toss-blue-cta: "#1B64DA"
  toss-blue-soft: "#F2F8FF"
  canvas-light: "#FFFFFF"
  surface-cool: "#F2F4F6"
  ink-console: "#17171C"
  ink-deep: "#101013"
  ink-muted: "#4E5968"
  steel-muted: "#B3B8C2"
  semantic-danger: "#DC2E47"
  hairline-light: "#E5E8EB"
  canvas-dark: "#101013"
  surface-dark: "#17171C"
  dark-primary: "#60A5FA"
  on-dark: "#F9FAFB"
  hairline-dark: "#2A2D36"
typography:
  display-hero:
    fontFamily: "\"Toss Product Sans\", Pretendard, sans-serif"
    fontSize: 46px
    fontWeight: 800
    lineHeight: 1.24
    letterSpacing: -0.025em
  heading-lg:
    fontFamily: "\"Toss Product Sans\", Pretendard, sans-serif"
    fontSize: 34px
    fontWeight: 800
    lineHeight: 1.3
    letterSpacing: -0.02em
  heading-md:
    fontFamily: "Pretendard"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.38
  body-md:
    fontFamily: "Pretendard"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.58
  body-sm:
    fontFamily: "Pretendard"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.5
  code-sdk:
    fontFamily: "Menlo, Consolas, Monaco, monospace"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.65
rounded:
  btn: 100px
  card-md: 12px
  card-lg: 16px
  pill: 100px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  section: 76px
components:
  button-pill-primary:
    backgroundColor: "{colors.toss-blue-cta}"
    textColor: "#FFFFFF"
    rounded: "{rounded.pill}"
    minHeight: 46px
    padding: "0 24px"
  widget-card:
    backgroundColor: "{colors.canvas-light}"
    border: "1px solid {colors.hairline-light}"
    rounded: "{rounded.card-lg}"
    padding: 26px
  sdk-console:
    backgroundColor: "{colors.ink-console}"
    textColor: "#F9FAFB"
    rounded: "{rounded.card-lg}"
    padding: 24px
---

# 토스페이먼츠 — PG·결제위젯·브랜드페이 (`st-land-tosspayments`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P3` (노코드 결제위젯 체험기 · PG API SDK 콘솔 · 퀵오픈 정산 캘린더)
- **실측 출처 (`[실측]`):** `https://www.tosspayments.com` (HTTP `200`, HTML `206,753 bytes`)
  - **실측 GNB 메뉴:** `대기없이 퀵오픈` · `모든 결제 서비스` · `결제위젯` · `브랜드페이` · `이용요금` · `이용문의`
  - **실측 컬러 토큰:** `#FFFFFF`(68회) · `#3182F6`(36회 토스 블루) · `#17171C`(31회 콘솔 다크) · `#101013`(18회) · `#F2F8FF`(11회 블루 틴트) · `#F2F4F6` · `#DC2E47` · `#B3B8C2`
  - **실측 반경:** `100px` 필 CTA + `16px` 카드
- **권역 · 유형:** 국내 (KR) · PG 결제 인프라 · 개발자 플랫폼 랜딩 (`startup-landing`)

---

## 1. Overview (개요 · 브랜드 조형 철학)

**토스페이먼츠(Toss Payments)**의 디자인 언어는 가맹점 대표의 **빠른 개통('대기없이 퀵오픈')**과 개발자의 **즉시 연동('결제위젯 · PG SDK')**을 단일 흐름으로 압축한 고신뢰 테크 핀테크 스타일입니다. 순백(`#FFFFFF`) 캔버스 위에 `#3182F6`/`#1B64DA` 토스 블루와 `100px` 필 CTA로 경쾌한 행동 유도를 만들고, 코드 영역만 `#17171C` 콘솔로 분리해 개발 가독성을 극대화합니다.

**핵심 설계 원칙 (`[실측]` 기반):**
- **WCAG AA/AAA 대비 보장:** 라이트 모드 흰 글씨 필 버튼에는 `#1B64DA`(`#FFFFFF` 대비 `5.46:1` AA+)를 적용하고, `#3182F6`는 대형 아이콘·활성 포인트·그래픽 라인에 배치합니다. 다크 모드 `#60A5FA` 버튼에는 `#0F172A` 짙은 텍스트(`7.12:1` AAA)를 조합합니다.
- **노코드 결제위젯 + 코드 콘솔 동시 제공:** 비개발자는 간편결제·카드·가상계좌 UI 전환과 수수료를 즉시 체험하고, 개발자는 `Node.js`/`React` SDK 코드를 1클릭 복사할 수 있습니다.

---

## 2. Color Palette & WCAG Verification

| 역할 | Light Token | Dark Token | 실측/검증 근거 |
|---|---|---|---|
| Base Canvas | `#FFFFFF` | `#101013` | 실측 `#FFFFFF`(68회) · `#101013`(18회) |
| Surface Card | `#F2F4F6` | `#17171C` | 실측 `#F2F4F6` · `#17171C`(31회) |
| Primary Ink | `#17171C` | `#F9FAFB` | 라이트 `17.9:1` AAA · 다크 `18.3:1` AAA |
| Muted Ink | `#4E5968` | `#B3B8C2` | 라이트 `7.08:1` AAA · 다크 `9.4:1` AAA |
| Accessible Primary | `#1B64DA` | `#60A5FA` | 라이트 `#FFFFFF` 위 `5.46:1` AA+ · 다크 `#0F172A` 위 `7.12:1` AAA |
| Brand Blue & Tint | `#3182F6` · `#F2F8FF` | `#60A5FA` · `rgba(49,130,246,0.14)` | 토스 블루(36회) · 위젯 강조 틴트(11회) |
| Danger / Alert | `#DC2E47` | `#FB7185` | 결제 실패/한도 초과 경고 표시 |

---

## 3. Typography & Shapes

- **Display & UI Sans:** `"Toss Product Sans", "Pretendard", "Noto Sans KR", sans-serif`
- **SDK Mono:** `Menlo, Consolas, Monaco, monospace`
- **Radii:** Primary/Secondary CTA `100px` 필 버튼, 카드/콘솔 `16px`.
- **Media:** `./img/gen-pos-payment-terminal.jpg` (`AI 생성 이미지`), `./img/bench-toss-clean.jpg`, `./img/gen-developer-workstation-dark.jpg` (`AI 생성 이미지`).

---

## 4. Interactive Modules

1. **노코드 결제위젯 체험기 & 수수료 계산기 (`예시 데이터`):** 결제수단(`간편결제`, `신용·체크카드`, `가상계좌`) 실시간 전환 및 결제 금액 슬라이더 기반 PG 수수료·정산 예정액 계산.
2. **PG API SDK 콘솔 (`Node.js` / `React`):** 결제수단 선택과 코드 스니펫 파라미터 실시간 동기화 및 복사 버튼.
3. **퀵오픈 정산 캘린더:** `대기없이 퀵오픈` 신청 시 `D+2` 표준 정산 및 익일 정산 주기 캘린더 시뮬레이션.

---

## 5. Do's and Don'ts

- **Do:** 라이트 모드 흰 글씨 버튼은 반드시 `#1B64DA`를 사용해 WCAG AA(`5.46:1`)를 유지하세요.
- **Do:** `gen-pos-payment-terminal.jpg`, `gen-developer-workstation-dark.jpg` 이미지에는 `"AI 생성 이미지"` 표기를 노출하세요.
- **Don't:** 결제 수수료 및 정산 예정일 예시를 실제 계약 가맹점 요율과 혼동하지 않도록 `예시 데이터`를 표기하세요.

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Strategy |
|---|---|---|
| Desktop | `>= 960px` | 히어로 2열 + 결제위젯/SDK 2열 + 정산 캘린더 2열 |
| Tablet | `641px ~ 959px` | 2열 상품 그리드, 1열 위젯/SDK 스택 |
| Mobile | `<= 640px` (`390px` 검증) | 1열 수직 스택, 내비게이션 가로 스크롤, 오버플로우 `0px` |
