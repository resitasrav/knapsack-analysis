@echo off
chcp 65001 >nul
cd /d "%~dp0"
powershell -NoProfile -Command "$py = '\\?\' + (Join-Path (Get-Location).Path '.venv\Scripts\python.exe'); & $py deneme.py; Write-Host '================ OTOMATIK DOGRULUK TESTLERI (unittest) ================'; & $py -m unittest discover -v"
echo.
if /I not "%~1"=="--no-pause" pause
