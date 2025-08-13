#!/bin/bash

echo "🔨 Building BRIX Installer Executable..."
echo

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Please install Python first."
    exit 1
fi

# Install PyInstaller if not available
echo "📦 Installing PyInstaller..."
python3 -m pip install pyinstaller

# Build the installer
echo "🚀 Building installer..."
python3 build_installer.py

if [ $? -ne 0 ]; then
    echo "❌ Build failed!"
    exit 1
fi

echo
echo "✅ Build completed successfully!"
echo "📁 Check the 'dist' folder for BRIX_Installer"
echo