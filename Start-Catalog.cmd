@echo off
cd /d "%~dp0"
python scripts/serve_catalog.py --open
pause
