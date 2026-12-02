@echo off
if /I "%~1"=="--verify-only" (
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Publish-Assets.ps1" -VerifyOnly
) else (
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Publish-Assets.ps1"
)
exit /b %errorlevel%
