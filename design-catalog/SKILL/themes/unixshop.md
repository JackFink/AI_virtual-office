---
id: unixshop
name: 유닉스 쇼룸 커머스
tagline: 전폭 히어로 슬라이더, 스튜디오 그레이(#F4F4F4) 1:1 상품 진열, 에디토리얼 화보가 결합된 D2C 가전·뷰티 공식몰 스타일
domains:
  - D2C 공식몰
  - 뷰티·가전
  - 쇼룸
  - 브랜드 커머스
tags:
  - design-theme
  - theme/unixshop
  - d2c-commerce
default_mode: light
custom_preview: true
font_display: "\"Poppins\", Pretendard, -apple-system, sans-serif"
font_body: Pretendard, -apple-system, BlinkMacSystemFont, sans-serif
radius_card: 0px
radius_btn: 2px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F4F4F4"
light_text_main: "#151515"
light_text_muted: "#545454"
light_border: "#E5E5E5"
light_primary: "#151515"
dark_bg_base: "#151515"
dark_bg_subtle: "#222222"
dark_text_main: "#F4F4F4"
dark_text_muted: "#A3A3A3"
dark_border: "#333333"
dark_primary: "#0CA4F9"
---

# 유닉스 쇼룸 커머스 (`unixshop`)

1층 공통 기준: [SKILL/DESIGN.md](../DESIGN.md) · 레퍼런스 원본: https://unixshop.co.kr/index.html (`유닉스 | 건강한 아름다움을 위한 헤어케어 솔루션`)

## 핵심 분위기
일반 SaaS 대시보드가 아닌 **매거진형 D2C 브랜드 커머스 쇼룸** 스타일입니다. 순백 바탕(`#FFFFFF`) 위에 전폭 히어로 배너 슬라이더, 무채색 스튜디오 상품 카드(`#F4F4F4`), 좌우 비대칭 에디토리얼 화보(`DISCOVER` · `STYLE LIBRARY` · `CONTENTS`), 엔지니어링 헤리티지 그리드(`BRAND`)를 수직 리듬으로 배치해 제품 조형미와 브랜드 스토리를 동시에 전달합니다.

## 6가지 디자인 축
1. **색과 질감:**
   - **라이트 기본:** 순백 배경(`#FFFFFF`) + 스튜디오 제품 배경·혜택 배너·푸터(`#F4F4F4`) + 상단 프로모션 바·주요 타이포·프로그레스 바(`#151515`, 대비 `18.26:1`) + 보조 설명(`#545454`, `#F4F4F4` 대비 `6.87:1`).
   - **커머스 포인트 컬러:** GNB 핵심 메뉴(`MD PICK`), `[tip]` 배지, 상품 할인율(`20%`, `19%`, `25%`)에만 시안 블루(원본 `#0CA4F9`, 흰 바탕 본문 텍스트 WCAG AA 준수 시 `#0284C7`)를 제한 사용합니다.
   - **다크 섹션 & 다크 모드:** 엔지니어링 기술 소개(`CONTENTS` / `BRAND`) 및 다크 모드 전환 시 딥 차콜(`#151515` / `#222222`)과 시안 블루(`#0CA4F9`)를 결합합니다.
2. **글꼴:** 영문 섹션 헤더(`CATEGORY`, `DISCOVER`, `NEW`, `BEST`, `STYLE LIBRARY`, `CONTENTS`, `BRAND`, `BENEFIT`)와 모델 코드(`UN-W3971`)에 기하학 산세리프 `Poppins` Bold, 한글 상품명·카피에 `Pretendard`(`letter-spacing: -0.04em`)를 사용합니다.
3. **모서리와 테두리:** 히어로·카테고리 타일·`1:1` 상품 썸네일·에디토리얼 화보 모두 **`0px` 완전 직각**, CTA 버튼·탭 컨트롤만 **`0px ~ 2px` 미세 각진 모서리**, 구분선은 `1px solid #E5E5E5` 헤어라인으로 통일합니다.
4. **여백과 필수 페이지 구성요소 (`unixshop.co.kr/index.html` 9단 섹션 구조):**
   - **① 상단 프로모션 바 (`32px`, `#151515`) + 스티키 GNB 헤더:** 슬라이드 공지 티커(닫기 지원), 좌측 워드마크, 중앙 11개 카테고리 메뉴(`MD PICK` 블루 강조 + 호버 서브메뉴), 우측 검색·마이·장바구니 아이콘.
   - **② 전폭 히어로 슬라이더 (`mainBanner`):** 다중 캠페인 슬라이드 전환(좌우 `< >` 화살표, 하단 진행 프로그레스 바, 일시정지 `||/▶` 토글, 중앙·좌측 캠페인 카피 및 직각 `자세히 보기` CTA).
   - **③ `CATEGORY` 4열 비주얼 배너:** `에어샷` · `드라이어` · `고데기` · `액세서리` 가로형 스튜디오 배너 4열 + 하단 한글 라벨.
   - **④ `DISCOVER` 에디토리얼 분할 슬라이더 + 연동 상품 캐러셀:** 좌측 대형 라이프스타일 화보(58%) + 우측 스토리 카피·화살표(42%), 하단 4열 `1:1` `#F4F4F4` 상품 슬라이더 및 **블랙 수평 스크롤 인디케이터 바**.
   - **⑤ `NEW` 와이드 특집 배너 + 3열 신제품 그리드:** 상단 전폭 스튜디오 배너 + 타이틀·`[tip]` 스펙 요약 + 하단 3열 신상품 카드.
   - **⑥ `BEST` 5개 카테고리 언더라인 탭 + 비대칭 룩북 그리드:** `전체 · 에어샷 · 드라이어 · 고데기 · 액세서리` 탭 필터링(`2px solid #151515` 하단 활성 바) + 좌측 2칸 룩북 화보와 우측·하단 베스트 상품 카드(`회원특가` 원형 블랙 배지 포함).
   - **⑦ `STYLE LIBRARY` & `CONTENTS` 교차 에디토리얼 배너:** 좌 이미지·우 텍스트(`STYLE LIBRARY`) 및 좌 텍스트·우 다크 랩 이미지(`CONTENTS`) 교차 배치.
   - **⑧ `BRAND` 3열 헤리티지 & `BENEFIT` 2열 회원 혜택 배너:** R&D·아카이브 3열 정방형 다크 화보 카드 + 적립금·무료배송 2열 `#F4F4F4` 배너.
   - **⑨ `#F4F4F4` 멀티 컬럼 푸터 + 우하단 플로팅 `↑` 탑 버튼 (`44×44px` 원형).**
   - **⑩ 카테고리 목록 페이지 (`previews/unixshop-category.html`):** 좌측 브레드크럼(`HOME / NEW`)·타이틀 + 우측 와이드 라이프스타일 배너 비대칭 헤더, 6열 언더라인 서브탭(`전체·에어샷·드라이어·고데기·액세서리·뷰티/가전`), 가격대·특가 필터 및 정렬 바, 2줄 메타(할인율·판매가 / 모델명·취소선 정가) 4열 `#F4F4F4` 그리드, 최대 3종 스펙 비교하기 모달, 하단 페이지네이션.
   - **⑪ 상품 상세 페이지 (`previews/unixshop-detail.html`):** 좌측 세로 5단 썸네일 스트립(`2px` 활성 테두리) + `1:1` 대형 메인 뷰어, 우측 모델명·찜/공유·추가옵션·수량 스테퍼·실시간 `TOTAL` 합산·`장바구니`/`바로구매` 직각 바이박스, `RELATED PRODUCTS` 4열 연관 상품, 4단 상세 탭(`상세정보` 다크 엔지니어링 화보·제원표 / `유의사항` / `리뷰` / `제품문의`).
   - **⑫ 독립 비교하기 페이지 (`previews/unixshop-compare.html`):** `드라이어·에어샷` / `고데기·스타일러` 제품군 탭 전환, 3열 실시간 모델 선택 드롭다운, 하단 `SPEC` 5개 제원 대조표 및 즉시 장바구니 담기.
   - **⑬ 브랜드 스토리 페이지 (`previews/unixshop-brand.html`):** 사옥 건축 비대칭 헤더(`HOME / 브랜드 / 스토리`), `스토리 · 헤리티지 · 뉴스 · 아카이브` 4탭 전환, 매니페스토 배너 및 `MISSION · VISION · CORE VALUE` 3단 카드.
   - **⑭ 장바구니 · 주문결제 페이지 (`previews/unixshop-checkout.html`):** 품목 선택·수량 조절·삭제, 쿠폰·적립금 실시간 차감 계산기, 배송지 필수 입력 유효성 검증, 결제수단 선택 및 주문 완료 전환.
5. **입체감:** 모든 상품 카드·배너는 완전 평면(`shadow: none`). 플로팅 퀵 탑 버튼과 레이어 모달만 `4px 2px 8px rgba(0, 0, 0, 0.15)` 얕은 그림자를 사용합니다.
6. **모션 성격:** 슬라이더 수평 전환(`360ms cubic-bezier(0.22, 1, 0.36, 1)`), 상품 썸네일 호버 시 미세 스케일(`scale(1.03)`, `240ms ease-out`), 진행률 바 실시간 연동.
