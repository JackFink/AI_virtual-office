@echo off
chcp 65001 >nul
setlocal EnableExtensions

cd /d "%~dp0"

set "CDP_PORT=19288"
set "WHALE_EXE="
if exist "%ProgramFiles%\Naver\Naver Whale\Application\whale.exe" set "WHALE_EXE=%ProgramFiles%\Naver\Naver Whale\Application\whale.exe"
if not defined WHALE_EXE if exist "%ProgramFiles(x86)%\Naver\Naver Whale\Application\whale.exe" set "WHALE_EXE=%ProgramFiles(x86)%\Naver\Naver Whale\Application\whale.exe"
if not defined WHALE_EXE if exist "%LOCALAPPDATA%\Naver\Naver Whale\Application\whale.exe" set "WHALE_EXE=%LOCALAPPDATA%\Naver\Naver Whale\Application\whale.exe"

if not defined WHALE_EXE (
    echo [오류] 네이버 웨일(whale.exe) 실행 파일을 찾을 수 없습니다.
    pause
    exit /b 1
)

rem 기존 19288 포트를 점유한 숨김/이전 CDP 프로세스가 있으면 먼저 정리
for /f "tokens=5" %%P in ('netstat -ano ^| findstr /R /C:":%CDP_PORT% .*LISTENING"') do (
    if not "%%P"=="0" (
        echo [정리] 기존 19288 포트 프로세스^(PID: %%P^)를 종료합니다...
        taskkill /PID %%P /T /F >nul 2>&1
    )
)
ping -n 2 127.0.0.1 >nul 2>&1

set "PROFILE_DIR=%~dp0config\runtime\bot_profiles\naver-blog-whale"
if not exist "%PROFILE_DIR%" mkdir "%PROFILE_DIR%"

set "TARGET_URL=https://nid.naver.com/nidlogin.login?url=https://blog.naver.com/mkjain__v/postwrite"

echo ============================================================
echo  [VINCO] 네이버 블로그 자동화용 전용 웨일(Whale) 실행
echo  - 실행 파일: %WHALE_EXE%
echo  - CDP 포트 : %CDP_PORT%
echo  - 프로필   : %PROFILE_DIR%
echo ============================================================

start "" "%WHALE_EXE%" --new-window --user-data-dir="%PROFILE_DIR%" --remote-debugging-port=%CDP_PORT% --remote-allow-origins=* --no-first-run --no-default-browser-check --window-size=1320,900 "%TARGET_URL%"

ping -n 3 127.0.0.1 >nul 2>&1
set "LISTEN_PID="
for /f "tokens=5" %%P in ('netstat -ano ^| findstr /R /C:":%CDP_PORT% .*LISTENING"') do (
    if not "%%P"=="0" set "LISTEN_PID=%%P"
)

if defined LISTEN_PID (
    echo [완료] 전용 웨일 브라우저가 실행되었습니다. ^(PID: %LISTEN_PID%, CDP: %CDP_PORT%^)
    echo        열린 웨일 창에서 네이버 로그인을 완료해 주세요.
    exit /b 0
)

echo [경고] 웨일 CDP 포트(%CDP_PORT%) 열림이 아직 확인되지 않았습니다.
echo        웨일 창이 보이지 않으면 위 메시지를 확인해 주세요.
pause
exit /b 1
