@echo off
setlocal
cd /d "%~dp0" || exit /b 1
py -3 -V >nul 2>&1
if errorlevel 1 (
  python -B setup_project.py
) else (
  py -3 -B setup_project.py
)
set "result=%errorlevel%"
pause
exit /b %result%
