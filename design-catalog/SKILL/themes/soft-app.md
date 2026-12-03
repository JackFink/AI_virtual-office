---
id: soft-app
name: 소프트 클린 앱
tagline: 둥근 카드, 순백 여백, 코발트 블루 포인트의 현대적 모바일·SaaS 앱 스타일
domains:
  - 모바일 앱
  - SaaS
  - 대시보드
tags:
  - design-theme
  - theme/soft-app
default_mode: light
custom_preview: true
font_display: Pretendard, -apple-system, BlinkMacSystemFont, sans-serif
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

# 소프트 클린 앱 (`soft-app`)

1층 공통 기준: [SKILL/DESIGN.md](../DESIGN.md)

## 핵심 분위기
학습 비용 없이 누구나 즉시 조작할 수 있는 정갈하고 친근한 현대적 모바일·SaaS 앱 스타일입니다.

## 6가지 디자인 축
1. **색과 질감:** 라이트 기본(`#FFFFFF` / `#F8FAFC`) + 코발트 블루(`#2563EB`), 다크 전환 시 딥 슬레이트(`#0F172A` / `#1E293B`) + `#3B82F6`.
2. **글꼴:** 제목·본문 모두 `Pretendard` 산세리프 통일 (자간 한글 `-0.02em`, 제목 `-0.03em`).
3. **모서리와 테두리:** 버튼·입력창 `10px`, 카드 `16px`, 바텀시트·모달 `20px`, 배지 `9999px`. 기본 카드는 `1px solid var(--color-border)`.
4. **여백과 배치:** 모바일 좌우 `20px` / 데스크톱 `32px`, 카드 내부 `20px`, 모바일 하단 고정 탭 바(최대 5개) 권장.
5. **입체감:** 기본 카드 그림자 없음, 플로팅 바텀시트·모달만 얕은 그림자(`0 8px 24px rgba(15, 23, 42, 0.08)`).
6. **모션 성격:** 버튼 탭 `scale(0.97)` (`120ms ease-out`), 바텀시트 `250ms cubic-bezier(0.32, 0.72, 0, 1)`.
