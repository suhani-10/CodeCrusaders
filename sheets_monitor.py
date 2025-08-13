import os
import time
import json
import requests
import pandas as pd
from datetime import datetime
from typing import Dict, List, Optional

class SheetsMonitor:
    def __init__(self, bot_token: str, chat_id: str, check_interval: int = 60):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.check_interval = check_interval
        self.last_row_count = {}
        self.processed_entries = set()
        
    def get_sheet_data(self, sheet_url: str) -> Optional[pd.DataFrame]:
        """Extract data from Google Sheets URL"""
        try:
            if "docs.google.com" not in sheet_url:
                return None
            
            file_id = sheet_url.split("/d/")[1].split("/")[0]
            export_url = f"https://docs.google.com/spreadsheets/d/{file_id}/export?format=csv"
            
            df = pd.read_csv(export_url)
            return df
        except Exception as e:
            print(f"Error fetching sheet data: {e}")
            return None
    
    def generate_lead_message(self, lead_data: Dict) -> str:
        """Generate personalized lead message"""
        name = lead_data.get('Name', 'New Lead')
        email = lead_data.get('Email', 'Not provided')
        phone = lead_data.get('Phone', 'Not provided')
        company = lead_data.get('Company', 'Not provided')
        message = lead_data.get('Message', 'No message')
        
        lead_msg = f"""🚀 **NEW LEAD ALERT!**

👤 **Name:** {name}
📧 **Email:** {email}
📱 **Phone:** {phone}
🏢 **Company:** {company}
💬 **Message:** {message}

⏰ **Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

🎯 **Action Required:** Follow up within 24 hours for best conversion rates!"""
        
        return lead_msg
    
    def send_telegram_message(self, message: str) -> bool:
        """Send message to Telegram"""
        url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
        data = {
            "chat_id": self.chat_id,
            "text": message,
            "parse_mode": "Markdown"
        }
        
        try:
            response = requests.post(url, json=data, timeout=10)
            return response.status_code == 200
        except Exception as e:
            print(f"Failed to send Telegram message: {e}")
            return False
    
    def check_for_new_entries(self, sheet_url: str, sheet_name: str = "default") -> List[Dict]:
        """Check for new entries in the sheet"""
        df = self.get_sheet_data(sheet_url)
        if df is None:
            return []
        
        current_row_count = len(df)
        last_count = self.last_row_count.get(sheet_name, 0)
        
        new_entries = []
        if current_row_count > last_count:
            # Get new rows
            new_rows = df.iloc[last_count:].to_dict('records')
            
            for row in new_rows:
                # Create unique identifier for each entry
                entry_id = f"{sheet_name}_{hash(str(row))}"
                if entry_id not in self.processed_entries:
                    new_entries.append(row)
                    self.processed_entries.add(entry_id)
            
            self.last_row_count[sheet_name] = current_row_count
        
        return new_entries
    
    def monitor_sheet(self, sheet_url: str, sheet_name: str = "default"):
        """Main monitoring function"""
        print(f"🔍 Starting to monitor sheet: {sheet_name}")
        print(f"⏱️ Check interval: {self.check_interval} seconds")
        
        while True:
            try:
                new_entries = self.check_for_new_entries(sheet_url, sheet_name)
                
                for entry in new_entries:
                    lead_message = self.generate_lead_message(entry)
                    success = self.send_telegram_message(lead_message)
                    
                    if success:
                        print(f"✅ Lead notification sent for: {entry.get('Name', 'Unknown')}")
                    else:
                        print(f"❌ Failed to send notification for: {entry.get('Name', 'Unknown')}")
                
                if new_entries:
                    print(f"📊 Processed {len(new_entries)} new entries")
                
            except Exception as e:
                print(f"❌ Error in monitoring loop: {e}")
            
            time.sleep(self.check_interval)

def main():
    # Load configuration
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN", "")
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "")
    
    if not bot_token or not chat_id:
        print("❌ Please set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID environment variables")
        return
    
    # Initialize monitor
    monitor = SheetsMonitor(bot_token, chat_id, check_interval=30)
    
    # Example usage - replace with your actual sheet URL
    sheet_url = input("Enter your Google Sheets URL: ")
    sheet_name = input("Enter sheet name (or press Enter for 'default'): ") or "default"
    
    monitor.monitor_sheet(sheet_url, sheet_name)

if __name__ == "__main__":
    main()