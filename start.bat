@echo off
title PrepMaster - BTech CSE Placement Prep App
color 0A

set "PATH=%LOCALAPPDATA%\Programs\Python\Python312;%LOCALAPPDATA%\Programs\Python\Python312\Scripts;%LOCALAPPDATA%\Programs\nodejs;%PATH%"

echo.
echo ====================================================
echo       PrepMaster - BTech CSE Placement Prep
echo ====================================================
echo.

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.10+ from https://python.org
    pause
    exit /b 1
)

node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js is not installed or not in PATH
    echo Please install Node.js 18+ from https://nodejs.org
    pause
    exit /b 1
)

echo [1/4] Checking Python dependencies...
cd /d "%~dp0backend"
python -c "import fastapi, uvicorn, sqlalchemy, dotenv" >nul 2>&1
if %errorlevel% neq 0 (
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install Python dependencies
        pause
        exit /b 1
    )
)

echo [2/4] Setting up .env file...
if not exist ".env" (
    copy ".env.example" ".env" >nul
)

echo [3/4] Checking frontend dependencies...
cd /d "%~dp0frontend"
if not exist "node_modules" (
    call npm install
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install frontend dependencies
        pause
        exit /b 1
    )
)

echo [4/4] Starting PrepMaster...
echo.
echo Backend API:  http://localhost:8000
echo Frontend UI:  http://localhost:3000
echo.

start "PrepMaster Backend" cmd /k "cd /d "%~dp0backend" && set PATH=%PATH% && python main.py"
timeout /t 3 /nobreak >nul

cd /d "%~dp0frontend"
start "PrepMaster Frontend" cmd /k "set PATH=%PATH% && npm run dev"
timeout /t 4 /nobreak >nul

start "" "http://localhost:3000"

echo.
echo PrepMaster is running! Open http://localhost:3000 in your browser.
echo.
pause
