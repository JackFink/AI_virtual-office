---
id: wardogs
name: 워독스 · 전술 FPS 브리핑
tagline: 256km² 등고선 전술 지도, 3대 진영 브리핑, 병종 장비 도감을 결합한 밀리터리 게임 쇼케이스 테마
domains:
  - 게임 쇼케이스
  - 전술 지도 HUD
  - 병기·진영 도감
tags:
  - design-theme
  - theme/wardogs
  - tactical-fps
default_mode: dark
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

# 워독스 · 전술 FPS 브리핑 (`wardogs`)

1층 공통 기준: [SKILL/DESIGN.md](../DESIGN.md) · 이전 출처: `작업물/wardogs/` → 2층 디자인 테마로 승격 통합

## 핵심 분위기
대규모 전술 FPS 게임 공식 브리핑 사이트처럼 **압도적인 대형 타이포그래피와 실제로 클릭해 통제 구역(`2×2km Control Zone`)을 재배치하는 전술 등고선 계기판**을 결합한 다크 쇼케이스 스타일입니다.

## 6가지 디자인 축
1. **색과 질감:** 딥 슬레이트 다크 기본(`#0F172A` / `#1E293B`) 위에 고대비 전술 블루(`#3B82F6`, 버튼 `#2563EB`)와 교전 활성 그린(`#34D399`), 경고 레드(`#F87171`)를 배치합니다.
2. **글꼴:** 초대형 영문 타이틀·지표 수치에 `Archivo Black`, 한글 전술 설명·제원표에 `Pretendard`를 적용합니다.
3. **모서리와 테두리:** 전술 패널 `16px`, 컨트롤 버튼 `10px`, `1px solid #334155` 정밀 구획선으로 다크 배경 위 패널 경계를 명확히 분리합니다.
4. **여백과 3단 페이지 구성:**
   - **① 전술 브리핑 홈 (`previews/wardogs.html`):** 대형 히어로 + 인터랙티브 콜키아 256km² 섹터 통제 지도 + 3대 진영 비교 탭 + 병종 장비 도감 + 웹/모바일/분할 3모드 지원.
   - **② 진영·병기 도감 목록 (`previews/wardogs-category.html`):** 기갑·항공·보병·건설 병종별 필터, 키워드 검색 및 4상태 검증.
   - **③ 섹터·진영 상세 브리핑 (`previews/wardogs-detail.html`):** 진영별 교리(`Lonestar · Valkyra · Manticore`), 현금 경제 로드아웃 시뮬레이터 및 전장 키비주얼 상세.
5. **입체감:** 그라데이션·네온 글로우를 전면 배제하고 명도 단계와 `1px` 보더만으로 계기판 위계를 구성합니다.
6. **모션 성격:** 섹터 클릭 시 통제 구역 박스와 점령 수치가 즉시 갱신되는 `120ms ease-out` 전술 스냅 피드백.
