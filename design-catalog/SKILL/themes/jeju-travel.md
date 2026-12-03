---
id: jeju-travel
name: 오름 · 동선 여행 앱
tagline: 인터랙티브 권역 동선 SVG 지도, Day 코스 빌더, 라운드 카드 기반의 여행·모바일 큐레이션 테마
domains:
  - 여행·로컬
  - 지도·동선 앱
  - 숙소 큐레이션
tags:
  - design-theme
  - theme/jeju-travel
  - travel-app
default_mode: light
custom_preview: true
font_display: "\"Archivo Black\", Pretendard, sans-serif"
font_body: Pretendard, -apple-system, BlinkMacSystemFont, sans-serif
radius_card: 16px
radius_btn: 10px
border_width: 1px
shadow_card: none
light_bg_base: "#FFFFFF"
light_bg_subtle: "#F8FAFC"
light_text_main: "#0F172A"
light_text_muted: "#64748B"
light_border: "#E2E8F0"
light_primary: "#2563EB"
dark_bg_base: "#0F172A"
dark_bg_subtle: "#1E293B"
dark_text_main: "#F8FAFC"
dark_text_muted: "#94A3B8"
dark_border: "#334155"
dark_primary: "#3B82F6"
---

# 오름 · 동선 여행 앱 (`jeju-travel`)

1층 공통 기준: [SKILL/DESIGN.md](../DESIGN.md) · 이전 출처: `작업물/jeju-travel/` → 2층 디자인 테마로 승격 통합

## 핵심 분위기
지도와 여행지 화보 카드를 한 화면에서 조작하며 **Day 1 · Day 2 이동 동선을 직접 연결·편집하는 인터랙티브 로컬 여행 큐레이션 앱** 스타일입니다.

## 6가지 디자인 축
1. **색과 질감:** 밝은 여백(`#FFFFFF` / `#F8FAFC`) 위에 바다·하늘을 연상시키는 코발트 동선 폴리라인(`#2563EB`)과 자연 사진 색감이 돋보이도록 무채색 UI 크롬을 유지합니다.
2. **글꼴:** 영문 브랜드(`ORUM`)와 동선 순번에 `Archivo Black`, 한글 장소명·권역 설명에 `Pretendard`(`letter-spacing: -0.02em`)를 조합합니다.
3. **모서리와 테두리:** 지도·장소 카드 `16px`, 버튼·칩 `10px`, 바텀시트 `20px`, 권역 알약 배지 `9999px` 및 `1px solid #E2E8F0` 경계선.
4. **여백과 3단 페이지 구성:**
   - **① 동선 빌더 홈 (`previews/jeju-travel.html`):** 좌측 스티키 5대 권역 SVG 동선 지도·내 코스 패널 + 우측 관광지·감성 숙소 피드 + 웹/모바일/분할 3모드 지원.
   - **② 권역별 명소·숙소 목록 (`previews/jeju-travel-category.html`):** 동부·서부·한라산·남부 권역 필터, 관광지/숙소 유형 필터 및 4상태 검증.
   - **③ 장소 상세 (`previews/jeju-travel-detail.html`):** 유네스코 자연유산·스테이 화보 상세, 소요 시간·인근 연계 동선 안내 및 즉시 코스 추가.
5. **입체감:** 기본 카드는 평면(`shadow: none`), 상세 바텀시트·모달에만 `0 8px 24px rgba(15, 23, 42, 0.08)` 플로팅 그림자 적용.
6. **모션 성격:** 코스 추가 시 SVG 동선 폴리라인 즉시 연결, 버튼 탭 `scale(0.97)`(`120ms ease-out`).
