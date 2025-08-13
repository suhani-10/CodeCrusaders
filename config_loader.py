"""
Configuration loader for BRIX
Loads environment variables from config.env file
"""

import os
from pathlib import Path

def load_config():
    """Load configuration from config.env file"""
    config_file = Path(__file__).parent / "config.env"
    
    if config_file.exists():
        with open(config_file, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()

def get_config(key, default=None):
    """Get configuration value"""
    return os.getenv(key, default)

# Load config when module is imported
load_config()