---
id: thehyundaiseoul
name: 더현대 서울 · 리테일 랜드마크
tagline: 퓨어 블랙 GNB, Playfair 세리프 타이틀, 화이트·웜그레이·블랙 교차 구획과 보태니컬·골드 포인트의 플래그십 백화점 테마
domains:
  - 플래그십 백화점·복합몰
  - 공간·전시 큐레이션
  - 럭셔리 리테일·팝업
  - 브랜드 아카이브
tags:
  - design-theme
  - theme/thehyundaiseoul
custom_preview: true
default_mode: light
font_display: "\"Playfair Display\", \"Montserrat\", \"Pretendard\", serif"
font_body: Pretendard, -apple-system, sans-serif
radius_card: 12px
radius_btn: 9999px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F5F5F5"
light_text_main: "#000000"
light_text_muted: "#4D4D4D"
light_border: "#E0E0E0"
light_primary: "#000000"
dark_bg_base: "#0A0A0A"
dark_bg_subtle: "#1A1A1A"
dark_text_main: "#FFFFFF"
dark_text_muted: "#CCCCCC"
dark_border: "#2D2D2D"
dark_primary: "#C4A962"
---

# 더현대 서울 · 리테일 랜드마크 (`thehyundaiseoul`)

1층 공통 기준: [SKILL/DESIGN.md](../DESIGN.md) · 레퍼런스 분석 출처: `https://thehyundaiseoul.ehyundai.com/` 실측 디자인 토큰

## 핵심 분위기
`미래를 향한 울림(Sound of the Future)`을 주제로 한 미래형 플래그십 백화점 스타일입니다. **순수 블랙(`#000000`) 상단 GNB와 다크 스페셜 존, 밝은 `#F5F5F5` · `#FFFFFF` 에디토리얼 섹션의 극적인 명암 교차**, 우아한 영문 세리프(`Playfair Display`), 실내 정원(사운즈 포레스트)의 보태니컬 그린 및 샴페인 골드(`#C4A962`) 포인트가 결합됩니다.

## 6가지 디자인 축
1. **색과 질감 (`thd-*` 토큰 체계):**
   - 순수 블랙(`#000000`) GNB · 브랜드 철학 · `Special Place` 섹션 + 다크 차콜 푸터(`#1A1A1A`)와 화이트(`#FFFFFF`) · 라이트 그레이(`#F5F5F5`) 에디토리얼 구획을 교차 배치해 리듬감을 형성합니다.
   - 강조 포인트는 **보태니컬 포레스트 그린**(`#166534` 라이트 / `#4ADE80` 다크 인디케이터)과 **샴페인 골드(`#C4A962`)**로 절제해 사용합니다.
2. **글꼴 조합:**
   - 섹션 대제목(`Issue Diary`, `Special Place`, `Maker · Store · Walk`): **`Playfair Display`** (`30px ~ 48px`, Bold/SemiBold)
   - 워드마크 · 영문 캡션 · 층수(`B2 ~ 6F`, `01 / 02`): **`Montserrat`**
   - 국문 본문 및 안내 정보: **`Pretendard`** (`#000000` 본문, `#4D4D4D` 보조 텍스트로 WCAG AAA 명암비 확보)
3. **모서리와 테두리:**
   - 화보 카드와 공간 슬라이드 프레임은 부드러운 **`12px ~ 16px` 라운드 모서리**, 주요 액션 CTA(`더 많은 콘텐츠 보기 ›`, `Follow ›`)는 **`9999px` 필(Pill) 버튼**(단, 검수 시 모서리 배경 비침이 없도록 충분한 좌우 패딩 `24px` 확보) 또는 정제된 `8px` 컨트롤을 사용합니다.
4. **여백과 시그니처 구성:**
   - **전폭 건축 히어로 + 우측 영업시간 요약 위젯(`월~목 10:30~20:00 / 금~일 10:30~20:30 / 식당가 10:30~22:00`)**
   - **`Issue Diary` 비대칭 다이애고널 스플릿 카드 + 우측 `POP UP CALENDAR` 월간 캘린더**
   - **블랙 아웃라인·솔리드 타이포그래피 마키(`Global Standard · Human Technology · Revolution · Future · Seoul`)**
   - **`EditDePt` 3열 에디토리얼(`Maker · Store · Walk`) & `Special Place`(`Sounds Forest` 등) 와이드 쇼케이스**
5. **입체감:** 카드 그림자를 배제하고 섹션 배경색 전환(`#000000 ↔ #F5F5F5 ↔ #FFFFFF`)과 건축·공간 사진의 개방감으로 깊이감을 만듭니다.
6. **모션 성격:** 슬라이드 전환 및 카드 호버 시 `240ms cubic-bezier(0.22, 1, 0.36, 1)`의 여유롭고 정숙한 감속 모션을 적용합니다.

## 6페이지 쇼룸 구성 (`SKILL/themes/previews/thehyundaiseoul*.html`)
- `thehyundaiseoul.html`: 메인 플래그십 쇼케이스 (건축 히어로 + 영업시간 위젯 + `Issue Diary` & 인터랙티브 `POP UP CALENDAR` + 브랜드 마키 + `EditDePt` 3열 큐레이션 + `Special Place` 슬라이더)
- `thehyundaiseoul-category.html`: `Store` 층별(`6F ~ B2`) · 카테고리별 입점 브랜드 & 미식(Tasty Seoul) 디렉토리 (4가지 UI 상태 검증 포함)
- `thehyundaiseoul-detail.html`: `Iconic & Pop-up` 아이코닉 공간(`5F 사운즈 포레스트`, `3F 워터폴 가든`, `6F ALT.1`, `B2 위클리 팝업`) 상세 도슨트 및 관람 안내
- `thehyundaiseoul-culture.html`: `Art & CULTURE` 6층 `CH 1985` 문화살롱 원데이 클래스 및 `ALT.1` 전시 관람 예약 페이지 (4가지 UI 상태 검증 포함)
- `thehyundaiseoul-editorial.html`: `EditDePt` 디지털 매거진(`Maker` · `Store` · `Walk`) 장문 인터뷰·산책 코스 아티클 상세 페이지
- `thehyundaiseoul-company.html`: `About` 지점 및 운영법인(`(주)현대백화점`) 회사소개 — 기업·지점 기본정보 표, 공간 철학, 편의시설, 여의대로 108 오시는 길 약도 및 공식 연락처
