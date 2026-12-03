---
title: Aside 브라우저(1.0.1125.1) REA 아키텍처·정적 분석 보고서
created: 2026-12-03
updated: 2026-12-03
tags:
  - domain/reverse-engineering
  - type/report
  - rea
  - aside-browser
  - chromium
  - architecture
status: active
summary: morluto/rea v7.0.0으로 C:\Program Files\Aside\Application(v1.0.1125.1)을 정적·구조 분석한 결과로, 커스텀 Chromium + WinUI 3 + Node SEA 에이전트 데몬(node-sea/WASM) + MV3 확장 2종 + 50개 내장 스킬 구성을 Evidence ID 기준으로 정리한 보고서입니다.
sources:
  - https://github.com/morluto/rea
---

# Aside 브라우저 (`1.0.1125.1`) REA 정적·아키텍처 분석 보고서

- 작성 주체: 개발팀 전담 커스텀 파트 `PART_REVERSE_ENGINEER` (파트장 `#31 현우` · `rea-agents@7.0.0`) `[확실]`
- 분석 대상 경로: `C:\Program Files\Aside\Application` (버전 디렉터리 `1.0.1125.1`) `[확실]`
- 지식베이스 연결: [볼트 전체 인덱스](../vault/INDEX.md) · [디자인 · 테마 리서치 허브](../vault/design/design-hub.md)

---

## 1. 아키텍처 요약 (`[확실]` 관찰 + `[추정]` 구조 모델)

`[추정]` **Aside 브라우저 (`At Your Side Inc.`, San Francisco, CA)** 는 Electron 기반 래퍼가 아니라, **커스텀 Chromium 포크** 위에 **Windows App SDK / WinUI 3 UI**, **Node.js Single Executable(`node-sea`) 백그라운드 에이전트 데몬**, **전용 비공개 확장 API를 사용하는 Chromium MV3 확장 2종**, **WinUI 기반 OS Computer-Use 네이티브 헬퍼**를 결합한 4계층 하이브리드 AI 브라우저 아키텍처로 구성됩니다.

```mermaid
flowchart TD
  A["Aside.exe / Aside.dll (커스텀 Chromium + WinUI 3)"] --> B["AsideAgentManager (MV3 확장 · Rolldown/React/tRPC)"]
  A --> C["AsidePasswordManager (Aside Vault · MV3 · libsodium/FIDO2)"]
  B --> D["at.studio.Aside.* 비공개 브라우저 API"]
  A --> E["aside-daemon.exe (Node.js SEA · 131.5 MB)"]
  E --> F["WASM 런타임 (photon_rs / quickjs-emscripten)"]
  E --> G["aside-native.node + node-pty + 로컬 메모리(Rust)"]
  E --> H["static/skills/builtin (일반 34종 + 사이트 특화 16종)"]
  E --> I["AsideWindowsSandboxHelper.exe / AsideComputerUse.exe"]
```

---

## 2. Observations (직접 검증된 관찰 사실 · Evidence ID 기준) `[확실]`

### 2.1 설치 인벤토리 및 바이너리 서명·보안 플래그
- **전체 데스크톱 인벤토리** (`inspect_desktop_application`, Evidence `ev_50f81a3b4bf6bb04aeddbfb84455a5105dcfe7665522a185ad851552a7388d9d` / 요약 뷰 `ev_077d2812481411e3e4465459f00e1b9efb3bf3435330ac1dc919109233c98693`):
  - 총 `2,227`개 항목 검사(`1.0.1125.1` 내 비-로케일 핵심 항목 `73`개), `family: "native"`로 분류됨(Electron 미감지).
  - 주요 실행 파일: `Aside.exe` (`4,619,568 B`, x86_64 PE32+), `aside_proxy.exe` (`2,665,776 B`), `1.0.1125.1\Aside.dll` (`319,971,624 B`), `aside_migrator.exe`, `aside_pwa_launcher.exe`, `elevation_service.exe`, `elevated_tracing_service.exe`, `notification_helper.exe`.
  - Chromium 핵심 파일(`chrome_elf.dll`, `v8_context_snapshot.bin`, `snapshot_blob.bin`, `icudtl.dat`, `resources.pak` `26,221,067 B`, `aside_resources.pak` `992,230 B`, `Installer\chrmstp.exe`/`setup.exe`)과 **Windows App SDK / WinUI 3**(`Microsoft.WindowsAppRuntime.dll`, `Microsoft.ui.xaml.dll`, `Microsoft.UI.Windowing.dll`, `Microsoft.Web.WebView2.Core.dll`)를 함께 탑재함.
