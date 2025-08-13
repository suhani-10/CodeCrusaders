# 🚀 BRIX Lead Monitor Setup Guide

Automatically send Telegram notifications when new leads are added to your Google Sheets!

## 📋 Quick Setup (5 minutes)

### Step 1: Create Telegram Bot
1. Open Telegram and message [@BotFather](https://t.me/BotFather)
2. Send `/newbot` and follow the instructions
3. Choose a name like "BRIX Lead Monitor"
4. Choose a username like "your_company_lead_bot"
5. **Save the bot token** (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### Step 2: Get Your Chat ID
1. Send a message to your new bot
2. Run the interactive setup:
   ```bash
   python telegram_bot_setup.py
   ```
3. Follow the prompts to get your Chat ID

### Step 3: Configure Environment
1. Copy `config.env.example` to `config.env`
2. Add your credentials:
   ```env
   TELEGRAM_BOT_TOKEN=your_bot_token_here
   TELEGRAM_CHAT_ID=your_chat_id_here
   ```

### Step 4: Prepare Google Sheet
1. Create or open your Google Sheet
2. Make it publicly viewable: **Share → Anyone with link can view**
3. Recommended columns:
   - Name
   - Email  
   - Phone
   - Company
   - Message
   - Timestamp (optional)

### Step 5: Start Monitoring
**Option A: Use the GUI (Recommended)**
```bash
streamlit run brix_chat.py
```
Then select "📡 Monitor Google Sheet" from the sidebar.

**Option B: Use Command Line**
```bash
# Add your sheet
python lead_monitor_service.py --add-sheet "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID" "My Leads"

# Test Telegram
python lead_monitor_service.py --test-telegram

# Start monitoring
python lead_monitor_service.py --start
```

**Option C: Use Windows Batch File**
```bash
start_lead_monitor.bat
```

## 🎯 Features

### ✅ What It Does
- **Real-time monitoring** of Google Sheets
- **Instant Telegram notifications** for new leads
- **Customizable check intervals** (30-3600 seconds)
- **Multiple sheet support**
- **Rich lead information** in notifications
- **Error handling and logging**

### 📱 Notification Format
```
🚀 NEW LEAD ALERT!

👤 Name: John Doe
📧 Email: john@example.com
📱 Phone: +1234567890
🏢 Company: ABC Corp
💬 Message: Interested in your services

⏰ Time: 2024-01-15 14:30:25

🎯 Action Required: Follow up within 24 hours for best conversion rates!
```

## 🛠️ Advanced Configuration

### Multiple Sheets
```bash
# Add multiple sheets
python lead_monitor_service.py --add-sheet "https://docs.google.com/..." "Website Leads"
python lead_monitor_service.py --add-sheet "https://docs.google.com/..." "Social Media Leads"
python lead_monitor_service.py --add-sheet "https://docs.google.com/..." "Event Leads"

# List all sheets
python lead_monitor_service.py --list-sheets

# Remove a sheet
python lead_monitor_service.py --remove-sheet "Website Leads"
```

### Custom Check Intervals
```bash
# Check every 30 seconds (more responsive)
python lead_monitor_service.py --start --interval 30

# Check every 5 minutes (less resource intensive)
python lead_monitor_service.py --start --interval 300
```

### Running as Background Service

**Windows (using Task Scheduler):**
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (e.g., "At startup")
4. Set action: Start program
5. Program: `python`
6. Arguments: `lead_monitor_service.py --start`
7. Start in: `C:\path\to\BRIX_Installer`

**Linux/Mac (using systemd or cron):**
```bash
# Add to crontab for startup
@reboot cd /path/to/BRIX_Installer && python lead_monitor_service.py --start
```

## 🔧 Troubleshooting

### Common Issues

**❌ "Telegram credentials not configured"**
- Check your `config.env` file
- Ensure bot token and chat ID are correct
- Run `python telegram_bot_setup.py` to verify

**❌ "Connection failed" for Google Sheets**
- Ensure sheet is publicly viewable
- Check the URL format
- Try accessing the sheet in incognito mode

**❌ "No new entries detected"**
- The system only detects NEW entries after monitoring starts
- Add a test entry to your sheet
- Check the terminal for logs

**❌ Bot not responding**
- Verify bot token with @BotFather
- Make sure you've sent at least one message to the bot
- Check if bot is blocked or deleted

### Debug Mode
```bash
# Run with verbose logging
python lead_monitor_service.py --start --interval 10
```

## 📊 Sheet Format Examples

### Basic Lead Sheet
| Name | Email | Phone | Company | Message |
|------|-------|-------|---------|---------|
| John Doe | john@example.com | +1234567890 | ABC Corp | Interested in services |
| Jane Smith | jane@company.com | +0987654321 | XYZ Ltd | Need a quote |

### Advanced Lead Sheet
| Timestamp | Name | Email | Phone | Company | Source | Message | Priority |
|-----------|------|-------|-------|---------|--------|---------|----------|
| 2024-01-15 14:30 | John Doe | john@example.com | +1234567890 | ABC Corp | Website | Interested in services | High |

## 🚀 Pro Tips

1. **Set appropriate intervals**: 30-60 seconds for high-volume, 5+ minutes for low-volume
2. **Use descriptive sheet names**: "Website Leads", "Event Leads", etc.
3. **Test regularly**: Use the test notification feature
4. **Monitor logs**: Check terminal output for issues
5. **Backup configuration**: Save your `monitor_config.json` file

## 📞 Support

If you encounter issues:
1. Check this guide first
2. Run the test functions
3. Check terminal logs
4. Verify all credentials

## 🎉 You're All Set!

Your BRIX Lead Monitor is now ready to capture every lead and notify you instantly via Telegram. Never miss another opportunity!

---
*Created by BRIX - Bluerope Intelligence Exchange*