---
id: kr-saas-channeltalk
name: AI 상담 에이전트 · CRM 인박스 (채널톡 벤치마크)
catalog_track: "benchmark"
region: "kr"
page_type: "brand-app"
industry_group: "ai_saas"
benchmark_brand: "채널톡 (Channel.io)"
benchmark_platform: "B2B AI 고객상담 CRM"
benchmark_rank_note: "채널톡 (Channel.io) 공식 웹·앱 실측 텔레메트리 레퍼런스"
domains:
  - AI·SaaS·테크
  - B2B SaaS
  - AI 상담 · CRM
tags:
  - design-theme
  - theme/kr-saas-channeltalk
  - region/kr
  - type/brand-app
  - industry/ai_saas
default_mode: light
custom_preview: true
tagline: '따뜻한 웜 오프화이트(#F7F6F3) 바탕, 딥 슬레이트(#242428 · #111115), #E4E4E5 보더, 999px/35px/8px 친근한 SaaS 버블과 ALF 인디고(#5E56F0 · #4E40C9) 및 다채로운 시맨틱 상태 컬러로 구성된 AI 비즈니스 OS 디자인 시스템'
font_display: "\"Inter\", \"Noto Sans KR\", \"Pretendard\", -apple-system, sans-serif"
font_body: "\"Inter\", \"Noto Sans KR\", \"Pretendard\", -apple-system, sans-serif"
radius_card: 35px
radius_btn: 999px
border_width: 1px
shadow_card: none
light_bg_base: "#F7F6F3"
light_bg_subtle: "#FFFFFF"
light_text_main: "#242428"
light_text_muted: "#5C5B59"
light_border: "#E4E4E5"
light_primary: "#4E40C9"
dark_bg_base: "#111115"
dark_bg_subtle: "#1D1D22"
dark_text_main: "#F7F6F3"
dark_text_muted: "#B4B4BA"
dark_border: "#2E2E36"
dark_primary: "#8079F7"
colors:
  canvas-warm: "#F7F6F3"
  canvas-linen: "#F7F5F2"
  surface-white: "#FFFFFF"
  surface-grey-lighter: "#F7F7F8"
  surface-grey-light: "#EFEFF0"
  slate-darkest: "#242428"
  slate-obsidian: "#111115"
  ink: "#242428"
  ink-muted: "#5C5B59"
  ink-warm-gray: "#716F6D"
  hairline: "#E4E4E5"
  hairline-dark: "#A7A7AA"
  alf-indigo: "#5E56F0"
  alf-indigo-deep: "#4E40C9"
  status-cobalt: "#329BE7"
  status-teal: "#0FB3A3"
  status-green: "#31A552"
  status-yellow: "#EDBC40"
  status-orange: "#F4800B"
  status-red: "#E94E58"
  on-primary: "#FFFFFF"
typography:
  display-hero:
    fontFamily: "Inter, Noto Sans KR, Pretendard, sans-serif"
    fontSize: 44px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -0.025em
  heading-xl:
    fontFamily: "Inter, Noto Sans KR, Pretendard, sans-serif"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.02em
  heading-lg:
    fontFamily: "Inter, Noto Sans KR, Pretendard, sans-serif"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: -0.015em
  heading-md:
    fontFamily: "Inter, Noto Sans KR, Pretendard, sans-serif"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: -0.01em
  body-lg:
    fontFamily: "Inter, Noto Sans KR, Pretendard, sans-serif"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
  body-md:
    fontFamily: "Inter, Noto Sans KR, Pretendard, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
  ui-sm:
    fontFamily: "Inter, Noto Sans KR, Pretendard, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.45
    letterSpacing: 0
  caption-xs:
    fontFamily: "Inter, Noto Sans KR, Pretendard, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
rounded:
  none: 0px
  xs: 2.5px
  sm: 8px
  md: 12px
  lg: 30px
  xl: 35px
  pill: 999px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  section: 80px