- **PE 코드 서명** (`inspect_pe_certificates`, Evidence `ev_390c4caf10dff782ac3b430878002a9640e02dcb72bb2ccec95d5c77bc040167`):
  - `Aside.exe`, `aside-daemon.exe`, `AsideComputerUse.exe` 모두 `AT YOUR SIDE INC` (San Francisco, California, US; `Microsoft ID Verified CS AOC/EOC CA 03` 트러스티드 사이닝 인증서)로 서명됨.
- **PE 완화 기법** (`inspect_binary_hardening`, Evidence `ev_cfd19ad32c23865873c559c9387b141eaefa82c91d382827934b27c1c5017c35`):
  - `Aside.exe`: `dynamic_base`(ASLR), `high_entropy_va`, `nx_compat`(DEP), `guard_cf`(CFG), `cfg_instrumented`, `authenticode_present` **enabled** / `force_integrity`, `no_seh` **disabled**.

### 2.2 릴리스 노출 감사 (`audit_release_exposure`)
- **`Aside.exe`** (Evidence `ev_7e5678a9c0e8573ccb6ffb3d75200468888fd2327efe45dd1f8df241507b615b`): `native.pdb_path` exposed (`Aside.exe.pdb`, 실제 `.pdb` 동반 파일은 미동봉).
- **`aside-daemon.exe`** (`131,533,608 B`, Evidence `ev_70e523c8b784d1b62b46e406039a3a58de3afba6276b99c425c2d4547bbbe995`):
  - **`node-sea` (Node.js Single Executable Application)** 컨테이너 확인: `__node_sea__/main.mjs`, `photon_rs_bg.wasm`(이미지 처리 Rust WASM), `quickjs-emscripten-module.wasm`(경량 JS 샌드박스) 내장, `c:\ws\out\Release\node.pdb` 경로 노출.
- **`AsideComputerUse.exe`** (`4,988,200 B`, Evidence `ev_4b1af4cb079046334e8bfa48f59d1d27b7bde72b22a1d94f5d771100dec60fc5`):
  - 빌드 PDB 경로(`D:\a\bro-components\bro-components\apps\native-helper\computer-use-helper\.build\computer-use-helper-prod\windows-x64\AsideComputerUse.pdb`) 확인, 동일 폴더 내 `AsideComputerUse.ilk`(`31,047,380 B` 증분 링커 파일)·`AsideComputerUse.msix` 포함.

### 2.3 내장 MV3 브라우저 확장 프로그램 2종
1. **`AsideAgentManager` (`Aside Browsing Agent`, v`1.26.1124.1745`)**
   - 인벤토리: 총 `1,027`개 항목 (`assets` `985`개 파일). 스코프 분석(Evidence `ev_7ce0200ace41e5bc42c89f9c16672c26a734879ac6b164ddfa280f6692a50e4a`): 주요 파일 3개 파싱(`visited_ast_nodes: 87,277`, `findings: 73`).
   - UI 엔트리: `sidepanel.html`, `newtab.html`, `main.html`, `account-password.html`, `minipopup.html`, `tabsearch.html`, `visual-frame.html`(sandbox).
   - 프론트엔드 기술 스택: `Rolldown` 번들링 기반 `React`, `TanStack Query`(`-queries-*.js`), `tRPC`, `Floating UI`, `ELK.js`(`elk-*.js` `1.59 MB` 다이어그램 레이아웃), Shiki(`vitesse-*`, `markdown-*`, `cpp-*`).
   - 특화 브리지 파일: `react-grab-bridge.js`, `remix.js`, `lasso-recovery.js`, `tab-preview-player.js`, `translate-frame.js`, `aria-snapshot-fallback.js`.
   - 비공개 브라우저 확장 API(`permissions`):
     - `at.studio.Aside.blink.expose-wv`
     - `at.studio.Aside.ext.private.account`, `adblock`, `browser-import`, `notification`, `omnibox`, `pref-get-set`, `capture-tab-without-userinteraction`, `launch-extension`
   - 원격 호스트 권한: `https://api.anthropic.com/*`, `https://api.aside.com/*`, `https://api.asidehq.com/*`.
