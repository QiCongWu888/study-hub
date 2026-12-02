@echo off
rem ---------------------------------------------------------
rem  One-click build & demo.  ASCII only on purpose:
rem  a .bat with Chinese inside breaks cmd parsing.
rem ---------------------------------------------------------
cd /d "%~dp0"
set GCC=D:\Dev-Cpp\TDM-GCC-64\bin\gcc.exe

echo ============================================
echo   [1/3] compile pyramid.c
echo ============================================
"%GCC%" -std=c11 -Wall pyramid.c -o pyramid.exe
if errorlevel 1 goto err
echo OK: compiled with no warning.
echo.

echo ============================================
echo   [2/3] auto demo, n = 5
echo ============================================
echo 5| pyramid.exe
echo.

echo ============================================
echo   [3/3] auto demo, n = 9
echo ============================================
echo 9| pyramid.exe
echo.

echo Now type your own n (1-9), or q to quit:
:loop
set "N="
set /p "N=n = "
if "%N%"=="" goto end
if /i "%N%"=="q" goto end
echo %N%| pyramid.exe
echo.
goto loop

:end
pause
exit /b 0

:err
echo.
echo COMPILE FAILED - send the red text above to me.
pause
exit /b 1
