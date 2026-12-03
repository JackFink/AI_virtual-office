---
id: neo-brutal
name: 네오 브루탈리즘
tagline: 굵은 검정 테두리, 각진 하드 그림자, 대담한 원색과 물리 스냅의 포스터 스타일
domains:
  - 음악
  - 이벤트
  - 크리에이티브
  - 커뮤니티
tags:
  - design-theme
  - theme/neo-brutal
custom_preview: true
default_mode: light
font_display: "\"Archivo Black\", Pretendard, sans-serif"
font_body: Pretendard, -apple-system, sans-serif
radius_card: 4px
radius_btn: 4px
border_width: 2.5px
shadow_card: "4px 4px 0px #0F172A"
light_bg_base: "#FFFDF5"
light_bg_subtle: "#FEF3C7"
light_text_main: "#0F172A"
light_text_muted: "#334155"
light_border: "#0F172A"
light_primary: "#1D4ED8"
dark_bg_base: "#121212"
dark_bg_subtle: "#1E1E1E"
dark_text_main: "#FAFAFA"
dark_text_muted: "#D4D4D8"
dark_border: "#FAFAFA"
dark_primary: "#FACC15"
---

# 네오 브루탈리즘 (`neo-brutal`)

1층 공통 기준: [SKILL/DESIGN.md](../DESIGN.md)

## 핵심 분위기
인쇄 포스터와 Zine(독립 출판)처럼 **굵은 외곽선, 선명한 원색, 즉각적인 물리 타격감**으로 강한 개성을 드러내는 스타일입니다.

## 6가지 디자인 축
1. **색과 질감:** 밝은 아이보리 바탕(`#FFFDF5`) 위에 짙은 먹선(`#0F172A`), 포인트 카드에 선명한 옐로우(`#FEF3C7`)와 코발트(`#1D4ED8`). *(다크 모드에서는 검정 바탕 + 흰색 2.5px 외곽선 + 옐로우 포인트)*
2. **글꼴:** 압도적으로 굵고 좁은 디스플레이(`Archivo Black`) + 또렷한 고딕 본문(`Pretendard` Medium/SemiBold).
3. **모서리와 테두리:** 각진 `4px` 모서리, **`2.5px solid var(--color-border)`** 굵은 테두리를 모든 카드·버튼·입력창에 일관 적용.
4. **여백과 배치:** 큼직한 블록 구획, 전폭 굵은 구분 띠(Ticker/Banner), 좌측 정렬 대제목과 굵은 태그 라벨.
5. **입체감:** 흐린 그림자 대신 **번짐(blur)이 0인 하드 오프셋 그림자(`4px 4px 0px #0F172A`)** 사용.
6. **모션 성격:** 버튼 클릭 시 그림자 방향으로 실제로 꾹 눌리는 물리 스냅(`transform: translate(3px, 3px); box-shadow: 1px 1px 0px #0F172A;`, `80ms linear`).