components:
  top-nav:
    backgroundColor: "{colors.surface-white}"
    backdropTint: "#EFEFF0CC"
    borderBottom: "1px solid {colors.hairline}"
    height: 64px
  pill-cta:
    backgroundColor: "{colors.slate-darkest}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
    height: 48px
    padding: "0 24px"
  alf-cta:
    backgroundColor: "{colors.alf-indigo-deep}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
    height: 44px
  bubble-surface:
    backgroundColor: "{colors.surface-white}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.xl}"
    padding: "28px"
  chat-bubble:
    customerBg: "{colors.surface-white}"
    agentBg: "{colors.slate-darkest}"
    alfBg: "{colors.alf-indigo-deep}"
    rounded: "20px"
  inbox-panel:
    backgroundColor: "{colors.surface-white}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.sm}"
---

# AI 상담 에이전트 · CRM 인박스 — 채널톡 Design System (`kr-saas-channeltalk`)

- **1층 공통 기준:** [SKILL/DESIGN.md](../DESIGN.md) · **시그니처 패턴:** `P3 (Warm B2B AI Business OS)`
- **라이브 텔레메트리 출처:** `channeltalk` (`https://channel.io/kr`, `HTTP 200`, `html_bytes: 347,611`, CSS 3블록, 변수 55개, hex 81종 `[실측]`).
- **시안 내 브랜드 맥락:** `채널톡 (Channel.io) · ALF & 채널웍스 (예시 데이터)` — 차가운 블루그레이 B2B 툴과 달리 따뜻한 오프화이트(`#F7F6F3`)와 딥 슬레이트(`#242428`), `999px`/`35px`의 친근한 버블 기하학으로 고객과 팀을 연결하는 AI 비즈니스 OS입니다.

---

## 1. Overview (Visual Theme & Atmosphere)

채널톡(`channel.io`)의 시각 언어는 전형적인 차가운 엔터프라이즈 SaaS(퓨어 화이트 + 쿨 그레이)와 의도적으로 거리를 둡니다. `live_site_telemetry.json` `[실측]` 데이터에서 확인되듯, 기본 바탕에는 **웜 오프화이트(`#F7F6F3` 6회, `#F7F5F2` 4회)**가 깔리고, 주 텍스트와 다크 컨테이너에는 순흑이 아닌 깊이 있는 **딥 슬레이트(`#242428` 24회 — 1위, `#111115` 4회)**가 사용됩니다.

또한 모서리 반경 실측치에서 **`999px` (13회), `8px` (12회), `35px` (9회), `30px` (8회), `50px` (7회)**가 상위권을 점유합니다 `[실측]`. 이는 메신저 말풍선과 사람 간 대화를 연상시키는 **'친근하고 둥근 대화형 버블(`35px` / `999px`)'**이 대형 섹션 카드와 버튼을 지배하는 한편, 실제 상담 인박스 내부의 테이블·태그·입력창은 **`8px` 실무형 라운딩**으로 정밀함을 유지하는 이중 구조를 증명합니다.

**핵심 디자인 원칙:**
- **웜 오프화이트 + 딥 슬레이트 대비:** `#F7F6F3` 바탕과 `#242428` / `#111115` 슬레이트의 조합이 장시간 상담 업무에도 피로감 없는 인간적 온기를 제공합니다 `[실측]`.
- **대화형 버블(`35px` / `999px`)과 실무 인박스(`8px`)의 조화:** 마케팅·스위처·CTA는 둥글게 열어두고, CRM 인박스와 고객 속성 패널은 `8px`로 깔끔하게 구획합니다 `[실측]`.
- **시맨틱 상태 팔레트:** `--bgtxt-blue-normal: #5E56F0` (ALF AI), `--bgtxt-cobalt-normal: #329BE7` (연동 채널), `--bgtxt-teal-normal: #0FB3A3` (자동 해결), `--bgtxt-green-normal: #31A552` (완료), `--bgtxt-orange-normal: #F4800B` (보류/VIP 주의) 등 실측 CSS 변수가 인박스 상태를 직관적으로 구분합니다 `[실측]`.

---

## 2. Colors (Color Palette & Roles)

