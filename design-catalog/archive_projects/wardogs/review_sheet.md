# 검수 판정표 — WARDOGS (워독스) 소개 페이지

## 기본 정보
- **대상 파일:** `wardogs/index.html`
- **설계서:** `wardogs/brief.md`
- **검수 명령:** `uv run --with playwright --with pillow python ai-design-review/files/check_page.py wardogs/index.html wardogs/review_shots`

## 1단계. 자동 점검 결과 (키 비주얼 추가 후 최종)
| 구분 | overflow | errors | lowContrast | shots | height |
|---|---:|---:|---:|---:|---:|
| 데스크톱 (1440×900) | 0 | 0 | 0 | 5 | 4328px |
| 휴대폰 (390×844) | 0 | 0 | 0 | 9 | 7287px |

- 콜키아 전장 키 비주얼(`./img/kolchia-keyvisual.jpg`) 생성·삽입 완료: 로고·깨진 글자·왜곡 없음 확인, `aspect-ratio: 16/9`·`object-fit: cover`·`1px solid var(--color-border)` 적용, `alt` 및 화면 캡션에 `"AI 생성"` 표기 완료.

- 1차 점검에서 데스크톱 활성 진영 탭 보조 문구(`'텍사스 기반 서방 민간군사기업'`)가 대비 4.04로 검출되어, 활성 탭 보조 문구 색상을 `--color-text-main`으로 상향 수정 후 재점검하여 0건으로 해소함.

## 2단계. 눈 검수 (캡처 직접 확인)
- **첫 3초:** 데스크톱·모바일 첫 화면 모두 대형 `WARDOGS` 타이틀, 한 줄 핵심 메시지, 단일 Primary CTA(`Steam에서 확인하기`), 콜키아 256km² 전술 지도가 즉시 표시됨.
- **한 가지 장치:** 등고선과 4×4 섹터 격자, 클릭 가능한 2×2km 통제 구역 마커 및 점령 비율 바가 데스크톱과 모바일 모두에 유지됨.
- **글자 및 대비:** 한글(`Pretendard`)과 영문 디스플레이(`Archivo Black`)가 정상 적용되고 줄바꿈 및 대비 이상 없음.
- **DESIGN.md 준수:** 정의된 다크/라이트 토큰 외 임의 HEX 미사용, 4px 배수 여백, 그라데이션·네온·무거운 그림자 배제, 화면당 Primary 버튼 1개, 로딩 스켈레톤·빈 화면·에러 상태 구현 완료.
- **AI 티 배제:** 이모지 섹션 표기, 순서 없는 01/02 번호, 지어낸 후기·수치 없음.

## 3단계. 최종 판정
- **판정:** **통과**
