@echo off
setlocal DisableDelayedExpansion
cd /d "%~dp0"
set "GIT_CONFIG_COUNT=4"
set "GIT_CONFIG_KEY_0=safe.directory"
set "GIT_CONFIG_VALUE_0=%CD%"
set "GIT_CONFIG_KEY_1=http.sslBackend"
set "GIT_CONFIG_VALUE_1=openssl"
set "GIT_CONFIG_KEY_2=credential.helper"
set "GIT_CONFIG_VALUE_2="
set "GIT_CONFIG_KEY_3=credential.helper"
set "GIT_CONFIG_VALUE_3=!gh auth git-credential"
python scripts/check_release.py
if errorlevel 1 exit /b 1
if /I "%~1"=="--verify-only" exit /b 0
set "assetDirty="
for /f "delims=" %%D in ('git status --porcelain') do set "assetDirty=yes"
if defined assetDirty (
  echo Source changes are uncommitted. Review and commit before publishing.
  exit /b 1
)
gh auth status >nul 2>nul
if errorlevel 1 (
  echo Run this from the PowerShell session where GitHub CLI login succeeded.
  exit /b 1
)
gh repo view kingz117711/Ragna-Tactics-Assets --json nameWithOwner >nul 2>nul
if errorlevel 1 (
  gh repo create kingz117711/Ragna-Tactics-Assets --private --source . --remote origin --push --description "Verified native map assets and agent build briefs for Ragna Tactics"
  if errorlevel 1 exit /b 1
) else (
  set "assetOrigin="
  for /f "delims=" %%U in ('git remote get-url origin 2^>nul') do set "assetOrigin=%%U"
)
git remote get-url origin > ".git\asset-origin.txt"
findstr /x /c:"https://github.com/kingz117711/Ragna-Tactics-Assets.git" /c:"https://github.com/kingz117711/Ragna-Tactics-Assets" ".git\asset-origin.txt" >nul
if errorlevel 1 (
  echo The existing origin does not match the prepared asset repository. Stop and review it.
  exit /b 1
)
git push -u origin main
if errorlevel 1 exit /b 1
gh release view map-sources-v2 --repo kingz117711/Ragna-Tactics-Assets >nul 2>nul
if errorlevel 1 (
  gh release create map-sources-v2 --repo kingz117711/Ragna-Tactics-Assets --target main --title "Native map source handoff v2" --notes-file docs/RELEASE-NOTES.md
  if errorlevel 1 exit /b 1
)
gh release view map-sources-v2 --repo kingz117711/Ragna-Tactics-Assets --json assets --jq ".assets[].name" > ".git\uploaded-assets.txt"
if errorlevel 1 exit /b 1
for %%F in ("packages\*.zip" "packages\SHA256SUMS.txt") do (
  findstr /x /c:"%%~nxF" ".git\uploaded-assets.txt" >nul
  if errorlevel 1 (
    gh release upload map-sources-v2 "%%~fF" --repo kingz117711/Ragna-Tactics-Assets
    if errorlevel 1 exit /b 1
  )
)
echo Published: https://github.com/kingz117711/Ragna-Tactics-Assets/releases/tag/map-sources-v2