> **실측 근거:** `channeltalk` (`https://channel.io/kr`, `HTTP 200`) CSS 변수 55개 및 hex 81종 실측 기반.

### Warm Canvas & Slate Hierarchy
| Token | Hex | Telemetry Source | Role |
|---|---|---|---|
| `{colors.canvas-warm}` | `#F7F6F3` | `channeltalk` 6회 `[실측]` | 기본 페이지 캔버스 (Warm Off-White) |
| `{colors.canvas-linen}` | `#F7F5F2` | `channeltalk` 4회 `[실측]` | 섹션 교차 바탕 |
| `{colors.surface-white}` | `#FFFFFF` | `--bg-white-high` 12회 `[실측]` | 말풍선 카드, CRM 인박스 패널, 입력창 |
| `{colors.surface-grey-light}` | `#EFEFF0` | `--bg-grey-light` `[실측]` | GNB 보조 칩, 스위치 트랙 |
| `{colors.slate-darkest}` | `#242428` | `--bg-grey-darkest` 24회 `[실측]` | 주 텍스트, 메인 필 버튼, 다크 임팩트 카드 (`#F7F6F3` 대비 `14.12:1`) |
| `{colors.slate-obsidian}` | `#111115` | `channeltalk` 4회 `[실측]` | 다크 모드 기본 캔버스 및 고대비 헤더 |
| `{colors.hairline}` | `#E4E4E5` | `channeltalk` 7회 `[실측]` | 1px 카드 보더, 인박스 3단 패널 분할선 |
| `{colors.ink-warm-gray}` | `#716F6D` | `channeltalk` 8회 `[실측]` | 타임스탬프·보조 메타(본문 대비 보완용 `#5C5B59` 병행) |

### ALF AI & Semantic Status Tokens (`[실측]` CSS Variables)
- **ALF Indigo** (`{colors.alf-indigo}` — `#5E56F0`, `--bgtxt-blue-normal` `[실측]`): ALF AI 에이전트 활성 아이콘, 아웃라인, AI 응답 말풍선 테두리 (`#FFFFFF` 대비 `4.86:1` AA).
- **ALF Deep Indigo** (`{colors.alf-indigo-deep}` — `#4E40C9`, `--bgtxt-blue-dark` `[실측]`): 흰 텍스트(`#FFFFFF`)가 들어가는 ALF 프라이머리 버튼 (`7.05:1` AAA).
- **Cobalt** (`#329BE7`), **Teal** (`#0FB3A3`), **Green** (`#31A552`), **Yellow** (`#EDBC40`), **Orange** (`#F4800B`), **Red** (`#E94E58`): 각각 연동 채널 배지, AI 자동 해결 태그, 응대 완료, 대기, 긴급 VIP 에스컬레이션 표식에 사용합니다 `[실측]`.
- **Dark Mode (`[data-mode="dark"]`)**: 바탕 `#111115`, 카드 `#1D1D22`, 주 텍스트 `#F7F6F3` (`16.88:1`), 보조 텍스트 `#B4B4BA` (`8.90:1`), 보더 `#2E2E36`, ALF 강조 `#8079F7`.

---

## 3. Typography (Font Family, Hierarchy & Principles)

### Font Family (`[실측]`)
`live_site_telemetry.json` 실측 폰트 스택은 **`Inter`** (28회), **`NotoSansKR`** (2회), **`Noto Sans JP`** (124회), 그리고 **`Pretendard`** 폴백입니다 `[실측]`. 라틴 숫자·영문 UI는 `Inter`, 한국어 본문과 상담 로그는 `Noto Sans KR` / `Pretendard`가 담당합니다.

