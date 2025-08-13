@echo off
echo 🧠 Setting up BRIX - Bluerope Intelligence Exchange...
echo.

:: Check Python
echo 🔍 Checking Python installation...
where python >nul 2>nul
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.12+ from https://python.org
    echo Press any key to open Python download page...
    pause >nul
    start https://www.python.org/downloads/
    exit /b 1
)

:: Check Python version
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% found

:: Create virtual environment
echo 📦 Setting up virtual environment...
IF NOT EXIST env (
    python -m venv env
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        pause
        exit /b 1
    )
)

:: Activate virtual environment
echo ⚡ Activating virtual environment...
call env\Scripts\activate
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)

:: Upgrade pip and install requirements
echo 💾 Installing dependencies...
python -m pip install --upgrade pip
if errorlevel 1 (
    echo ⚠️ Warning: Failed to upgrade pip
)

pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install requirements
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

:: Check/Install Ollama
echo 🤖 Checking Ollama installation...
where ollama >nul 2>nul
if errorlevel 1 (
    echo 💾 Ollama not found. Please install Ollama:
    echo 1. Visit: https://ollama.com/download
    echo 2. Download and install Ollama for Windows
    echo 3. Restart this installer
    echo.
    echo Press any key to open Ollama download page...
    pause >nul
    start https://ollama.com/download
    exit /b 1
) else (
    echo ✅ Ollama found
    echo 💾 Checking Mistral model...
    ollama list | findstr "mistral" >nul
    if errorlevel 1 (
        echo 💾 Downloading Mistral model (this may take a few minutes)...
        ollama pull mistral:instruct
        if errorlevel 1 (
            echo ❌ Failed to download Mistral model
            echo Please check your internet connection
            pause
            exit /b 1
        )
    ) else (
        echo ✅ Mistral model already available
    )
)

:: Launch BRIX
echo.
echo 🚀 Launching BRIX...
echo 🌐 BRIX will open in your browser at http://localhost:8501
echo ⚠️ Keep this window open while using BRIX
echo.
streamlit run brix_chat.py
if errorlevel 1 (
    echo ❌ Failed to start BRIX
    pause
    exit /b 1
)

echo.
echo 👋 BRIX session ended. Press any key to exit...
pause >nul
