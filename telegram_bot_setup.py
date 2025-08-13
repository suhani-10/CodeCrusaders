import requests
import json
from typing import Dict, Optional

class TelegramBotSetup:
    def __init__(self, bot_token: str):
        self.bot_token = bot_token
        self.base_url = f"https://api.telegram.org/bot{bot_token}"
    
    def get_bot_info(self) -> Optional[Dict]:
        """Get bot information"""
        try:
            response = requests.get(f"{self.base_url}/getMe")
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error getting bot info: {e}")
            return None
    
    def get_updates(self) -> Optional[Dict]:
        """Get recent updates to find chat ID"""
        try:
            response = requests.get(f"{self.base_url}/getUpdates")
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error getting updates: {e}")
            return None
    
    def send_test_message(self, chat_id: str, message: str = "🤖 BRIX Lead Monitor is now active!") -> bool:
        """Send a test message"""
        url = f"{self.base_url}/sendMessage"
        data = {
            "chat_id": chat_id,
            "text": message,
            "parse_mode": "Markdown"
        }
        
        try:
            response = requests.post(url, json=data)
            return response.status_code == 200
        except Exception as e:
            print(f"Error sending test message: {e}")
            return False
    
    def setup_webhook(self, webhook_url: str) -> bool:
        """Setup webhook for real-time updates (optional)"""
        url = f"{self.base_url}/setWebhook"
        data = {"url": webhook_url}
        
        try:
            response = requests.post(url, json=data)
            return response.status_code == 200
        except Exception as e:
            print(f"Error setting webhook: {e}")
            return False

def interactive_setup():
    """Interactive setup for Telegram bot"""
    print("🤖 BRIX Telegram Bot Setup")
    print("=" * 40)
    
    # Get bot token
    bot_token = input("Enter your Telegram Bot Token (from @BotFather): ").strip()
    
    if not bot_token:
        print("❌ Bot token is required!")
        return
    
    setup = TelegramBotSetup(bot_token)
    
    # Test bot token
    print("\n🔍 Testing bot token...")
    bot_info = setup.get_bot_info()
    
    if not bot_info or not bot_info.get('ok'):
        print("❌ Invalid bot token!")
        return
    
    bot_name = bot_info['result']['username']
    print(f"✅ Bot token valid! Bot name: @{bot_name}")
    
    # Get chat ID
    print(f"\n📱 To get your Chat ID:")
    print(f"1. Send a message to @{bot_name}")
    print(f"2. Press Enter to check for messages...")
    
    input("Press Enter when you've sent a message to the bot...")
    
    updates = setup.get_updates()
    
    if updates and updates.get('ok') and updates['result']:
        chat_ids = []
        for update in updates['result']:
            if 'message' in update:
                chat_id = update['message']['chat']['id']
                chat_name = update['message']['chat'].get('first_name', 'Unknown')
                chat_ids.append((chat_id, chat_name))
        
        if chat_ids:
            print(f"\n📋 Found {len(chat_ids)} chat(s):")
            for i, (chat_id, name) in enumerate(chat_ids, 1):
                print(f"{i}. {name} (ID: {chat_id})")
            
            if len(chat_ids) == 1:
                selected_chat_id = str(chat_ids[0][0])
            else:
                choice = input(f"\nSelect chat (1-{len(chat_ids)}): ")
                try:
                    selected_chat_id = str(chat_ids[int(choice)-1][0])
                except (ValueError, IndexError):
                    print("❌ Invalid selection!")
                    return
            
            # Test message
            print(f"\n📤 Sending test message to chat ID: {selected_chat_id}")
            success = setup.send_test_message(selected_chat_id)
            
            if success:
                print("✅ Test message sent successfully!")
                print(f"\n🔧 Add these to your config.env file:")
                print(f"TELEGRAM_BOT_TOKEN={bot_token}")
                print(f"TELEGRAM_CHAT_ID={selected_chat_id}")
                
                # Save to config file
                try:
                    with open("config.env", "a") as f:
                        f.write(f"\n# Telegram Configuration (Auto-generated)\n")
                        f.write(f"TELEGRAM_BOT_TOKEN={bot_token}\n")
                        f.write(f"TELEGRAM_CHAT_ID={selected_chat_id}\n")
                    print("✅ Configuration saved to config.env")
                except Exception as e:
                    print(f"⚠️ Could not save to config.env: {e}")
                
            else:
                print("❌ Failed to send test message!")
        else:
            print("❌ No messages found. Please send a message to the bot first.")
    else:
        print("❌ Could not retrieve updates. Please try again.")

if __name__ == "__main__":
    interactive_setup()