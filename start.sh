#!/bin/bash
set -e  # Exit on any error

echo "🧠 Starting BRIX - Bluerope Intelligence Exchange setup..."
echo

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check Python
echo "🔍 Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python3 not found. Please install Python 3.12+ and rerun this script.${NC}"
    echo "Visit: https://www.python.org/downloads/"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | cut -d' ' -f2)
echo -e "${GREEN}✅ Python $PYTHON_VERSION found${NC}"

# Install pip if needed
echo "📦 Ensuring pip is available..."
python3 -m ensurepip --upgrade 2>/dev/null || true

# Create virtual environment
echo "📦 Setting up virtual environment..."
if [ ! -d "env" ]; then
    python3 -m venv env
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ Failed to create virtual environment${NC}"
        exit 1
    fi
fi

source env/bin/activate
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Failed to activate virtual environment${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Virtual environment activated${NC}"

# Upgrade pip and install requirements
echo "💾 Installing dependencies..."
python -m pip install --upgrade pip
if [ $? -ne 0 ]; then
    echo -e "${YELLOW}⚠️ Warning: Failed to upgrade pip${NC}"
fi

pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Failed to install requirements${NC}"
    echo "Please check your internet connection and try again"
    exit 1
fi

echo -e "${GREEN}✅ Dependencies installed successfully${NC}"

# Check/Install Ollama
echo "🤖 Checking Ollama installation..."
if ! command -v ollama &> /dev/null; then
    echo "📦 Installing Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ Failed to install Ollama${NC}"
        echo "Please install manually from: https://ollama.com/download"
        exit 1
    fi
else
    echo -e "${GREEN}✅ Ollama already installed${NC}"
fi

# Pull Mistral if not exists
echo "🤖 Checking Mistral model..."
if ! ollama list | grep -q 'mistral'; then
    echo "📥 Downloading Mistral model (this may take a few minutes)..."
    ollama pull mistral:instruct
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ Failed to download Mistral model${NC}"
        echo "Please check your internet connection"
        exit 1
    fi
else
    echo -e "${GREEN}✅ Mistral model already available${NC}"
fi

# Start Streamlit app
echo
echo -e "${BLUE}🚀 Launching BRIX...${NC}"
echo -e "${BLUE}🌐 BRIX will open in your browser at http://localhost:8501${NC}"
echo -e "${YELLOW}⚠️ Keep this terminal open while using BRIX${NC}"
echo

streamlit run brix_chat.py
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Failed to start BRIX${NC}"
    exit 1
fi

echo
echo -e "${BLUE}👋 BRIX session ended${NC}"
