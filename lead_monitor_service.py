#!/usr/bin/env python3
"""
BRIX Lead Monitor Service
Monitors Google Sheets for new lead entries and sends Telegram notifications
"""

import os
import sys
import time
import json
import signal
import argparse
from datetime import datetime
from sheets_monitor import SheetsMonitor

class LeadMonitorService:
    def __init__(self, config_file="monitor_config.json"):
        self.config_file = config_file
        self.monitor = None
        self.running = False
        self.config = self.load_config()
        
        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def load_config(self):
        """Load configuration from file"""
        default_config = {
            "sheets": [],
            "telegram": {
                "bot_token": os.getenv("TELEGRAM_BOT_TOKEN", ""),
                "chat_id": os.getenv("TELEGRAM_CHAT_ID", "")
            },
            "check_interval": 60,
            "log_level": "INFO"
        }
        
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    # Merge with defaults
                    for key, value in default_config.items():
                        if key not in config:
                            config[key] = value
                    return config
            except Exception as e:
                print(f"Error loading config: {e}")
                return default_config
        
        return default_config
    
    def save_config(self):
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def add_sheet(self, url, name, columns=None):
        """Add a sheet to monitor"""
        sheet_config = {
            "url": url,
            "name": name,
            "columns": columns or ["Name", "Email", "Phone", "Company", "Message"],
            "enabled": True,
            "added": datetime.now().isoformat()
        }
        
        # Check if sheet already exists
        for sheet in self.config["sheets"]:
            if sheet["url"] == url:
                print(f"Sheet {name} already exists, updating...")
                sheet.update(sheet_config)
                return True
        
        self.config["sheets"].append(sheet_config)
        return self.save_config()
    
    def remove_sheet(self, name):
        """Remove a sheet from monitoring"""
        self.config["sheets"] = [s for s in self.config["sheets"] if s["name"] != name]
        return self.save_config()
    
    def list_sheets(self):
        """List all monitored sheets"""
        if not self.config["sheets"]:
            print("No sheets configured for monitoring.")
            return
        
        print("\n📊 Monitored Sheets:")
        print("-" * 50)
        for i, sheet in enumerate(self.config["sheets"], 1):
            status = "🟢 Enabled" if sheet.get("enabled", True) else "🔴 Disabled"
            print(f"{i}. {sheet['name']} - {status}")
            print(f"   URL: {sheet['url'][:50]}...")
            print(f"   Columns: {', '.join(sheet.get('columns', []))}")
            print()
    
    def start_monitoring(self):
        """Start the monitoring service"""
        if not self.config["telegram"]["bot_token"] or not self.config["telegram"]["chat_id"]:
            print("❌ Telegram credentials not configured!")
            print("Please set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID environment variables")
            return False
        
        if not self.config["sheets"]:
            print("❌ No sheets configured for monitoring!")
            print("Use --add-sheet to add sheets to monitor")
            return False
        
        print("🚀 Starting BRIX Lead Monitor Service")
        print(f"📊 Monitoring {len(self.config['sheets'])} sheet(s)")
        print(f"⏱️ Check interval: {self.config['check_interval']} seconds")
        print(f"📱 Telegram chat ID: {self.config['telegram']['chat_id']}")
        print("-" * 50)
        
        # Initialize monitor
        self.monitor = SheetsMonitor(
            self.config["telegram"]["bot_token"],
            self.config["telegram"]["chat_id"],
            self.config["check_interval"]
        )
        
        self.running = True
        
        try:
            while self.running:
                for sheet_config in self.config["sheets"]:
                    if not sheet_config.get("enabled", True):
                        continue
                    
                    try:
                        new_entries = self.monitor.check_for_new_entries(
                            sheet_config["url"],
                            sheet_config["name"]
                        )
                        
                        for entry in new_entries:
                            lead_message = self.monitor.generate_lead_message(entry)
                            success = self.monitor.send_telegram_message(lead_message)
                            
                            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            if success:
                                print(f"[{timestamp}] ✅ Notification sent for: {entry.get('Name', 'Unknown')} from {sheet_config['name']}")
                            else:
                                print(f"[{timestamp}] ❌ Failed to send notification for: {entry.get('Name', 'Unknown')}")
                        
                        if new_entries:
                            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 📊 Processed {len(new_entries)} new entries from {sheet_config['name']}")
                    
                    except Exception as e:
                        print(f"❌ Error monitoring {sheet_config['name']}: {e}")
                
                time.sleep(self.config["check_interval"])
        
        except KeyboardInterrupt:
            print("\n🛑 Monitoring stopped by user")
        except Exception as e:
            print(f"❌ Monitoring error: {e}")
        finally:
            self.running = False
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        print(f"\n🛑 Received signal {signum}, shutting down gracefully...")
        self.running = False
    
    def test_telegram(self):
        """Test Telegram connection"""
        if not self.config["telegram"]["bot_token"] or not self.config["telegram"]["chat_id"]:
            print("❌ Telegram credentials not configured!")
            return False
        
        monitor = SheetsMonitor(
            self.config["telegram"]["bot_token"],
            self.config["telegram"]["chat_id"]
        )
        
        test_message = f"🤖 **BRIX Lead Monitor Test**\n\n✅ Service is working correctly!\n⏰ Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        success = monitor.send_telegram_message(test_message)
        
        if success:
            print("✅ Test message sent successfully!")
        else:
            print("❌ Failed to send test message!")
        
        return success

def main():
    parser = argparse.ArgumentParser(description="BRIX Lead Monitor Service")
    parser.add_argument("--start", action="store_true", help="Start monitoring service")
    parser.add_argument("--add-sheet", nargs=2, metavar=("URL", "NAME"), help="Add sheet to monitor")
    parser.add_argument("--remove-sheet", metavar="NAME", help="Remove sheet from monitoring")
    parser.add_argument("--list-sheets", action="store_true", help="List monitored sheets")
    parser.add_argument("--test-telegram", action="store_true", help="Test Telegram connection")
    parser.add_argument("--config", default="monitor_config.json", help="Configuration file path")
    parser.add_argument("--interval", type=int, default=60, help="Check interval in seconds")
    
    args = parser.parse_args()
    
    service = LeadMonitorService(args.config)
    
    if args.interval != 60:
        service.config["check_interval"] = args.interval
        service.save_config()
    
    if args.add_sheet:
        url, name = args.add_sheet
        if service.add_sheet(url, name):
            print(f"✅ Added sheet '{name}' to monitoring")
        else:
            print(f"❌ Failed to add sheet '{name}'")
    
    elif args.remove_sheet:
        if service.remove_sheet(args.remove_sheet):
            print(f"✅ Removed sheet '{args.remove_sheet}' from monitoring")
        else:
            print(f"❌ Failed to remove sheet '{args.remove_sheet}'")
    
    elif args.list_sheets:
        service.list_sheets()
    
    elif args.test_telegram:
        service.test_telegram()
    
    elif args.start:
        service.start_monitoring()
    
    else:
        parser.print_help()
        print("\n🚀 Quick Start:")
        print("1. python lead_monitor_service.py --add-sheet 'https://docs.google.com/...' 'My Leads'")
        print("2. python lead_monitor_service.py --test-telegram")
        print("3. python lead_monitor_service.py --start")

if __name__ == "__main__":
    main()