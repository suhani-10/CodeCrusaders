# BRIX Installer - Bluerope Intelligence Exchange

🧠 **BRIX** is an advanced AI assistant that combines the power of local AI models with intelligent automation capabilities.

## Features

- 🤖 **AI Chat Assistant** with persistent memory
- 📊 **Spreadsheet Analysis** & automation
- 📄 **Document Summarization** (PDF, TXT, CSV)
- 🌐 **Web Search Integration**
- 🔧 **Custom AI Agent Creation**
- 📡 **Real-time Google Sheets Monitoring**
- 📱 **Telegram Integration**

## Installation Methods

### Method 1: Automated Installer (Recommended)

#### Windows
1. Double-click `start.bat`
2. Follow the on-screen instructions
3. BRIX will automatically open in your browser

#### Linux/Mac
1. Open terminal in the BRIX_Installer folder
2. Run: `bash start.sh`
3. BRIX will automatically open in your browser

### Method 2: GUI Installer (.exe)

1. Install PyInstaller: `pip install pyinstaller`
2. Run: `python build_installer.py`
3. Execute the generated `BRIX_Installer.exe`

### Method 3: Manual Installation

1. **Install Python 3.8+** from [python.org](https://python.org)
2. **Install Ollama** from [ollama.com](https://ollama.com)
3. **Create virtual environment:**
   ```bash
   python -m venv env
   source env/bin/activate  # Linux/Mac
   env\\Scripts\\activate     # Windows
   ```
4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
5. **Download AI model:**
   ```bash
   ollama pull mistral:instruct
   ```
6. **Run BRIX:**
   ```bash
   streamlit run brix_chat.py
   ```

## Configuration

### Environment Variables

Copy `config.env.example` to `config.env` and configure:

```env
# Telegram Bot (Optional)
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here

# Ollama Settings
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=mistral:instruct

# Streamlit Settings
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=localhost
```

### Telegram Setup (Optional)

1. Create a bot with [@BotFather](https://t.me/BotFather)
2. Get your bot token
3. Get your chat ID by messaging [@userinfobot](https://t.me/userinfobot)
4. Add credentials to `config.env`

## Requirements

- **Python 3.8+**
- **Internet connection** (for initial setup)
- **Ollama** (automatically installed on Linux/Mac)
- **4GB+ RAM** (recommended)

## Troubleshooting

### Common Issues

1. **"Python not found"**
   - Install Python from [python.org](https://python.org)
   - Ensure Python is added to PATH

2. **"Ollama connection failed"**
   - Install Ollama from [ollama.com](https://ollama.com)
   - Run: `ollama pull mistral:instruct`

3. **"Dependencies installation failed"**
   - Check internet connection
   - Try: `pip install --upgrade pip`
   - Run installer again

4. **"Port 8501 already in use"**
   - Close other Streamlit applications
   - Or change port in config.env

### Getting Help

- 📧 Email: contact@bluerope.in
- 🌐 Website: [bluerope.in](https://bluerope.in)
- 📱 Telegram: Contact support through the app

## File Structure

```
BRIX_Installer/
├── brix_chat.py           # Main application
├── brix_installer.py      # GUI installer
├── build_installer.py     # Build .exe installer
├── config_loader.py       # Configuration loader
├── requirements.txt       # Python dependencies
├── start.bat             # Windows launcher
├── start.sh              # Linux/Mac launcher
├── config.env.example    # Configuration template
└── README.md             # This file
```

## Development

### Building the Installer

```bash
# Install build dependencies
pip install pyinstaller

# Build the installer
python build_installer.py

# The installer will be created in dist/BRIX_Installer.exe
```

### Adding Features

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

© 2024 Bluerope. All rights reserved.

## Version History

- **v1.0.0** - Initial release
- **v1.1.0** - Added GUI installer and improved error handling
- **v1.2.0** - Enhanced configuration system and Telegram integration

---

**Made with ❤️ by Bluerope Team**