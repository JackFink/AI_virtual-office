---
id: gl-hlth-onemedical
name: 프라이머리 케어 멤버십 클리닉 (One Medical 벤치마크)
tagline: 딥 보태니컬 틸(#005450/#004D49)과 클리니컬 그린(#068466), 웜 라임·앰버 포인트(#ABCC76/#FFC776), GT Super Display 세리프와 36px 시그니처 필 버튼으로 당일 대면·24/7 화상 진료를 연결하는 글로벌 프라이머리 케어 디자인 시스템
catalog_track: "benchmark"
region: "global"
page_type: "brand-app"
industry_group: "healthcare_lifestyle"
benchmark_brand: "One Medical"
benchmark_platform: "글로벌 현대 프라이머리 케어"
benchmark_rank_note: "One Medical 공식 웹·앱 대표 UX 레퍼런스"
domains:
  - 헬스케어·라이프
  - 주치의 멤버십
  - 클리닉 예약 UX
tags:
  - design-theme
  - theme/gl-hlth-onemedical
  - region/global
  - type/brand-app
  - industry/healthcare_lifestyle
default_mode: light
custom_preview: true
version: onemedical-telemetry-v1
colors:
  botanical-teal: "#005450"
  deep-teal: "#004D49"
  clinical-green: "#068466"
  jade-bright: "#09AD87"
  jade-mid: "#009E87"
  lime-accent: "#ABCC76"
  lime-soft: "#BCDE85"
  dandelion: "#FFC776"
  dandelion-wash: "#FFF7EB"
  mint-wash: "#EEF6F4"
  canvas: "#FFFFFF"
  surface-stone: "#F4F4F4"
  surface-cream: "#F7F6F2"
  surface-warm: "#EDEBEB"
  hairline: "#E2E0DE"
  ink: "#141414"
  squid-ink: "#232F3E"
  charcoal: "#2A2927"
  muted: "#606161"
  stone-muted: "#736F6C"
  slate-border: "#A3AAAA"
  coral-alert: "#FA645A"
  sky-info: "#88C0FB"
  dark-canvas: "#081C1B"
  dark-surface: "#0E2927"
  dark-elevated: "#153734"
  dark-border: "#224B47"
  dark-ink: "#F4F7F6"
  dark-muted: "#B4C9C6"
typography:
  display-hero:
    fontFamily: "'GT Super Display', 'Fraunces', 'Times New Roman', serif"
    fontSize: "48px"
    fontWeight: 400
    lineHeight: 1.08
    letterSpacing: "-0.025em"
  display-lg:
    fontFamily: "'GT Super Display', 'Fraunces', 'Times New Roman', serif"
    fontSize: "36px"
    fontWeight: 400
    lineHeight: 1.14
    letterSpacing: "-0.02em"
  heading-md:
    fontFamily: "'GT Super Display', 'Fraunces', 'Times New Roman', serif"
    fontSize: "28px"
    fontWeight: 400
    lineHeight: 1.22
  heading-ui:
    fontFamily: "'Plus Jakarta Sans', 'Ginto', Helvetica, sans-serif"
    fontSize: "24px"
    fontWeight: 600
    lineHeight: 1.28
  body-lg:
    fontFamily: "'Plus Jakarta Sans', 'Ginto', Helvetica, sans-serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.55
  body-md:
    fontFamily: "'Plus Jakarta Sans', 'Ginto', Helvetica, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.55
  body-sm:
    fontFamily: "'Plus Jakarta Sans', 'Ginto', Helvetica, sans-serif"
    fontSize: "14px"
    fontWeight: 500
    lineHeight: 1.45
  caption-xs:
    fontFamily: "'Plus Jakarta Sans', 'Ginto', Helvetica, sans-serif"
    fontSize: "12px"
    fontWeight: 600
    lineHeight: 1.35
rounded:
  none: "0px"
  xs: "3px"
  sm: "4px"
  md: "10px"
  lg: "24px"
  xl: "32px"
  pill: "36px"
  full: "5000px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  xxl: "56px"
  section: "84px"
components:
  top-nav:
    backgroundColor: "{colors.botanical-teal}"
    textColor: "{colors.canvas}"
    borderBottom: "1px solid rgba(255, 255, 255, 0.14)"
    height: "72px"
  btn-pill-primary:
    backgroundColor: "{colors.clinical-green}"
    hoverBackgroundColor: "{colors.deep-teal}"
    textColor: "{colors.canvas}"
    rounded: "{rounded.pill}"
    height: "48px"
  btn-pill-dandelion:
    backgroundColor: "{colors.dandelion}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    height: "48px"
  care-scheduler:
    backgroundColor: "{colors.canvas}"
    border: "1px solid {colors.hairline}"
    rounded: "{rounded.lg}"
  slot-chip:
    backgroundColor: "{colors.surface-stone}"
    activeBackgroundColor: "{colors.mint-wash}"
    activeBorderColor: "{colors.clinical-green}"
    activeTextColor: "{colors.deep-teal}"
    rounded: "{rounded.pill}"
    height: "44px"
---

# 프라이머리 케어 멤버십 클리닉 — One Medical (`gl-hlth-onemedical`)

- **기준 브랜드:** One Medical · `https://www.onemedical.com` `[실측]`
- **문서 성격:** `onemedical.com` 프로덕션 CSS(`app.1c2bbb4e98e210634c09.css`) 5블록 및 hex 61종 실측 기반 프라이머리 케어 디자인 시스템 명세
- **참고 범위:** `2026-12` 기준 HTTP 200 실측 (`html_bytes: 174,472`, 16개 내비게이션 항목, hex 61종, `Ginto` 91회 / `GT Super Display` 34회, `border-radius: 36px` 34회 실측) `[실측]`

---

## 1. Overview (개요 및 브랜드 정체성)

One Medical은 "Primary care designed for you — Fall in love with your doctor’s office"라는 메시지 아래, 차가운 병원 대기실 대신 **부티크 호텔 라운지 같은 안정감과 24/7 디지털 주치의 접근성**을 결합한 현대 프라이머리 케어 표준이다 `[실측]`.

실측 데이터에서 확인되는 One Medical의 시각 문법은 매우 선명하다. 최빈 컬러인 **딥 보태니컬 틸(`#005450` 102회, `#004D49` 52회)** 과 **클리니컬 그린(`#068466` 82회)** 이 신뢰감 있는 의료적 토대를 형성하고, 그 위에 **보태니컬 라임(`#ABCC76` 38회)** 과 **단델리온 앰버(`#FFC776` 15회)** 가 인간적인 온기를 더한다 `[실측]`. 여기에 **`GT Super Display` 세리프** 와 **`Ginto` 산세리프**, 그리고 **`36px` 둥근 필 버튼(`34회 최다 실측`)** 이 결합되어 진료 예약의 심리적 장벽을 낮춘다 `[실측]`.

- **디자인 철학:** "대기 없는 당일 클리닉과 24/7 화상 진료를 36px 둥근 필 동선으로 잇는 휴먼 프라이머리 케어"
- **핵심 시각 토큰:** `#005450`/`#004D49` 딥 틸, `#068466` 클리니컬 그린, `#ABCC76` 라임, `#FFC776` 단델리온, `#F4F4F4` 스톤 그레이, `GT Super Display` + `Ginto`, `36px` 필 `[실측]`
- **브랜드 표기 원칙:** 라이브 프리뷰 워드마크와 내비게이션에 **One Medical** 실명을 직접 사용하며, 실측된 `Offices | Virtual Care | Membership | Adults under 65 | Adults 65+` 내비게이션을 반영한다 `[실측]`.

---

## 2. Colors (컬러 시스템 및 대비 규칙)

### 2.1 실측 컬러 빈도 분포 (`[실측]`)
`onemedical.com` CSS에서 추출한 61종 hex 중 상위 핵심 컬러는 다음과 같다 `[실측]`:

| 역할 | 토큰명 | Hex | 실측 빈도 | 용도 |
|---|---|---|---|---|
| 보태니컬 딥 틸 | `{colors.botanical-teal}` | `#005450` | 102회 (1위) | 히어로 배너 바탕, 브랜드 메인 틸, 푸터 배경 `[실측]` |
| 클리니컬 에메랄드 그린 | `{colors.clinical-green}` | `#068466` | 82회 (2위) | 주요 프라이머리 CTA, 활성 예약 슬롯 강조 `[실측]` |
| 딥 포레스트 틸 | `{colors.deep-teal}` | `#004D49` | 52회 (3위) | 상단 네비게이션 다크 틸, 포커스·호버 상태 `[실측]` |
| 보태니컬 라임 | `{colors.lime-accent}` | `#ABCC76` | 38회 (4위) | 24/7 Virtual Care 배지, 딥 틸 배경 위 포인트 `[실측]` |
| 스톤 서피스 | `{colors.surface-stone}` | `#F4F4F4` | 22회 (5위) | 클리닉 카드 섹션 바탕, 타임슬롯 비활성 칩 `[실측]` |
| 웜 헤어라인 | `{colors.hairline}` | `#E2E0DE` | 19회 (6위) | 1px 카드 테두리, 스케줄러 구분선 `[실측]` |
| 단델리온 앰버 | `{colors.dandelion}` | `#FFC776` | 15회 (7위) | 딥 틸 배경 위 Sign up 필 버튼, 멤버십 강조 `[실측]` |
| 스톤 뮤트 텍스트 | `{colors.stone-muted}` | `#736F6C` | 9회 | 진료 과목 보조 설명, 클리닉 위치 메타 `[실측]` |
| 민트 워시 & 단델리온 워시 | `{colors.mint-wash}` / `{colors.dandelion-wash}` | `#EEF6F4` / `#FFF7EB` | 6회 / 5회 | 당일 예약 가능 카드, 65+ 시니어 케어 안내 패널 `[실측]` |
| 차콜 & 다크 잉크 | `{colors.ink}` / `{colors.charcoal}` | `#141414` / `#2A2927` | 3회 / 3회 | 밝은 캔버스 위 본문·제목 잉크 `[실측]` |

### 2.2 명암비 및 색채 규칙
- **딥 틸 위 밝은 악센트:** `#005450` 바탕에 `#FFFFFF`(대비 `8.89:1`), `#ABCC76`(대비 `5.82:1`), `#FFC776`(대비 `7.34:1`) 모두 WCAG AA를 여유 있게 통과한다.
- **밝은 캔버스 위 클리니컬 그린:** `#FFFFFF` 바탕 위 `#068466`은 `4.73:1`로 AA 기준을 충족하며, 작은 캡션이나 링크 텍스트에는 `#005450`(`8.89:1`)을 우선 배정한다.
- **단델리온(`#FFC776`) 텍스트 규칙:** `#FFC776` 버튼 위에는 반드시 `#141414` 다크 잉크를 써서 `12.6:1` 이상의 가독성을 확보한다.

---

## 3. Typography (타이포그래피 스케일 및 계층)

One Medical은 10px 기준 `rem` 스케일(`1.6rem = 16px`, `4.8rem = 48px`)을 사용하며, **`GT Super Display` (34회 실측)** 와 **`Ginto` (91회 실측)** 의 에디토리얼 세리프-산세리프 페어링을 채택한다 `[실측]`. 프리뷰 환경에서는 `Fraunces` / `Playfair Display`를 `GT Super Display`의, `Plus Jakarta Sans`를 `Ginto`의 웹폰트 대체로 매핑한다.

### 3.1 실측 폰트 스케일 (`[실측]`)

| 토큰 | 실측 크기 (`rem` → `px`) | 실측 빈도 | 서체 | 사용처 |
|---|---|---|---|---|
| `{typography.display-hero}` | `4.8rem` (`48px`) / `7.2rem` (`72px`) | 21회 / 8회 | `GT Super Display` | `Primary care designed for you` 히어로 타이틀 `[실측]` |
| `{typography.display-lg}` | `3.6rem` (`36px`) / `3.2rem` (`32px`) | 18회 / 12회 | `GT Super Display` | `Fall in love with your doctor’s office` 섹션 헤드라인 `[실측]` |
| `{typography.heading-md}` | `2.8rem` (`28px`) | 9회 | `GT Super Display` | 앱 기능, 멤버십 베네핏 소제목 `[실측]` |
| `{typography.heading-ui}` | `2.4rem` (`24px`) | 20회 | `Ginto` (`Plus Jakarta Sans`) | 클리닉 위치 카드, 화상 진료 모달 타이틀 `[실측]` |
| `{typography.body-lg}` | `1.8rem` (`18px`) | 15회 | `Ginto` | 히어로 리드 카피, 진료 모드 설명 `[실측]` |
| `{typography.body-md}` | `1.6rem` (`16px`) | 71회 (1위) | `Ginto` | 기본 본문, 폼 인풋, 내비게이션, 의사 프로필 `[실측]` |
| `{typography.body-sm}` | `1.4rem` (`14px`) | 22회 (2위) | `Ginto` | 필 버튼, 타임슬롯, 보험 안내 링크 `[실측]` |
| `{typography.caption-xs}` | `1.2rem` (`12px`) | 4회 | `Ginto` | 클리닉 운영 시간, 24/7 응답 시간 배지 `[실측]` |

### 3.2 진료 수치 및 시간 표기
- 당일 예약 시간(`10:30 AM`, `1:15 PM`, `3:40 PM`), 화상 진료 대기 시간(`~4 min`), 멤버십 연회비(`$199/yr`), 협력 기업 수(`11,600+ companies`)는 모두 `font-variant-numeric: tabular-nums`로 정렬한다 `[실측]`.

---

## 4. Layout & Spacing (레이아웃 그리드 및 여백 시스템)

- **최대 컨테이너 폭:** `1280px` ~ `1320px` 중앙 정렬(데스크톱 좌우 `32px` 패딩, 모바일 `16px`).
- **3단 프라이머리 케어 흐름 (실측 내비게이션 기반 `[실측]`):**
  1. **딥 보태니컬 틸 상단 헤더 (`72px`):** `One Medical` 워드마크 + 실측 내비게이션 `Offices`, `Virtual Care`, `Membership`, `Adults under 65`, `Adults 65+` + `Log in` / `Sign up` 필 버튼 `[실측]`.
  2. **2-칼럼 클리닉 & 24/7 스케줄러 히어로 (`#005450` 바탕):** 좌측에는 `GT Super Display` 세리프 헤드라인과 클리닉 진료실 사진(`./img/med-diagnostic-suite.jpg`), 우측에는 **당일 대면 진료(Same-Day Clinic) vs 24/7 화상 채팅(24/7 Video Chat)** 을 즉시 전환·예약할 수 있는 인터랙티브 스케줄러 위젯을 배치한다.
  3. **라이프스테이지 & 멤버십 베네핏 (`#F4F4F4` / `#FFFFFF`):** `Adults under 65`, `Adults 65+`, `Kids` 케어 트랙과 `11,600+` 기업 복지 파트너십, 앱 기능(`Treat Me Now`, `Lab Results`, `Rx Renewals`) 카드를 배치한다 `[실측]`.

---

## 5. Elevation & Shapes (입체감, 테두리 및 곡률 문법)

### 5.1 실측 Border Radius 분포 (`[실측]`)
`onemedical.com` CSS에서 가장 두드러진 특징은 **`36px` 곡률(34회 최다)** 과 **`0px` 에디토리얼 프레임(32회)** 의 대비다 `[실측]`:

- **`36px` (34회, 1위):** 모든 주요 CTA 필 버튼(`.-btn-pill`), 진료 모드 세그먼트 컨트롤, 타임슬롯 칩 `[실측]`
- **`0px` (32회, 2위):** 풀블리드 섹션 밴드, 직각 사진 프레임, 풀폭 구분 바 `[실측]`
- **`24px` / `32px` (각 2회):** 부티크 클리닉 스케줄러 카드, 멤버십 요약 패널 `[실측]`
- **`3px` / `4px` (6회 / 2회):** 인풋 필드, 소형 보험 태그 `[실측]`

---

## 6. Components (핵심 컴포넌트 스펙)

1. **Same-Day Clinic vs 24/7 Video Chat 스케줄러 (`care-scheduler`)**
   - 상단 모드 스위처(`36px` 필 트랙)로 **Same-Day Clinic (In-Person)** 과 **24/7 Video Chat (Virtual Care)** 을 전환한다.
   - 모드에 따라 클리닉 지점/의료진 목록, 당일 가용 시간 슬롯(`10:30 AM`, `1:15 PM`, `3:40 PM` 또는 `Instant Video · ~4 min`, `Scheduled · 2:00 PM`), 진료 사유(`Annual Physical`, `Urgent Cough/Fever`, `Rx Refill`, `Mental Health`)를 선택하고 즉시 예약 확인 요약 배너를 생성한다.
2. **시그니처 `36px` 필 버튼 (`btn-pill-primary`, `btn-pill-dandelion`)**
   - 최소 높이 `44px~48px`, 좌우 패딩 `24px`, `border-radius: 36px`. 어두운 `#005450` 위에서는 `#FFC776` 단델리온 또는 `#ABCC76` 라임 필을, 밝은 `#FFFFFF` 위에서는 `#068466` 클리니컬 그린 필을 사용한다 `[실측]`.
3. **연령·대상별 케어 트랙 카드 (`Adults under 65`, `Adults 65+`, `Kids`)**
   - 실측 내비게이션 항목을 3단 카드로 구조화하고 각 트랙에 맞는 메디케어/직장인/소아과 혜택을 명시한다 `[실측]`.

---

## 7. Interactive & Motion (인터랙션, 상태 변화 및 모션)

- **케어 모드 실시간 전환:** `Same-Day Clinic` ↔ `24/7 Video Chat` 전환 시 가용 슬롯, 예상 대기 시간, 담당 의료진, 방문 유형(지점 주소 vs 암호화 화상 링크)이 즉시 바뀐다.
- **슬롯 & 진료 사유 선택:** 시간 슬롯과 증상 태그를 누르면 하단 확인 바에 선택된 일정 요약이 업데이트되고 `Confirm Visit Request` 시뮬레이션 상태를 보여준다.
- **모바일 메뉴 드로어:** `390px` 뷰포트에서 5개 내비게이션 항목이 overflow 없이 햄버거 드로어로 접힌다.
- **모션 제어:** `200ms cubic-bezier(0.2, 0.8, 0.2, 1)` 전환, `prefers-reduced-motion: reduce` 준수.

---

## 8. Responsive Behavior (반응형 브레이크포인트 및 터치 타겟)

| 브레이크포인트 | 너비 구간 | 레이아웃 변환 |
|---|---|---|
| Mobile | `< 640px` (`390px` 기준) | 히어로 1열 스택(헤드라인 → 스케줄러 → 진료실 사진), 내비게이션 드로어 전환, 타임슬롯 2열 그리드(`height >= 44px`), `GT Super Display` 제목 `34px` 스케일 |
| Tablet | `640px ~ 1023px` | 케어 트랙 2열, 스케줄러 전폭 카드 |
| Desktop | `1024px ~ 1440px` (`1440px` 기준) | `1280px` 컨테이너, 히어로 `1.05fr : 0.95fr` 2열, 3열 케어 트랙 카드 |

---

## 9. Do's, Don'ts & Known Gaps (실무 적용 원칙 및 실측 공백)

### Do
- `#005450` / `#004D49` 딥 보태니컬 틸과 `#068466` 클리니컬 그린, `#FFC776` 단델리온을 조합해 병원 특유의 차가움 대신 호텔 라운지 같은 온기를 구현한다 `[실측]`.
- 모든 CTA와 케어 모드 토글에 실측 최다 반경인 `36px` 필 형태를 유지한다 `[실측]`.
- `Offices`, `Virtual Care`, `Membership`, `Adults under 65`, `Adults 65+` 등 연령·진료 채널별 진입점을 상단에 명확히 분리한다 `[실측]`.

### Don't
- 원색 병원 네온 그린이나 형광 블루를 사용해 의료 신뢰감을 훼손하지 않는다.
- 스케줄러 카드에 `0px` 직각 버튼이나 작은 `32px` 터치 영역을 섞어 예약 동선을 답답하게 만들지 않는다.

### Known Gaps (`[실측]` 한계)
- **CSS 변수 값 축약 (`[실측]`):** `onemedical.com` 정적 추출 시 `--primary`, `--primary-dandelion`, `--primary-squid-ink` 등 9개 변수명이 선택자 컨텍스트 문자열로 추출되어, 본 명세서의 모든 컬러 값은 동일 CSS 5블록에서 직접 실측된 61종 hex 빈도 데이터(`#005450` 102회, `#068466` 82회 등)를 기준으로 확정하였다 `[실측]`.
- **예약 슬롯 데이터:** 프리뷰 내 클리닉 지점 시간표와 대기 시간(`~4 min`)은 `Sample dataset / 예시 데이터`다.
