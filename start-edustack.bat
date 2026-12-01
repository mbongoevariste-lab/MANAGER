@echo off
setlocal
cd /d "%~dp0"
set DB_ENGINE=sqlite
pythonw index.py
endlocal

