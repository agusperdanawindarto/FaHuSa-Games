@echo off
cd /d "%~dp0"
start "FaHuSa Games" http://localhost:8770/
python -m http.server 8770 --bind 127.0.0.1
pause
