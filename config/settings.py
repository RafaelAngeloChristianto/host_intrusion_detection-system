"""
Configuration management for SentinelWatch
"""

import os
import json

class Settings:
    def __init__(self):
        self.config_file = "config.json"
        self.load_config()
        
    def load_config(self):
        """Load configuration from file or use defaults"""
        default_config = {
            "monitoring": {
                "file_paths": [
                    "C:\\Windows\\System32",
                    "C:\\Program Files",
                    "C:\\Users\\*\\AppData\\Roaming\\Microsoft\\Windows\\Start Menu\\Programs\\Startup"
                ],
                "registry_keys": [
                    "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Run",
                    "HKEY_CURRENT_USER\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Run"
                ],
                "process_threshold": 80,  # CPU percentage
                "memory_threshold": 1024,  # MB
                "scan_interval": 30  # seconds
            },
            "alerts": {
                "email_enabled": False,
                "email_smtp": "smtp.gmail.com",
                "email_port": 587,
                "email_user": "",
                "email_password": "",
                "email_recipients": [],
                "desktop_notifications": True
            },
            "database": {
                "type": "sqlite",
                "path": "sentinelwatch.db"
            },
            "logging": {
                "level": "INFO",
                "file": "sentinelwatch.log",
                "max_size": 10485760  # 10MB
            }
        }
        
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = default_config
            self.save_config()
            
    def save_config(self):
        """Save current configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=4)
            
    def get(self, key_path, default=None):
        """Get configuration value using dot notation"""
        keys = key_path.split('.')
        value = self.config
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value