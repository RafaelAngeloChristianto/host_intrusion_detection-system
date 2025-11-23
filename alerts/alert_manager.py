"""
Central alert management system
"""

import json
import time
from datetime import datetime
from database.db_manager import DatabaseManager
from alerts.email_notifier import EmailNotifier
from alerts.desktop_notifier import DesktopNotifier
from utils.logger import get_logger

class AlertManager:
    def __init__(self):
        self.logger = get_logger(__name__)
        self.db_manager = DatabaseManager()
        self.email_notifier = EmailNotifier()
        self.desktop_notifier = DesktopNotifier()
        
    def create_alert(self, alert_type, message, severity, metadata=None):
        """Create and process a new alert"""
        alert = {
            'id': int(time.time() * 1000000),  # Microsecond timestamp as ID
            'type': alert_type,
            'message': message,
            'severity': severity,
            'timestamp': datetime.now().isoformat(),
            'metadata': metadata or {}
        }
        
        # Log the alert
        self.logger.warning(f"ALERT [{severity.upper()}] {alert_type}: {message}")
        
        # Store in database
        self.db_manager.store_alert(alert)
        
        # Send notifications based on severity
        if severity in ['high', 'critical']:
            self.email_notifier.send_alert(alert)
            self.desktop_notifier.show_alert(alert)
        elif severity == 'medium':
            self.desktop_notifier.show_alert(alert)
            
        return alert
        
    def get_recent_alerts(self, limit=100):
        """Get recent alerts from database"""
        return self.db_manager.get_recent_alerts(limit)
        
    def get_alert_stats(self):
        """Get alert statistics"""
        return self.db_manager.get_alert_stats()