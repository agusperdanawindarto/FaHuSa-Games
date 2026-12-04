@echo off
cd /d "%~dp0"
where py >nul 2>&1
if not errorlevel 1 (py -3 start_game.py & goto end)
where python >nul 2>&1
if not errorlevel 1 (python start_game.py & goto end)
echo Python 3 belum terpasang. Instal Python 3 dari python.org.
:end
pause
