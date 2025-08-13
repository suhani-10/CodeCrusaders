@echo off
echo 🔨 Building BRIX Installer Executable...
echo.

:: Check if Python is available
where python >nul 2>nul
if errorlevel 1 (
    echo ❌ Python not found. Please install Python first.
    pause
    exit /b 1
)

:: Install PyInstaller if not available
echo 📦 Installing PyInstaller...
pip install pyinstaller

:: Build the installer
echo 🚀 Building installer...
python build_installer.py

if errorlevel 1 (
    echo ❌ Build failed!
    pause
    exit /b 1
)

echo.
echo ✅ Build completed successfully!
echo 📁 Check the 'dist' folder for BRIX_Installer.exe
echo.
pause