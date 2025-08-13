import requests
from datetime import datetime

BOT_TOKEN = "7947839669:AAHt9JCcqGIEzmKPvQihKAzvsc8t_7-_W2Q"
CHAT_ID = "-4871810861"

def send_test_message():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    
    message = f"""🚀 **BRIX Lead Monitor Test**

✅ Your Telegram bot is working perfectly!

🤖 **Bot Token:** Configured
📱 **Chat ID:** {CHAT_ID}
⏰ **Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

🎯 Ready to monitor your Google Sheets for new leads!"""
    
    data = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=data, timeout=10)
        if response.status_code == 200:
            print("✅ Test message sent successfully!")
            return True
        else:
            print(f"❌ Failed to send message. Status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error sending message: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Telegram connection...")
    send_test_message()