### Hierarchy Table (`[실측]` font_sizes 반영)
| Token | Font Size | Telemetry Source | Weight | Line Height | Use |
|---|---|---|---|---|---|
| `{typography.display-hero}` | `44px` | 8회 `[실측]` | 700 | `1.20` | 히어로 핵심 메시지 ("상담은 채널톡, 업무는 채널웍스에서") |
| `{typography.heading-xl}` | `36px` | 8회 `[실측]` | 700 | `1.25` | 성과 섹션 타이틀 ("이미 AI로 상담을 줄인 기업들의 진짜 결과") |
| `{typography.heading-lg}` | `30px` | 10회 `[실측]` | 700 | `1.30` | 제품 스위처(ALF / CRM / 팀 메신저) 제목 |
| `{typography.heading-md}` | `22px` | 10회 `[실측]` | 600 | `1.35` | 성과 KPI 카드, 인박스 대화방 헤더 |
| `{typography.body-lg}` | `18px` | 24회 `[실측]` | 400 | `1.60` | 히어로 부제, 도입 사례 인용문 |
| `{typography.body-md}` | `16px` | 40회 `[실측]` | 400 | `1.60` | 상담 말풍선 본문, 기본 리딩 텍스트 |
| `{typography.ui-sm}` | `14px` | 28회 `[실측]` | 500 | `1.45` | 인박스 큐 목록, CRM 속성 필드, 내비게이션 |
| `{typography.caption-xs}` | `12px` | 5회 `[실측]` | 500 | `1.40` | 타임스탬프, AI 해결률 태그 (`tabular-nums`) |

---

## 4. Layout (Spacing System, Grid & Whitespace Philosophy)

### Spacing System
- **Base Unit:** `8px` 스케일 (`4px / 8px / 12px / 16px / 24px / 32px / 80px`).
- **Max Width:** `1320px` 메인 컨테이너(좌우 패딩 데스크톱 `28px`, 모바일 `16px`).

### Grid & Signature Workspace Structure
- **Hero Split:** 좌측 6컬럼(헤드라인 + ALF/채널웍스 필 CTA + 핵심 수치) · 우측 6컬럼(`35px` 라운드 워크스페이스 이미지 `soft-workspace-hero.jpg`).
- **3-Column Omnichannel Switcher Workspace:** 상단의 `999px` 필 스위처(`ALF AI 에이전트` | `CRM 상담 인박스` | `팀 메신저 (채널웍스)`) 아래로 **좌측 대화 목록(280px) · 중앙 실시간 채팅 말풍선 스트림(1fr) · 우측 고객/조직 컨텍스트(300px)**가 `8px` 모듈 보더(`#E4E4E5`)로 정밀하게 맞물립니다.

---

## 5. Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| 0 — Warm Paper | `#F7F6F3` 배경, 그림자 없음 | 전체 페이지 캔버스 `[실측]` |
| 1 — Pure Bubble / Panel | `#FFFFFF` + `1px solid #E4E4E5` | `35px` 피처 카드, `8px` CRM 인박스 워크스페이스 `[실측]` |
| 2 — Frosted Nav | `#FFFFFFE6` + `backdrop-filter: blur(10px)` | 스크롤 고정 GNB (`--bg-header-float` `[실측]`) |
| 3 — Slate Anchor | `#242428` / `#111115` 다크 카드 | 프라이머리 필 버튼, 고객사 AI 해결률 임팩트 카드 `[실측]` |

---

## 6. Shapes & Photography Geometry

| Token | Value | Telemetry Source | Use |
|---|---|---|---|
| `{rounded.pill}` | `999px` | 13회 `[실측]` | 모든 메인 CTA, 제품 스위처 탭, 상태 배지 |
| `{rounded.xl}` | `35px` | 9회 `[실측]` | 대형 피처 카드, 히어로 비주얼 컨테이너 |
| `{rounded.lg}` | `30px` | 8회 `[실측]` | 보조 섹션 쇼케이스 카드 |
| `{rounded.md}` | `12px` | 5회 `[실측]` | 고객사 KPI 카드, 중형 패널 |
| `{rounded.sm}` | `8px` | 12회 `[실측]` | CRM 인박스 컨테이너, 입력창, 속성 카드 |

---

## 7. Components

