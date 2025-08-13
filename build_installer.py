#!/usr/bin/env python3
"""
Build script to create BRIX installer executable
Requires PyInstaller: pip install pyinstaller
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def build_installer():
    """Build the BRIX installer executable"""
    
    print("🔨 Building BRIX Installer...")
    
    # Get current directory
    current_dir = Path(__file__).parent
    
    # Check if PyInstaller is installed
    try:
        import PyInstaller
    except ImportError:
        print("❌ PyInstaller not found. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"])
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",                    # Single executable
        "--windowed",                   # No console window
        "--name=BRIX_Installer",        # Output name
        "--icon=brix_icon.ico",         # Icon (if exists)
        "--add-data=brix_chat.py;.",    # Include BRIX files
        "--add-data=requirements.txt;.",
        "--add-data=start.bat;.",
        "--add-data=start.sh;.",
        "brix_installer.py"
    ]
    
    # Remove icon parameter if icon doesn't exist
    if not (current_dir / "brix_icon.ico").exists():
        cmd = [c for c in cmd if not c.startswith("--icon")]
    
    print("🚀 Running PyInstaller...")
    try:
        subprocess.run(cmd, cwd=current_dir, check=True)
        print("✅ Installer built successfully!")
        print(f"📦 Executable location: {current_dir / 'dist' / 'BRIX_Installer.exe'}")
        
        # Create a simple batch file to run the installer
        batch_content = """@echo off
echo 🧠 BRIX Installer - Bluerope Intelligence Exchange
echo.
echo Starting installer...
BRIX_Installer.exe
pause
"""
        with open(current_dir / "dist" / "Install_BRIX.bat", "w") as f:
            f.write(batch_content)
        
        print("✅ Installation batch file created!")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False
    
    return True

def create_icon():
    """Create a simple icon file if it doesn't exist"""
    icon_path = Path(__file__).parent / "brix_icon.ico"
    if not icon_path.exists():
        print("ℹ️  No icon file found. You can add 'brix_icon.ico' for a custom icon.")

if __name__ == "__main__":
    create_icon()
    build_installer()