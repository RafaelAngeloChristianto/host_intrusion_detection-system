"""
Desktop notification system
"""

import win32gui
import win32con
from config.settings import Settings
from utils.logger import get_logger

class DesktopNotifier:
    def __init__(self):
        self.settings = Settings()
        self.logger = get_logger(__name__)
        
    def show_alert(self, alert):
        """Show desktop notification"""
        if not self.settings.get('alerts.desktop_notifications'):
            return
            
        try:
            title = f"SentinelWatch - {alert['severity'].upper()}"
            message = f"{alert['type']}: {alert['message']}"
            
            # Simple message box for demonstration
            # In production, you might want to use a proper notification library
            win32gui.MessageBox(
                0, 
                message, 
                title, 
                win32con.MB_OK | win32con.MB_ICONWARNING | win32con.MB_TOPMOST
            )
            
            self.logger.info(f"Desktop notification shown for {alert['type']}")
            
        except Exception as e:
            self.logger.error(f"Failed to show desktop notification: {e}")