2. **`AsidePasswordManager` (`Aside Vault`, v`1.26.1124.1745`)**
   - 인벤토리: 총 `49`개 항목. 스코프 분석(Evidence `ev_a4a51db0855e3f6030bdc9957c7640cbddfd33a01d79e1d70c53de8044ac00d5`): 주요 파일 3개 파싱(`visited_ast_nodes: 249,117`, `findings: 103`).
   - 핵심 모듈: `libsodium-wrappers`, KDF(`kdf-*.js`), `fido2-page-script.js`(Passkey), `autofill-page-script.js`.

### 2.4 `AsideDaemon` REPL 런타임 및 내장 스킬 체계 (`50`종)
- **네이티브 모듈 (`AsideDaemon\win-x64\native\`)**: `aside-native.node`, `node-pty`(ConPTY), `Microsoft.WindowsAppRuntime.Bootstrap.dll`, 로컬 메모리 엔진(`local-memory-licenses` / Rust `packages/memory-engine/Cargo.lock`), `sandbox\AsideWindowsSandboxHelper.exe`.
- **REPL 기반 내장 스킬 (`AsideDaemon\win-x64\static\skills\builtin\`, 총 `50`개 디렉터리 = 일반 `34`종 + `site-specific` `16`종)**:
  - **Core/Browser/OS 제어**: `aside`(세션·루틴·트랜스크립트·채널 설정), `chrome`(화이트리스트 MV3 API + Asidewright `page`/`locator`/`snapshot`/`openTab`), `computer-use`(Windows/macOS 네이티브 앱 제어 `computer.getApp`), `visual-browse`(`cua` 좌표 기반 fallback), `captcha-solver`(`captcha` 클릭/드래그/OCR), `channel`(Slack/Discord/Telegram Chat SDK), `skill-creator`, `onboarding`, `notification-activation`, `draft-preview`, `visualize`.
  - **문서·미디어·생산성**: `pdf`, `docx`, `pptx`, `xlsx`, `notion`, `slack`, `kakaotalk`, `x-twitter`, `youtube`, `image-search`, `imagegen`, `google-accounts`, `google-docs`, `google-gmail`, `google-people`, `google-sheets`.
  - **비밀번호 연동**: `password-manager`(Aside Vault), `1password`, `bitwarden`, `dashlane`, `lastpass`, `nordpass`, `proton-pass`.
  - **사이트 특화 (`site-specific/`, `16`종)**: `airtable`, `amazon`, `asana`, `clickup`, `confluence`, `discord`, `github`, `google-calendar`, `google-drive`, `google-forms`, `google-slides`, `jira`, `linear`, `linkedin`, `notion`, `trello`.

### 2.5 네이티브 PE Export/Import 심볼 및 Ghidra `12.2` Load-Image 실측 결과 `[확실]`
- **PE Export 테이블 (`inspect_native_exports`)**:
  - **`Aside.exe`** (Evidence `ev_5c6ab92b81d10f970b9df1c014ec3f9ab13ccea8bd7ab7f4c027fe3a8b39bfeb`): Export 심볼 `2`개 (`GetHandleVerifier` ord `1` RVA `869472`, `IsSandboxedProcess` ord `2` RVA `1026288`) — Chromium 멀티프로세스 샌드박스 호스트 표준 시그니처.
  - **`aside-native.node`** (Evidence `ev_3d3d3a0a598b53b9ffb6c5bf54ff002b23cf660d9cfd9a83b284119a9a0c1f05`): Node-API v1 애드온 진입점 `2`개 (`napi_register_module_v1` ord `1` RVA `4033856`, `node_api_module_get_api_version_v1` ord `2` RVA `4033840`).
  - **`AsideComputerUse.exe`** (Evidence `ev_ee1954455f50c3783aede96ed9a34fced9e6d37e399864983ce62d370d47abc0`): Export 심볼 `0`개 (독립 실행형 OS UI 헬퍼).
- **PE Import 테이블 (`inspect_pe_imports`)**:
  - **`Aside.exe`** (Evidence `ev_e3aa666e8fab0334020a684fccd0125d81bf73a91c55c96b1ce30c068309bed9`): `4`개 DLL (`chrome_elf.dll` 5개 함수 — `GetInstallDetailsPayload`, `IsBrowserProcess`, `IsExtensionPointDisableSet`, `SignalChromeElf`, `SignalInitializeCrashReporting`, `VERSION.dll` 3개, `KERNEL32.dll` 237개, `ntdll.dll` 3개).
  - **`AsideComputerUse.exe`** (Evidence `ev_7d4de079d0b5472a4606e080936d045aae2c1fae01cf7bbec9d3e56e415f7368`): `56`개 DLL (`USER32.dll` 108개 — `PrintWindow`, `GetDpiForWindow`, `MonitorFromWindow` 등, `gdiplus.dll` 46개, `d3d11.dll` `D3D11CreateDevice`/`CreateDirect3D11DeviceFromDXGIDevice`, `dwmapi.dll` `DwmGetWindowAttribute`, `api-ms-win-core-winrt-l1-1-0.dll` `RoGetActivationFactory` 등 화면 캡처·DPI·창 제어 API 집중 사용).
- **Ghidra `12.2` Load-Image 메모리 매핑 (`inspect_native_load_image`)**:
  - **`Aside.exe`** (Evidence `ev_2158cb4650109e409ebd9beffeedc50f673d2badff34cd4e02c3d4c34f5e5a91`, `212.25s`): `x86:LE:64:default`, 컴파일러 프로파일 **`clangwindows`** (Chromium Windows `clang-cl` 툴체인 특징), `image_base: 0x140000000`, `entry_points` `9`개, 섹션 매핑 `26`개 블록(`.text` RX, `.rdata` R, `.data` RW, `.pdata` R, `.fptable` RW, `.ltfsmap` R 등 포함).
  - **`AsideComputerUse.exe`** (Evidence `ev_3e2b78fa5e81e33524a70533ed930e6d173a4b8670147dbdec5361322700c3eb`, `135.05s`): `x86:LE:64:default`, 컴파일러 프로파일 **`windows`** (MSVC 툴체인), `image_base: 0x140000000`, `entry_points` `3`개, 섹션 매핑 `21`개 블록(`.text`, `.rdata`, `.data`, `.pdata`, `.idata`, `.tls` 등).
  - **`AsideWindowsSandboxHelper.exe`** (Evidence `ev_2fce992f8c04bf50ad8f2521718b0ff5d7f5c5dd27fad508dc357e5c766ede07`, `106.89s`): `x86:LE:64:default`, 컴파일러 프로파일 **`windows`**, `image_base: 0x140000000`, `entry_points` `2`개(`0x14002dd40`, `0x1400478b0`), 섹션 매핑 `14`개 블록(`.text` `298,496 B` RX, `.rdata`, `.data`, `.pdata`, `.rsrc`, `.reloc`).

---

## 3. Unknowns (미확인 한계 및 후속 분석 가능 영역) `[확실]`

1. `Aside.dll` (`319.9 MB`) 및 `aside-native.node`·`AsideComputerUse.exe` 내부 개별 함수 단위의 C++/Rust 디컴파일 로직은 전체 함수 디컴파일(`decompile`)을 수행하지 않아 미확인입니다 (현재 Load-Image 및 Export/Import 경계까지 검증 완료).
2. `aside-daemon.exe` 내부 `__node_sea__/main.mjs` 상세 런타임 코드와 `AsideAgentManager` 전체 `872` 관련 파일 중 스코프 외 `868`개 JS 번들 청크는 미확인입니다.
