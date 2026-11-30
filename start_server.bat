@echo off
chcp 65001 >nul
setlocal EnableExtensions

cd /d "%~dp0"

set "PORT=8080"
set "NO_BROWSER=0"
set "NO_PAUSE=0"

:PARSE_ARGS
if "%~1"=="" goto :ARGS_DONE
if /i "%~1"=="--no-browser" (
    set "NO_BROWSER=1"
    shift
    goto :PARSE_ARGS
)
if /i "%~1"=="--no-pause" (
    set "NO_PAUSE=1"
    shift
    goto :PARSE_ARGS
)
set "PORT=%~1"
shift
goto :PARSE_ARGS

:ARGS_DONE
title VINCO AI Virtual Office Server [Port %PORT%]

set "EXISTING_PID="
for /f "tokens=5" %%P in ('netstat -ano ^| findstr /R /C:":%PORT% .*LISTENING"') do (
    if not "%%P"=="0" set "EXISTING_PID=%%P"
)
if defined EXISTING_PID goto :ALREADY_RUNNING

set "PY_CMD="
where python >nul 2>&1
if "%ERRORLEVEL%"=="0" set "PY_CMD=python"
if not defined PY_CMD if exist "%~dp0.venv\Scripts\python.exe" set "PY_CMD=%~dp0.venv\Scripts\python.exe"
if not defined PY_CMD goto :NO_PYTHON

echo ============================================================
echo  [VINCO AI Virtual Office] 서버를 시작합니다.
echo  - 접속 주소 : http://127.0.0.1:%PORT%
echo  - 서버 종료 : 이 창에서 Ctrl+C 입력 또는 stop_server.bat 실행
echo ============================================================

if "%NO_BROWSER%"=="0" (
    start "" cmd /c "ping -n 3 127.0.0.1 >nul 2>&1 & start http://127.0.0.1:%PORT%"
)

"%PY_CMD%" "%~dp0server.py" %PORT%
set "EXIT_CODE=%ERRORLEVEL%"

echo.
echo [안내] 서버 프로세스가 종료되었습니다. - 종료 코드: %EXIT_CODE%
if "%NO_PAUSE%"=="0" if not "%EXIT_CODE%"=="0" pause
exit /b %EXIT_CODE%

:ALREADY_RUNNING
echo ============================================================
echo  [안내] 이미 %PORT% 포트에서 서버가 실행 중입니다. [PID: %EXISTING_PID%]
echo  - 접속 주소 : http://127.0.0.1:%PORT%
echo  - 종료 방법 : stop_server.bat 실행
echo ============================================================
if "%NO_BROWSER%"=="0" start http://127.0.0.1:%PORT%
if "%NO_PAUSE%"=="0" ping -n 4 127.0.0.1 >nul 2>&1
exit /b 0

:NO_PYTHON
echo [오류] Python 실행 파일을 찾을 수 없습니다. PATH 또는 .venv 환경을 확인해 주세요.
if "%NO_PAUSE%"=="0" pause
exit /b 1
