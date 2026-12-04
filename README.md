# NEXUS (VINCO) AI Virtual Office × AI DEV DIRECTOR

한국어 AI 가상 오피스 9개 콘솔 화면(`index.html`, `office.html`, `agents.html`, `design-catalog.html`, `knowledge-base.html`, `bots.html`, `settings.html`, `logs.html`, `qa-hub.html`) 위에 **Antigravity Python SDK(`google-antigravity`) · 다중 AI 코딩 CLI(Claude Code, OpenAI Codex, Google Antigravity, Gemini CLI, xAI Grok) · 로컬 24시간 소형 LLM(Ollama / LM Studio)** 오케스트레이터를 결합한 로컬 멀티에이전트 협업 플랫폼입니다.

모든 에이전트 실행 시 종량제 유료 API 키(`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `GOOGLE_API_KEY` 등)를 환경변수에서 자동 제거(`get_sanitized_env`)하여 **추가 API 과금 없이(`$0`) 로컬 구독 로그인 세션 또는 로컬 LLM만으로 동작**합니다.

---

## 1. Antigravity SDK (`antigravity_sdk`) 기능 및 계층형 협업 구조

별도의 개별 CLI 설치나 수동 API 키 발급 없이, 로컬 PC의 Antigravity 구독 세션을 공유하는 **`google-antigravity` Python SDK** 기반으로 전 직원을 구동할 수 있습니다.

### 1.1 핵심 SDK 기능
- **로컬 구독 자동 공유 (`$0` 무과금 원칙)**: 프로젝트 내 격리 가상환경(`.venv`)에 설치된 `google-antigravity` SDK(`uv pip install --python .venv google-antigravity`)가 로컬 Antigravity 로그인 세션을 그대로 활용하여 실행됩니다.
- **구독 등급(Plan) 자동 인식 및 모델 해금**: 연결된 계정의 로컬 상태 DB에서 실제 구독 등급(**Google AI Ultra / Pro / Free**)을 자동 감지하여 수동 설정 없이 사용 가능한 최신 SDK 모델(`gemini-4-carbon-high`, `claude-sonnet-4-6`, `gemini-3.8-flash-high` 등)을 활성화합니다.
- **실시간 스트리밍 & 서브에이전트 연동**: 에이전트의 사고 과정(`sdk_thought`), 도구 호출(`sdk_tool`), 응답 텍스트(`sdk_delta`)를 실시간 스트리밍하며, 소속 팀원 명단을 SDK `SubagentConfig`로 자동 구성합니다.
- **단계·규모별 자동 타임아웃 (`auto`)**: 고정된 짧은 제한 시간 대신 파이프라인 단계(`LEAD_PLANNING`, `PART_BUILD` 등), 직급, 실행 모드(`quick` / `standard` / `deep`)에 따라 제한 시간을 자동으로 여유 있게 산정(`resolve_agent_timeout`)합니다.
- **격리 빌드 공간(`iso_cwd`) & 원본 바이트 보존**: 에이전트가 임시 격리 폴더에서 코드를 작성하거나 PyInstaller 등으로 `.exe` 실행 파일을 빌드하면, 텍스트 인코딩 손상이나 길이 절단 없이 원본 소스 코드(`.py` 등)와 바이너리(`.exe`, `.zip`, `.png` 등)를 바이트 그대로 최종 작업 폴더에 복사하고 PE 헤더 무결성까지 검증합니다.

### 1.2 총괄팀장 + 파트장·사원 + 전담비서 계층형 팀 편제 (6개 팀 · 25명)
단일 프롬프트 호출이 아니라 실제 조직처럼 **전담비서(`SECRETARY`) 기획·발주 조율 → 총괄팀장 → 실무 파트(일반 사원 병렬/순차 수행 → 파트장 취합·검증) → 파트장 간 상호 교차검토 → 사용자 최종 승인** 순서로 협업합니다.

| 구분 | 직급 / 역할 | 구성 및 역할 | 주요 수행 업무 |
|---|---|---|---|
| **전사 조율** | **전담비서 (`SECRETARY`)** | 경영지원팀 `#21 서연` (`6F`) | 전사 6개 팀 최상위 발주 기획안(`plan_confirm` / `auto_dispatch`) 수립, 산출물 통합 브리핑 |
| **총괄 지휘** | **프로젝트 총괄팀장 (`LEAD`)** | 각 팀 리드 | 업무 지시 분석, 산출물 유형 판별, 파트별 업무 분장(`01 LEAD_PLANNING`), 최종 「총괄팀장 통합보고서」 작성(`06 LEAD_REPORT`) |
| **실무 파트 1** | **자료수집 파트 (`PART_RESEARCH`)** | 리서치·시장조사 담당 | 원천 자료·근거 출처 조사 및 `[확실]`/`[추정]`/`[불확실]`/`[모름]` 4단계 팩트 분류 |
| **실무 파트 2** | **기획·구조설계 파트 (`PART_STRUCTURE`)** | 도메인 기획·아키텍처 담당 | 수집 데이터 정제, 비교표·목차·JSON 데이터 스키마 및 코드/UI 아키텍처 설계 |
| **실무 파트 3** | **제작·구현·역공학 파트 (`PART_BUILD` / `PART_REVERSE_ENGINEER`)** | 구현·문서화·QA·REA 담당 | 실제 소스 코드, 실행 파일(`.exe`), 웹 화면, 보고서·QA 판정, REA 역공학 Evidence 명세 및 상호 교차검토(`05 PART_REVIEW`) |

- 기본 구성(`config/cli/teams.json`)으로 **경영지원팀(`6F`, 1명)** · **R&D팀(`1F`, 4명)** · **디자인팀(`2F`, 4명)** · **개발팀(`3F`, 8명)** · **QA팀(`4F`, 4명)** · **마케팅팀(`5F`, 4명)** 총 **6개 팀 · 25명**이 배치되어 있으며, 각 팀 지시창에서 서로 다른 프로젝트를 **동시에 병렬 실행**할 수 있습니다.

### 1.3 전체 협업 파이프라인 순서도

```mermaid
flowchart TD
    USER["사용자 프로젝트 지시 (새 폴더 시작 / 기존 폴더 이어하기)"] --> PLAN["01 · 총괄팀장 업무분장 (LEAD_PLANNING)"]

    subgraph P1["02 · 자료수집 파트 (PART_RESEARCH)"]
        R_STAFF["일반 사원 1·2 병렬 원천조사"] --> R_LEAD["자료수집 파트장 팩트 검증·취합"]
    end

    subgraph P2["03 · 기획·구조설계 파트 (PART_STRUCTURE)"]
        S_STAFF["일반 사원 1·2 데이터·목차 초안"] --> S_LEAD["기획·구조 파트장 아키텍처 확정"]
    end

    subgraph P3["04 · 제작·구현 파트 (PART_BUILD)"]
        B_STAFF["일반 사원 1·2 핵심 모듈 초안"] --> B_LEAD["제작·구현 파트장 격리 공간 통합 제작 및 exe 빌드"]
    end

    PLAN --> P1 --> P2 --> P3 --> REV{"05 · 파트장 상호검토 및 무결성 검증 (PART_REVIEW)"}
    REV -->|"결함 감지 (자동 보완 REPAIR)"| B_LEAD
    REV -->|"검증 통과 (PASS)"| REP["06 · 총괄팀장 통합보고서 작성 (작업 폴더 내부 .md 저장)"]
    REP --> DEC{"07 · 사용자 최종 결재 (AWAITING_APPROVAL)"}
    DEC -->|"보완 재지시 (REVISE)"| PLAN
    DEC -->|"최종 승인 (APPROVE)"| DONE["산출물 확정 및 Google Drive 자동 업로드 (DONE)"]
```

---

## 2. 서버 자동 복구 (체크포인트 영속화 & 재시작 시 자동 이어하기)

프로젝트 수행 도중 터미널이 닫히거나 서버(`server.py`)가 재시작되더라도 진행 중이던 작업이 유실되거나 초기화되지 않고 **멈췄던 단계부터 자동으로 이어서 진행**됩니다.

1. **단계별 실시간 체크포인트 원자적 저장 (`save_runtime_state`)**
   - `LEAD_PLANNING`, 각 실무 파트(`PART_*`), 사원별 중간 보고, `PART_REVIEW`, `LEAD_REPORT`, 결재 대기(`AWAITING_APPROVAL`) 등 매 단계가 끝날 때마다 진행 상태와 산출물 목록을 `config/runtime/orchestrator_state.json`에 임시 파일 교체(`.tmp` → `os.replace`) 방식으로 안전하게 기록합니다.
2. **안전 종료 훅 (`graceful_shutdown_orchestrator`)**
   - `SIGINT`(`Ctrl+C`), `SIGTERM`, 프로세스 종료(`atexit`) 감지 시 즉시 종료 플래그(`_SERVER_SHUTTING_DOWN`)를 세워 체크포인트 훼손을 막고, 실행 중(`RUNNING`)이던 미션을 강제 실패(`STOPPED`) 처리하지 않은 채 현재 진행 지점을 보존한 뒤 하위 프로세스만 정리합니다.
3. **재기동 시 자동 이어하기 (`load_runtime_state_and_auto_resume`)**
   - `python server.py 8080`을 다시 실행하면 저장된 `orchestrator_state.json`을 자동으로 불러와 결재 대기(`AWAITING_APPROVAL`)·일시중지(`QUOTA_PAUSED` / `PAUSED_ERROR`) 항목과 대화·로그 이력을 복원합니다.
   - 서버 종료 직전에 수행 중(`RUNNING`)이던 미션은 이미 완료된 선행 단계(`LEAD_PLANNING`, 완료된 실무 파트 등)를 건너뛰고 **중단된 단계부터 백그라운드 스레드로 즉시 자동 재개**합니다. (단, 사용자가 직접 `■ 작업 정지` 버튼을 눌러 중단한 미션은 임의로 재실행하지 않습니다.)

### 2.1 서버 종료 및 재시작 자동 복구 흐름도

```mermaid
flowchart LR
    STEP["파이프라인 각 단계 완료"] --> SAVE["원자적 체크포인트 저장 (.tmp -> orchestrator_state.json)"]
    SAVE --> SHUT["서버 종료 감지 (Ctrl+C / SIGTERM / atexit)"]
    SHUT --> KEEP["실행 중(RUNNING) 미션 진행 지점 보존 및 하위 프로세스 정리"]
    KEEP --> BOOT["서버 재실행 (python server.py 8080)"]
    BOOT --> ROUTE{"저장된 미션 상태 판별"}
    ROUTE -->|"종료 직전 RUNNING"| RESUME["완료 단계 건너뛰고 중단된 단계부터 백그라운드 자동 재개"]
    ROUTE -->|"AWAITING_APPROVAL / PAUSED"| RESTORE["결재 대기창·일시중지 상태 및 대화 이력 복원"]
    ROUTE -->|"사용자 직접 정지 (STOPPED)"| SKIP["자동 재개 제외 (정지 상태 유지)"]
```

---

## 3. 작업 폴더 관리 & 기존 폴더 이어하기

- **프로젝트 기반 폴더 자동 명명**: 별도 폴더명을 만들지 않아도 `YYYYMMDD_프로젝트명`(또는 지시문에 명시한 폴더명) 형식으로 작업 폴더가 자동 생성됩니다.
- **`[🆕 새 폴더로 시작]` / `[📂 기존 폴더 이어하기]` 선택**: 팀 지시창에서 기존 작업 폴더를 최근 목록 드롭다운이나 폴더 선택기로 지정하면, `_2` 새 폴더를 만들지 않고 기존 파일 구조·소스를 보존한 상태에서 기능 수정이나 `.exe` 추가 빌드를 이어서 수행합니다.
- **작업 폴더 내부 통합보고서 생성**: `{폴더명}_통합보고서.md` 파일이 작업한 프로젝트 폴더 내부에 결과물과 함께 저장되며, 기존 폴더에 이어서 작업할 경우 이전 통합보고서 이력도 하단 접기(`<details>`) 영역에 누적 보관됩니다.

---

## 4. 페이지 구성 (9개 화면)

- **`index.html` (멀티팀 프로젝트 운영 현황판)**: 전체 6개 팀·25명 캐릭터 썸네일 카드 그리드(이름·소속팀·직급·담당파트 핵심 표시, 카드 클릭 시 `agents.html` 직원 편집 화면으로 바로 이동), 총괄팀장 통합보고·최종 결재함, 팀별 독립 프로젝트 동시 지시창(`새 폴더 / 기존 폴더 이어하기`), 연결된 작업 폴더 대시보드 및 완료 산출물 요약 보기
- **`office.html` (가상 사무실 · 전층 좌석 관제)**: 팀 구역별 연속 다층 타워(`1F`~`6F`+, 좌석 추가/제거 및 중간 구역 삽입), 드래그 앤 드롭 좌석 배치, `?agent=` URL 쿼리 기반 자동 층 이동·캐릭터 포커스, 말풍선 1:1 대화·음성 브리핑·실시간 작업 상태 모니터링
- **`agents.html` (직원 관리 · 팀·파트 편제 & 캐릭터 스튜디오)**: 팀 썸네일 디렉터리·드래그 팀 배치 보드, 직원별 AI 엔진·세부 모델·타임아웃(`auto`)·GitHub 스킬 일괄 장착, KMS v389 모듈형 아바타 커스터마이저
- **`design-catalog.html` (디자인 카탈로그 · 테마 & 포트폴리오)**: 1층 품질 계약(`DESIGN.md`) + 2층 테마 21종(89종 멀티페이지 프리뷰) + 아카이브/팀 산출물 Design DNA 분석, CSS/Tailwind/W3C DTCG 토큰 내보내기 및 팀 프롬프트 자동 주입
- **`knowledge-base.html` (내부 지식베이스 & 마크다운 그래프)**: Obsidian-free 3단 분할(`필터 | Canvas Force 그래프 | 문서 뷰어`) 지식 그래프(`knowledge/`, `design-catalog/`, `.agents/skills/`, `deliverables/` 통합 스캔, 초기 진입 시 `vault/INDEX.md` 자동 선택). `편집`(`Ctrl+E`) 클릭 시 좌측 **50% 마크다운 편집창 : 우측 50% 실시간 뷰어**의 **2단 반반(`50:50`) 스튜디오**(모바일·태블릿은 상하 2단)로 자동 전환되며, 마크다운 서식 툴바·`[[` 위키링크 실시간 자동완성·상태바·체크리스트 클릭 즉시 저장·프론트매터 태그(`×` 제거 포함)·볼트 사본 복제·`.md` 다운로드·안전 휴지통(`knowledge/.trash/`) 및 AI 팀 업무 이관 지원
- **`bots.html` (자율 AI 봇 · 가상 워크스테이션 콘솔)**: 24시간 Cron 스케줄러, 봇별 장기 기억(`knowledge/notes/`), 브라우저 작업 시연 녹화(비밀번호·OTP 자동 마스킹) & 재생, Docker + noVNC / 로컬 Chrome CDP 격리 실행 및 로그인·2FA·CAPTCHA 인간 승인 게이트
- **`settings.html` (설정 · AI 엔진·채널 브리지·로컬 LLM)**: `01`~`08` 섹션 통합 관리 — 연결 계정 쿼터, Antigravity SDK(`uv`) 격리 설치, CLI 슬롯·모델 진단, GitHub/Figma 연동, REA v7.0.0 역공학 점검, Telegram/Discord(Slash 명령어 포함)/Slack 채널 브리지, Ollama/LM Studio 24시간 로컬 LLM 설정
- **`logs.html` (업무 활동 로그)**: 미션 파이프라인 실행 로그(최대 30건 캡) 및 생성된 산출물 리포트 히스토리 열람
- **`qa-hub.html` (개발·검증 허브)**: 백엔드/프런트엔드 통합 상태 점검 및 QA/검증 허브

### 4.1 전 페이지(9개 화면) 공통 UI · 네비게이션 규칙
- **통일된 좌측 사이드바 및 간결한 상단바**: 상단 알림·팀장 배지와 좌측 구독 상태 상자·프로필·실행 기록을 제거하고, `업무 활동 로그`를 단일 `작업공간` 메뉴 그룹으로 통합했으며 `설정` 링크는 최하단에 호버·활성 강조 효과 없이 배치합니다.
- **전 페이지 공통 원형 플로팅 비서 (`#vincoSecretaryFab`)**: `48×48px` 원형 아이콘 버튼으로 데스크톱·모바일 9개 전 페이지 우측 하단에 동일하게 노출합니다.
- **포털 기반 정중앙 커스텀 드롭다운 (`.vinco-cselect`) & 버튼 상태 규격**: `<body>` 직속 포털 메뉴로 목록이 버튼 정중앙 하단에 열리도록 통일하고, 전역 비활성(`.btn:disabled`)·삭제(`.btn.danger`) 스타일 가드를 적용합니다.

---

## 5. 실행 방법

### 5.1 Windows 원클릭 스크립트 (권장)

```bat
:: 통합 서버 시작 (중복 포트 정리, 자동 복구 및 브라우저 열기)
start_server.bat

:: 통합 서버 안전 종료 (체크포인트 보존 및 프로세스 트리 정리)
stop_server.bat
```

### 5.2 터미널 수동 실행

```bash
# (최초 1회) 로컬 가상환경 내 Antigravity SDK 및 의존성 설치
uv venv .venv
uv pip install --python .venv -r requirements.txt

# 통합 오케스트레이터 서버 실행 (이전 중단 미션 자동 복구 포함)
python server.py 8080
```

브라우저에서 `http://127.0.0.1:8080`으로 접속합니다.

### 5.3 정적 서버 단독 실행 (프런트엔드 미리보기 폴백)

```bash
python -m http.server 8080
```

백엔드 없이 정적 서버로 열어도 기본 UI 레이아웃과 내장 시뮬레이션 모드를 확인할 수 있습니다.

---

## 6. 참조 링크

### 6.1 핵심 아키텍처 & 캐릭터 · UI 스킬

| 구분 | 이름 / 저장소 | 참조 링크 | 프로젝트 내 활용 위치 및 역할 |
|---|---|---|---|
| **아키텍처 참조** | `digilogd-cmd/ai-dev-director` | https://github.com/digilogd-cmd/ai-dev-director | 다중 AI 코딩 CLI 기반 로컬 개발 감독관 오케스트레이터 참조 아키텍처 |
| **캐릭터 스프라이트** | MapleStory.io API (KMS v389) | https://maplestory.io · https://maplestory.io/api | 가상 오피스 직원 캐릭터 스프라이트·커스터마이저 파츠(`character-images/images/`, `character-images/data/`) |
| **UI 정교화 스킬** | `heydamir/unslop` | https://github.com/heydamir/unslop | AI 특유의 획일적 UI 제거 및 제품 맞춤 디자인 정제(`GITHUB_SKILL_CATALOG` / 전역 스킬 주입) |
| **UI/UX 인텔리전스** | `nextlevelbuilder/ui-ux-pro-max-skill` | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 80종 스타일·194종 팔레트·74종 타이포·141종 UX 가이드(`GITHUB_SKILL_CATALOG`) |
| **다이어그램 스킬** | `cathrynlavery/diagram-design` | https://github.com/cathrynlavery/diagram-design | HTML + 인라인 SVG 기반 52종 아키텍처·프로세스 다이어그램 생성(`GITHUB_SKILL_CATALOG`, `settings.html`, `agents.html`) |
| **역공학 엔진 (REA)** | `morluto/rea` (`rea-agents` v7.0.0) | https://github.com/morluto/rea · https://rea.tools · https://www.npmjs.com/package/rea-agents | JS/Electron/ASAR·바이너리 정적/동적 분석 CLI·MCP 런타임([.agents/skills/reverse-engineer-anything](.agents/skills/reverse-engineer-anything/SKILL.md), [backend/rea_client.py](backend/rea_client.py)) |
| **디자인 플레이북·검수** | AI Design Playbook & Review | https://artgourmet.cloud/portfolio | 실무 시안 71종 기반 디자인 팀장 플레이북·자동 캡처/대비 검수 절차([design-lead-playbook](.agents/skills/design-lead-playbook/SKILL.md), [ai-design-review](.agents/skills/ai-design-review/SKILL.md)) |

### 6.2 AI 엔진 · 로컬 LLM · 런타임 · 외부 API

| 구분 | 서비스 / 도구 | 공식 참조 링크 | 프로젝트 내 활용 내용 |
|---|---|---|---|
| **패키지·가상환경** | Astral `uv` | https://astral.sh | `.venv` 격리 환경 생성 및 `google-antigravity` SDK 원클릭 자동 설치(`astral.sh/uv/install.ps1` / `.sh`) |
| **로컬 LLM (Ollama)** | Ollama (OpenAI 호환 API) | https://ollama.com | `http://127.0.0.1:11434/v1` · `/api/tags` 연동으로 24시간 무과금 소형 모델 추론([backend/local_llm_client.py](backend/local_llm_client.py)) |
| **로컬 LLM (LM Studio)** | LM Studio Developer Server | https://lmstudio.ai | `http://127.0.0.1:1234/v1` OpenAI 호환 서버 자동 탐색 및 모델 실행([backend/local_llm_client.py](backend/local_llm_client.py)) |
| **Discord 봇 브리지** | Discord API v10 & Gateway | https://discord.com/developers/docs | `wss://gateway.discord.gg` 양방향 WebSocket + Slash 명령어(`/bots`, `/run`, `/approvals`, `/approve`, `/reject`) 및 Webhook |
| **Telegram 봇 브리지** | Telegram Bot API | https://core.telegram.org/bots/api | 공인 IP 없이 `getUpdates` Long-Polling으로 양방향 명령 수신 및 알림 푸시([backend/channel_bridge.py](backend/channel_bridge.py)) |
| **Google Drive 연동** | Google Drive REST API v3 & OAuth 2.0 | https://developers.google.com/drive/api | 팀별 클라우드 폴더 탐색·생성·산출물 자동 업로드([backend/gdrive_client.py](backend/gdrive_client.py)) |
| **GitHub 연동** | GitHub REST API & `git` CLI | https://docs.github.com/rest · https://api.github.com | PAT 인증 검증, 팀별/루트 저장소 Commit·Pull·Push 및 자동 푸시([backend/github_client.py](backend/github_client.py)) |
| **Figma 연동** | Figma REST API v1 | https://www.figma.com/developers/api | 파일/노드 트리, 색상·타이포 토큰, 프레임 PNG 추출 및 프롬프트 자동 주입([backend/figma_client.py](backend/figma_client.py)) |
| **오프라인 한국어 TTS** | Rhasspy Piper Voices (`ko_KR-kss-medium`) | https://huggingface.co/rhasspy/piper-voices | 네트워크 단절 시 VITS ONNX 신경망 로컬 한국어 음성 합성([backend/voice_service.py](backend/voice_service.py)) |
| **웹·앱 디자인 레퍼런스** | GDWEB · Awwwards · CSSDA · The FWA · DBCUT · Mobbin | https://www.gdweb.co.kr/sub/agency.asp · https://www.awwwards.com · https://www.cssdesignawards.com · https://thefwa.com · https://www.dbcut.com · https://mobbin.com | 디자인 지식 볼트([knowledge/vault/design/](knowledge/vault/design/web-app-award-reference-guide.md)) 및 AI 디자인 규칙([design-catalog/SKILL/ai.md](design-catalog/SKILL/ai.md)) 참조 출처 |
| **타이포그래피** | Google Fonts (`DM Sans`, `IBM Plex Mono`, `Noto Sans KR`) · Pretendard `v1.3.9` | https://fonts.google.com · https://github.com/orioncactus/pretendard | 콘솔 UI(`styles.css`) 및 디자인 카탈로그 21종 테마 프리뷰 폰트 |

---

## 7. 사용한 오픈소스 · 패키지 · 내부 소스 정보

### 7.1 Python 핵심 의존성 ([requirements.txt](requirements.txt))

| 영역 | 주요 패키지 & 핀 고정 버전 | 역할 |
|---|---|---|
| **AI SDK & MCP** | `google-antigravity==0.1.24`, `google-genai==3.6.1`, `mcp==2.3.0` (`mcp-types==2.3.0`) | 로컬 구독 기반 에이전트 실행, 서브에이전트 스트리밍 및 MCP 프로토콜 |
| **웹·비동기·프로토콜** | `uvicorn==0.54.0`, `starlette==1.10.0`, `websockets==17.4`, `aiohttp==3.14.5`, `requests==2.34.2`, `anyio==4.16.0` | HTTP/CDP/Discord Gateway WebSocket 통신 및 API 클라이언트 |
| **로컬 STT (음성 인식)** | `faster-whisper==1.2.1`, `ctranslate2==4.9.1`, `onnxruntime==1.32.0`, `av==19.0.2`, `huggingface-hub==2.5.0` | CUDA/CPU(`int8`) 자동 폴백 로컬 한국어 음성 인식 및 Silero VAD |
| **TTS (음성 합성)** | `edge-tts==7.4.2`, `piper-tts==1.8.0` | 한국어 신경망 TTS(`SunHi`·`InJoon`·`Hyunsu`) 및 오프라인 VITS 폴백 |
| **인증·설정·검증** | `google-auth==2.63.1`, `pyjwt==2.15.1`, `cryptography==50.0.2`, `pydantic==2.14.4`, `pyyaml==6.0.4`, `jsonschema==4.26.0`, `pywin32==312` | OAuth 2.0/JWT 검증, YAML 프론트매터 파싱, Windows 탐색기·SAPI5 제어 |

### 7.2 번들 런타임 · 컨테이너 · 프런트엔드 에셋

- **REA CLI / MCP 번들 (`tools/rea/`, [tools/rea/package.json](tools/rea/package.json))**: `rea-agents@^7.0.0` (MIT License, Copyright © 2026 `morluto`, [tools/rea/LICENSE](tools/rea/LICENSE)) + 격리 Node.js 런타임(`tools/node/`) 연동([tools/rea/mcp.json](tools/rea/mcp.json)).
- **격리 브라우저 워크스테이션 ([docker/workstation/Dockerfile](docker/workstation/Dockerfile))**: `debian:bookworm-slim` 기반 `chromium`, `xvfb`, `fluxbox`, `x11vnc`, `novnc`, `websockify`, `xdotool`, `socat`, `python3`, `fonts-noto-cjk` 구성(noVNC `6080` + CDP `19222` 노출). Docker 미사용 시 호스트 Chrome/Edge `--remote-debugging-port` CDP로 자동 폴백합니다.
- **프런트엔드 아이콘·디자인·오피스 에셋**:
  - 단색 24×24 인라인 SVG 라인 아이콘(`.ui-ico`, `app.js` `uiSvg()` · `office.js` · `bots.js` · `knowledge-base.js`), WCAG 2.1 sRGB 대비 토큰([styles.css](styles.css))
  - KMS v389 캐릭터 스프라이트·커스터마이저 파츠([character-images/](character-images/)) 및 2D 다층 오피스 맵·가구 에셋([assets/](assets/))
  - 21종 승인 디자인 테마 + 89종 멀티페이지 프리뷰([design-catalog/](design-catalog/)) 및 마크다운 지식 볼트([knowledge/](knowledge/))

### 7.3 주요 디렉터리 및 백엔드 모듈 구조

```text
├── server.py                        # 통합 HTTP·오케스트레이터·체크포인트 자동 복구 서버
├── app.js / styles.css              # 전 페이지 공통 UI, 원형 비서 FAB, .vinco-cselect 드롭다운, .ui-ico SVG
├── office.js / bots.js              # 다층 가상 오피스(?agent= 포커스) 및 자율 AI 봇 워크스테이션 제어
├── design-catalog.js / knowledge-base.js  # 디자인 DNA 카탈로그 및 3단 그래프·2단 반반(50:50) 마크다운 편집 스튜디오
├── backend/
│   ├── agents.py · team_manager.py · part_roles.py · relationship_manager.py · secretary_manager.py
│   ├── bot_runtime.py · bot_scheduler.py · bot_memory.py · routine_recorder.py
│   ├── workstation_manager.py · browser_agent.py · local_llm_client.py · channel_bridge.py
│   ├── gdrive_client.py · github_client.py · figma_client.py · rea_client.py
│   ├── design_catalog.py · knowledge_base.py · voice_service.py · config_paths.py
├── docker/workstation/              # Docker + noVNC + Chromium 격리 워크스테이션 정의
├── tools/rea/ · .agents/skills/     # rea-agents 번들 및 워크스페이스 AI 스킬 지침
└── config/                          # 팀·역할·캐릭터 설정(개인 토큰/런타임 파일은 .gitignore로 차단)
```
