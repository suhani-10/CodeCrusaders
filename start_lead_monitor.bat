@echo off
echo 🚀 BRIX Lead Monitor Service
echo ============================

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python first.
    pause
    exit /b 1
)

REM Check if config.env exists
if not exist "config.env" (
    echo ⚠️ config.env not found! Creating from template...
    copy "config.env.example" "config.env"
    echo ✅ Please edit config.env with your Telegram credentials
    pause
)

REM Load environment variables from config.env
for /f "usebackq tokens=1,2 delims==" %%a in ("config.env") do (
    if not "%%a"=="" if not "%%a"=="REM" if not "%%a"=="#" (
        set "%%a=%%b"
    )
)

echo 📋 Available Commands:
echo 1. Start monitoring service
echo 2. Add new sheet to monitor
echo 3. List monitored sheets
echo 4. Test Telegram connection
echo 5. Remove sheet from monitoring
echo 6. Exit

set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" (
    echo 🚀 Starting lead monitoring service...
    python lead_monitor_service.py --start
) else if "%choice%"=="2" (
    set /p sheet_url="Enter Google Sheets URL: "
    set /p sheet_name="Enter sheet name: "
    python lead_monitor_service.py --add-sheet "!sheet_url!" "!sheet_name!"
    pause
    goto :start
) else if "%choice%"=="3" (
    python lead_monitor_service.py --list-sheets
    pause
    goto :start
) else if "%choice%"=="4" (
    echo 📤 Testing Telegram connection...
    python lead_monitor_service.py --test-telegram
    pause
    goto :start
) else if "%choice%"=="5" (
    set /p sheet_name="Enter sheet name to remove: "
    python lead_monitor_service.py --remove-sheet "!sheet_name!"
    pause
    goto :start
) else if "%choice%"=="6" (
    echo 👋 Goodbye!
    exit /b 0
) else (
    echo ❌ Invalid choice!
    pause
    goto :start
)

:start
goto :eof