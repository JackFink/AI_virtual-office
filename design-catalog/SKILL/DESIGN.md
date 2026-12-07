---
name: fixed-design-style
description: 1층 공통 품질·접근성·이미지 생성 기준(Single Source of Truth). 실제 시각 분위기(색·글꼴·모서리·그림자·여백·모션)는 2층 SKILL/themes/*.md에서 테마를 선택해 조합합니다.
---

# 공통 디자인 품질 기준 (1층 · Base Quality Contract)

이 문서는 프로젝트의 모든 화면이 **어떤 디자인 테마를 선택하든 공통으로 지켜야 하는 최소 품질·접근성·이미지 규칙**만 정의합니다.
완전히 다른 시각적 분위기(글꼴, 모서리, 테두리, 그림자, 밀도, 모션)는 2층 **`SKILL/themes/*.md`** 파일에서 선택해 적용합니다.

---

## 1. 2층 디자인 아키텍처

```text
SKILL/
├── DESIGN.md                  # 1층: 공통 품질·접근성·이미지 생성·필수 상태 규칙
└── themes/                    # 2층: 완전 다른 느낌의 개별 디자인 테마 (6가지 축 정의)
    ├── soft-app.md            # 코발트 클린 · 둥근 모바일/SaaS 앱
    ├── editorial-mag.md       # 에디토리얼 매거진 · 직각(0px)·명조·넓은 여백
    ├── neo-brutal.md          # 네오 브루탈리즘 · 굵은 검정 테두리·오프셋 하드 그림자
    ├── terminal-lab.md        # 터미널·데이터 랩 · 고정폭 글꼴·고밀도 계기판
    ├── unixshop.md            # 유닉스 쇼룸 커머스 · 스튜디오 그레이(#F4F4F4)·제트 블랙·0~2px 직각 D2C
    ├── jeju-travel.md         # 오름·동선 여행 앱 · 권역 SVG 코스 빌더·라운드 여행 큐레이션
    ├── wardogs.md             # 워독스·전술 FPS 브리핑 · 다크 256km² 전술 지도·진영/병기 도감
    ├── thehyundaiseoul.md     # 더현대 서울 · 퓨어 블랙 GNB·Playfair 세리프·사운즈 포레스트 백화점 쇼룸
    ├── med-clinic.md          # 세린 메디컬 · 클리니컬 딥 틸(#0F766E)·진료예약·종합검진 헬스케어
    ├── fintech-wealth.md      # 베리디안 웰스 · 브리티시 에메랄드(#064E3B)·라임스톤·PB 자산관리
    ├── luxury-stay.md         # 설악 유림 리조트 · 딥 에스프레소 타우프(#181512)·객실 컨시어지·다이닝
    ├── ev-mobility.md         # 에어로브이 모빌리티 · 아노다이징 실버(#F4F6F8)·트림/주행거리 컨피규레이터
    ├── lando-motorsport.md    # 키네틱 모터스포츠 · 카본(#111112)·네온 라임(#D2FF00) Awwwards SOTY 벤치마크
    ├── igloo-glacial.md       # 아크틱 스페이셜 3D · 딥 슬레이트(#141820)·실버 프로스트 Awwwards SOTY 벤치마크
    ├── opal-hardware.md       # 매크로 하드웨어 랜딩 · 순백(#FFFFFF)·세이프티 옐로우(#FFDB01) Awwwards SOTD 벤치마크
    ├── plusx-bxgrid.md        # 모듈러 BX 그리드 · 1px 직교좌표(+) 무채색 Awwwards SOTD · GDWEB 1위 벤치마크
    ├── simpac-industrial.md   # 하이엔드 인더스트리얼 · 건메탈(#111317)·브러시드 스틸 SIMPAC B2B 제조
    ├── toss-mobbin-ux.md      # 하이 유틸리티 클린 UX · 쿨 미스트(#F2F4F6)·비비드 블루(#1B64DA) 앱·웹 UX 벤치마크
    ├── ai-venture.md          # Anthropic (Claude) · 웜 페이퍼(#FAF9F5)·차콜(#141413)·테라코타 AI 연구소
    ├── mistral-ai.md          # 유러피언 엠버 워크숍 · 파치먼트(#FBFBF8)·엠버 오렌지(#C23B06) Mistral 벤치마크
    ├── perplexity-ai.md       # 리서치 터미널 · 알라바스터(#FDFBFA)·딥 틸(#016A71) Perplexity 벤치마크
    └── _template.md           # 새 테마 추가용 표준 템플릿
```

### 테마 선택 규칙
- 사용자가 특정 테마를 지정하면 **`SKILL/DESIGN.md`(1층) + `SKILL/themes/<테마>.md`(2층)**을 함께 읽고 적용합니다.
- 지정이 없으면 기본값으로 [soft-app.md](./themes/soft-app.md)를 사용합니다.
- 테마 파일에 정의되지 않은 임의 HEX 색상이나 가짜 수치·후기·Lorem ipsum은 사용하지 않습니다.

---

## 2. 승인된 2층 디자인 테마 목록

| 테마 파일 | 테마명 | 핵심 인상 (6축 요약) | 추천 도메인 |
| :--- | :--- | :--- | :--- |
| [soft-app.md](./themes/soft-app.md) | **소프트 클린 앱** | 둥근 `16px` 카드 · `Pretendard` · 코발트 `#2563EB` · 부드러운 스프링 | 모바일 앱, SaaS, 대시보드 |
| [editorial-mag.md](./themes/editorial-mag.md) | **에디토리얼 매거진** | 직각 `0px` · 명조(Serif) 제목 · 얇은 `1px` 선 · 넓은 화보 여백 | 여행, 매거진, 브랜드 스토리 |
| [neo-brutal.md](./themes/neo-brutal.md) | **네오 브루탈리즘** | 굵은 `2.5px` 먹선 · 오프셋 그림자(`4px 4px 0`) · 원색 포인트 · 스냅 눌림 | 음악, 이벤트, 크리에이티브, 포스터 |
| [terminal-lab.md](./themes/terminal-lab.md) | **터미널 · 데이터 랩** | 고정폭 `JetBrains Mono` · `4px` 각진 패널 · 촘촘한 데이터 밀도 · 앰버 포인트 | 게임 전술, 주식·금융, 개발 도구 |
| [unixshop.md](./themes/unixshop.md) | **유닉스 쇼룸 커머스** | 직각 `0px` 카드 · `2px` 버튼 · 스튜디오 그레이 `#F4F4F4` · 제트 블랙 `#151515` · `Poppins` | D2C 공식몰, 뷰티·가전 쇼룸, 브랜드 커머스 |
| [jeju-travel.md](./themes/jeju-travel.md) | **오름 · 동선 여행 앱** | 권역 SVG 동선 지도 · Day 코스 빌더 · `16px` 라운드 카드 · 코발트 `#2563EB` | 여행·로컬, 지도·동선 앱, 숙소 큐레이션 |
| [wardogs.md](./themes/wardogs.md) | **워독스 · 전술 FPS 브리핑** | 다크 `#0F172A` · `Archivo Black` · 256km² 전술 등고선 지도 · 진영·병기 도감 | 게임 쇼케이스, 전술 지도 HUD, 병기 도감 |
| [thehyundaiseoul.md](./themes/thehyundaiseoul.md) | **더현대 서울 · 리테일 랜드마크** | 블랙 `#000000` GNB · `Playfair Display` 세리프 · `#F5F5F5`/`#FAF8F3` 교차 구획 · 보태니컬·골드 `#C4A962` | 플래그십 백화점, 복합몰, 공간·전시 큐레이션 |
| [med-clinic.md](./themes/med-clinic.md) | **세린 메디컬 · 스마트 클리닉** | 클리니컬 틸 `#0F766E` · 소프트 민트 `#F0FDFA` · `Plus Jakarta Sans` · 진료과·대기현황 보드 | 대학병원, 전문클리닉, 디지털 헬스케어 |
| [fintech-wealth.md](./themes/fintech-wealth.md) | **베리디안 · 프라이빗 웰스** | 브리티시 에메랄드 `#064E3B` · 웜 라임스톤 `#FAF9F6` · `Cormorant Garamond` · 자산배분 시뮬레이터 | 프라이빗 뱅킹, 핀테크, 법률·세무 컨설팅 |
| [luxury-stay.md](./themes/luxury-stay.md) | **설악 유림 · 생추어리 리조트** | 딥 타우프 `#181512` · 웜 리넨 `#F5F0EB` · `Noto Serif KR` · 체크인·객실 컨시어지 | 럭셔리 호텔·리조트, 파인다이닝, 스파 |
| [ev-mobility.md](./themes/ev-mobility.md) | **에어로브이 · 모빌리티 테크** | 아노다이징 실버 `#F4F6F8` · 카본 `#0B0F17` · `Space Grotesk` · 실시간 주행거리 컨피규레이터 | 전기차·자율주행, 로보틱스, 산업 하드웨어 |
| [lando-motorsport.md](./themes/lando-motorsport.md) | **키네틱 모터스포츠** | 카본 `#111112` · 일렉트릭 라임 `#D2FF00` · `Barlow Condensed` · On/Off-Track 이중 서사 | 모터스포츠, 스포츠·크리에이터, Awwwards 2025 SOTY 벤치마크 |
| [igloo-glacial.md](./themes/igloo-glacial.md) | **아크틱 스페이셜 3D** | 딥 슬레이트 `#141820` · 실버 프로스트 `#B6BAC5` · `Space Grotesk` · 코너 좌표 타이포 | 3D 웹, 디지털 아트, Awwwards 2024 SOTY 벤치마크 |
| [opal-hardware.md](./themes/opal-hardware.md) | **매크로 하드웨어 랜딩** | 순백 `#FFFFFF` · 세이프티 옐로우 `#FFDB01` · `Plus Jakarta Sans` · 레이어 분해(Teardown) 탭 | 컨슈머 하드웨어, 테크 제품 쇼룸, Awwwards SOTD 벤치마크 |
| [plusx-bxgrid.md](./themes/plusx-bxgrid.md) | **모듈러 BX 그리드** | 퓨어 화이트 `#FFFFFF` · 먹색 `#0A0A0A` · `0px` 직각 · `+` 직교좌표 블루프린트 | 브랜드 에이전시, 디자인 시스템, GDWEB 1위 벤치마크 |
| [simpac-industrial.md](./themes/simpac-industrial.md) | **SIMPAC · 하이엔드 인더스트리얼** | 건메탈 `#111317` · 브러시드 스틸 `#E2E8F0` · 세이프티 오렌지 `#C2410C` · `Archivo` | B2B 중공업·스마트 팩토리, 프레스 제조 |
| [toss-mobbin-ux.md](./themes/toss-mobbin-ux.md) | **하이 유틸리티 클린 UX** | 쿨 미스트 `#F2F4F6` · 순백 `#FFFFFF` `20px` 아일랜드 · 블루 `#1B64DA` · 원-포커스 카피 | 핀테크·생활 앱, 고사용성 SaaS, Mobbin 패턴 벤치마크 |
| [ai-venture.md](./themes/ai-venture.md) | **Anthropic · Claude** | 웜 페이퍼 `#FAF9F5` · 차콜 잉크 `#141413` · 테라코타 `#CC785C` · 세리프 저널 | Anthropic 연구소, Claude 제품·안전성 소개 |
| [mistral-ai.md](./themes/mistral-ai.md) | **유러피언 엠버 워크숍** | 파치먼트 `#FBFBF8` · 엠버 오렌지 `#C23B06` · `0px` 직각 · 5단 스펙트럼 밴드 | 오픈웨이트 AI, 유럽형 워크숍, 개발자 모델 플랫폼 |
| [perplexity-ai.md](./themes/perplexity-ai.md) | **리서치 터미널** | 알라바스터 `#FDFBFA` · 딥 리서치 틸 `#016A71` · 출처 배지 `[1]` · `Figtree` | AI 검색·리서치 에이전트, 학술 탐색 터미널 |

---

## 3. 모든 테마 공통 불변 규칙 (품질·접근성)

1. **명도 대비 (WCAG AA):** 본문 텍스트 `4.5:1` 이상, 대형 제목(24px+ 또는 18.66px Bold+) `3.0:1` 이상.
2. **여백 그리드:** 모든 여백은 `4px` 배수(`4, 8, 12, 16, 20, 24, 32, 48, 64px`)만 사용.
3. **터치 영역:** 클릭·터치 가능한 모든 버튼·링크·탭은 최소 `44×44px` 확보.
4. **단일 강조 행동:** 한 화면(뷰포트)에 Primary CTA 버튼은 **최대 1개**만 배치.
5. **반응형 무결성:** 데스크톱(`1440×900`)과 모바일(`390×844`) 모두 가로 스크롤(`overflow`) `0`.
6. **모션 접근성:** OS `prefers-reduced-motion: reduce` 설정 시 불필요한 자동 애니메이션 중단(단, 사용자 조작 피드백은 정상 동작).
7. **금지 사항:** 보라→파랑 AI 전형 그라데이션, 네온 글로우, 이모지 섹션 표기, 순서 없는 01/02/03 번호, 지어낸 후기·평점·수치.

---

## 4. 이미지 및 시각 에셋 생성 규칙 (Image & Visual Asset Policy)

화면 구현 시 실사 사진, 히어로 비주얼, 썸네일 등 **이미지가 필요한 영역**에는 외부 임시 링크나 빈 회색 플레이스홀더를 두지 않고 아래 규칙을 따릅니다.

- **직접 생성 원칙:** 이미지 생성 도구(`image-generator` 등)로 화면 목적과 선택한 2층 테마 분위기에 맞는 이미지를 직접 생성하여 삽입한다.
- **저장 경로 및 참조:** 생성된 이미지는 해당 페이지 폴더 하위의 `img/` 디렉터리(예: `./img/hero.jpg`)에 저장하고 상대 경로로 연결한다.
- **레이아웃 규격:** 고정 비율(`aspect-ratio`), `object-fit: cover`, 테마에 맞는 모서리·테두리를 적용해 로딩 중 레이아웃 흔들림(CLS)을 방지한다.
- **품질 검수 및 재생성:** 생성 직후 이미지를 직접 열어 실제 브랜드 유사 로고, 깨진 글자, 어색한 손가락·인물 비율이 없는지 확인하고 문제가 있으면 즉시 재생성한다.
- **AI 생성 표기 의무:** AI로 생성한 모든 이미지는 `alt` 속성과 화면 내 캡션(또는 출처 안내)에 **"AI 생성"** 표기를 반드시 포함하며, 생성 도구가 남긴 워터마크를 임의로 삭제하지 않는다.

---

## 5. 필수 상태 구현 체크리스트 (작업 완료 전 자가 점검)

- [ ] **테마 적용:** 선택한 2층 테마(`SKILL/themes/*.md`)의 6가지 축(색·글꼴·모서리·여백·입체감·모션)을 일관되게 적용했는가?
- [ ] **대비·여백·터치:** 대비 4.5:1 이상, 4px 배수 여백, 44px 이상 터치 영역을 준수했는가?
- [ ] **이미지 에셋:** 필요한 이미지를 직접 생성해 `img/`에 저장하고 검수 및 `"AI 생성"` 표기를 완료했는가?
- [ ] **로딩 상태:** 데이터 로딩 중 레이아웃이 깨지지 않는 스켈레톤(Skeleton) UI가 있는가?
- [ ] **빈 화면 (Empty State):** 데이터가 0건일 때 안내 문구 + 행동 유도 버튼이 표시되는가?
- [ ] **에러 상태:** 요청 실패 시 원인 안내와 `다시 시도` 버튼을 제공하는가?
- [ ] **반응형 점검:** `SKILL/ai-design-review/files/check_page.py`로 1440px·390px 캡처를 확인했는가?
