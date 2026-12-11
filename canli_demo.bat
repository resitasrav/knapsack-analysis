@echo off
chcp 65001 >nul
cd /d "%~dp0"
powershell -NoProfile -Command "$py = '\\?\' + (Join-Path (Get-Location).Path '.venv\Scripts\python.exe'); & $py canli_demo.py %*"
