@echo off
chcp 65001 >nul
setlocal EnableExtensions

cd /d "%~dp0"

set "PORT=8080"
set "NO_PAUSE=0"

:PARSE_ARGS
if "%~1"=="" goto :ARGS_DONE
if /i "%~1"=="--no-pause" (
    set "NO_PAUSE=1"
    shift
    goto :PARSE_ARGS
)
set "PORT=%~1"
shift
goto :PARSE_ARGS

:ARGS_DONE
title VINCO AI Virtual Office - Stop Server [Port %PORT%]

set "FOUND_ANY=0"
for /f "tokens=5" %%P in ('netstat -ano ^| findstr /R /C:":%PORT% .*LISTENING"') do (
    if not "%%P"=="0" (
        set "FOUND_ANY=1"
        echo [종료 요청] %PORT% 포트 서버 프로세스를 안전 종료합니다... [PID: %%P]
        taskkill /PID %%P >nul 2>&1
    )
)

if "%FOUND_ANY%"=="0" goto :NOT_RUNNING

ping -n 2 127.0.0.1 >nul 2>&1

for /f "tokens=5" %%P in ('netstat -ano ^| findstr /R /C:":%PORT% .*LISTENING"') do (
    if not "%%P"=="0" (
        echo [강제 정리] 남아 있는 %PORT% 포트 프로세스 트리를 정리합니다... [PID: %%P]
        taskkill /PID %%P /T /F >nul 2>&1
    )
)

ping -n 2 127.0.0.1 >nul 2>&1

set "STILL_LISTENING=0"
for /f "tokens=5" %%P in ('netstat -ano ^| findstr /R /C:":%PORT% .*LISTENING"') do (
    if not "%%P"=="0" set "STILL_LISTENING=1"
)

if "%STILL_LISTENING%"=="1" goto :STOP_FAILED

echo ============================================================
echo  [완료] %PORT% 포트 서버가 정상적으로 종료되었습니다.
echo ============================================================
if "%NO_PAUSE%"=="0" ping -n 3 127.0.0.1 >nul 2>&1
exit /b 0

:NOT_RUNNING
echo ============================================================
echo  [안내] 현재 %PORT% 포트에서 실행 중인 서버가 없습니다.
echo ============================================================
if "%NO_PAUSE%"=="0" ping -n 3 127.0.0.1 >nul 2>&1
exit /b 0

:STOP_FAILED
echo [경고] %PORT% 포트 프로세스 종료에 실패했습니다. 관리자 권한 터미널에서 다시 시도해 주세요.
if "%NO_PAUSE%"=="0" pause
exit /b 1
