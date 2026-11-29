@echo off
title PrepMaster - Unified Production App
color 0B

set "PATH=%LOCALAPPDATA%\Programs\Python\Python312;%LOCALAPPDATA%\Programs\Python\Python312\Scripts;%LOCALAPPDATA%\Programs\nodejs;%PATH%"

echo.
echo ====================================================
echo   PrepMaster - Unified Production Launcher (1 Port)
echo ====================================================
echo.

cd /d "%~dp0frontend"
if not exist "dist\index.html" (
    echo [1/2] Building React frontend...
    if not exist "node_modules" call npm install
    call npm run build
)

echo [2/2] Starting unified PrepMaster server at http://localhost:8000 ...
cd /d "%~dp0backend"
start "" "http://localhost:8000"
python main.py
