"""
Windows Event Log monitoring
"""

import win32evtlog
import win32con
import time
from config.rules import CRITICAL_EVENT_IDS, THRESHOLDS
from utils.logger import get_logger

class EventLogMonitor:
    def __init__(self, alert_manager):
        self.alert_manager = alert_manager
        self.logger = get_logger(__name__)
        self.last_record_number = {}
        self.failed_logins = {}
        
    def process_security_events(self):
        """Process Security event log"""
        try:
            hand = win32evtlog.OpenEventLog(None, "Security")
            flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ
            
            events = win32evtlog.ReadEventLog(hand, flags, 0)
            
            for event in events:
                if event.EventID in CRITICAL_EVENT_IDS:
                    self.handle_critical_event(event)
                    
            win32evtlog.CloseEventLog(hand)
        except Exception as e:
            self.logger.error(f"Error reading Security log: {e}")
            
    def handle_critical_event(self, event):
        """Handle critical security events"""
        event_id = event.EventID
        event_desc = CRITICAL_EVENT_IDS.get(event_id, "Unknown Event")
        
        if event_id == 4625:  # Failed logon
            self.track_failed_login(event)
        elif event_id in [4720, 4728]:  # Account creation/modification
            self.alert_manager.create_alert(
                "account_change",
                f"Account change detected: {event_desc}",
                "medium",
                {"event_id": event_id, "time": event.TimeGenerated}
            )
        elif event_id in [7034, 7035]:  # Service events
            self.alert_manager.create_alert(
                "service_change",
                f"Service change detected: {event_desc}",
                "low",
                {"event_id": event_id, "time": event.TimeGenerated}
            )
            
    def track_failed_login(self, event):
        """Track failed login attempts"""
        current_time = time.time()
        source_ip = "Unknown"  # Would need to parse event data for actual IP
        
        if source_ip not in self.failed_logins:
            self.failed_logins[source_ip] = []
            
        # Add current attempt
        self.failed_logins[source_ip].append(current_time)
        
        # Remove old attempts outside the window
        window = THRESHOLDS['failed_login_window']
        self.failed_logins[source_ip] = [
            t for t in self.failed_logins[source_ip] 
            if current_time - t <= window
        ]
        
        # Check if threshold exceeded
        if len(self.failed_logins[source_ip]) >= THRESHOLDS['failed_login_count']:
            self.alert_manager.create_alert(
                "brute_force_attempt",
                f"Multiple failed logins from {source_ip}",
                "high",
                {"source_ip": source_ip, "attempts": len(self.failed_logins[source_ip])}
            )
            
    def start(self):
        """Start event log monitoring"""
        self.logger.info("Starting Windows Event Log monitoring")
        
        while True:
            try:
                self.process_security_events()
                time.sleep(30)  # Check every 30 seconds
            except Exception as e:
                self.logger.error(f"Event log monitoring error: {e}")
                time.sleep(30)