### Top Navigation (`top-nav`)
- 좌측 채널톡/채널웍스 로고 + 중앙 메뉴(`제품 소개`, `ALF AI`, `CRM · 마케팅`, `팀 메신저`, `가격 안내` `[실측]`) + 우측 `무료로 시작하기` (`#242428` `999px` 필 버튼).

### Interactive ALF AI Agent + CRM Chat + Team Messenger Switcher
- **Mode 1 (`ALF AI 에이전트`):** 고객 문의 자동 분류, 주문 DB 조회 후 `ALF`가 작성한 초안(`#4E40C9` 인디고 버블)과 `"ALF 답변 승인 전송"` / `"담당자 에스컬레이션"` 원클릭 액션 제공.
- **Mode 2 (`CRM 상담 인박스`):** VIP 멤버십·반품·B2B 계약 문의를 큐에서 클릭해 스레드를 전환하고 우측 CRM 프로필(누적 주문액, 최근 방문 페이지, AI 감정 분석)을 확인.
- **Mode 3 (`팀 메신저 · 채널웍스`):** 상담 스레드 내부 메모(`#FEF7E0` / 웜 옐로우 내부 공유)와 물류/개발 채널의 실시간 연동 알림을 시뮬레이션.

---

## 8. Do's and Don'ts

### Do
- `#F7F6F3` 웜 오프화이트 바탕과 `#242428` 딥 슬레이트 잉크의 조화를 유지해 B2B 툴의 딱딱함을 덜어내십시오 `[실측]`.
- 큰 쇼케이스와 버튼에는 `35px` / `999px` 버블 라운딩을, 인박스 내부 실무 UI에는 `8px` 라운딩을 명확히 구분해 적용하십시오 `[실측]`.
- 모든 상담 해결률(`64.8%`), 응답 시간(`1.4초`), 주문 금액(`₩248,000`)에는 `tabular-nums`를 적용하십시오.

### Don't
- 차가운 순백(`#FFFFFF`) + 순흑(`#000000`) + 딱딱한 `0px` 직각 보더 조합으로 채널톡 특유의 대화형 친화력을 지우지 마십시오.
- 상태 배지 컬러(`#5E56F0`, `#0FB3A3`, `#F4800B`, `#E94E58`)를 배경 전체에 남용하지 말고, 소형 태그·아이콘·AI 아바타 포인트로만 제한하십시오.
- 허구의 인물 실명(더미 성명) 대신 `VIP 멤버십 고객`, `CX 운영 리드`, `엔터프라이즈 바이어` 등 역할 기반 라벨을 사용하십시오.

---

## 9. Responsive Behavior, Iteration Guide & Known Gaps

### Breakpoints & Collapsing Strategy
| Breakpoint | Width | Key Behavior |
|---|---|---|
| Desktop | `>= 1080px` | 3단 CRM 인박스(`280px` 큐 · `1fr` 채팅 · `300px` CRM 정보) 동시 표시 `[실측]` |
| Tablet | `768px – 1079px` | 우측 CRM 컨텍스트 패널 하단 이동, 2단 인박스 유지 |
| Mobile | `<= 767px` (`390px` 검증) | 1열 적층, 햄버거 메뉴, 스위처 탭 가로 감싸기(`flex-wrap`), 모든 터치 타겟 `>= 44px` 보장 |

### Iteration Guide
1. 새로운 AI 워크플로우(예: `전화 상담 음성 인식`)를 추가할 때는 `MODES` 데이터에 새 키와 `999px` 필 탭만 추가하십시오.
2. 다크 모드(`#111115`)에서는 채팅 말풍선과 CRM 보더(`#2E2E36`) 간 명도 차이가 1.3:1 이상 확보되는지 점검하십시오.

### Known Gaps
- `channel.io/kr`의 마케팅 랜딩 CSS 변수(`--bgtxt-*`)는 55종이 상세 실측되었으나, 로그인 이후 실제 앱 콘솔(`desk.channel.io`) 내부의 단축키 오버레이 및 다중 첨부파일 프리뷰 규격은 공개 랜딩 텔레메트리에 포함되지 않아 표준 `8px` 인박스 규칙으로 보완하였습니다.
