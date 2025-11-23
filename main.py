#!/usr/bin/env python3
"""
SentinelWatch - Advanced Windows Host IDS
Main orchestration module
"""

import threading
import time
import signal
import sys
from config.settings import Settings
from monitors.file_monitor import FileMonitor
from monitors.process_monitor import ProcessMonitor
from monitors.registry_monitor import RegistryMonitor
from monitors.eventlog_monitor import EventLogMonitor
from monitors.network_monitor import NetworkMonitor
from alerts.alert_manager import AlertManager
from dashboard.app import create_app
from utils.logger import setup_logger

class SentinelWatch:
    def __init__(self):
        self.settings = Settings()
        self.logger = setup_logger()
        self.alert_manager = AlertManager()
        self.monitors = []
        self.running = False
        
    def initialize_monitors(self):
        """Initialize all monitoring components"""
        self.monitors = [
            FileMonitor(self.alert_manager),
            ProcessMonitor(self.alert_manager),
            RegistryMonitor(self.alert_manager),
            EventLogMonitor(self.alert_manager),
            NetworkMonitor(self.alert_manager)
        ]
        
    def start_monitors(self):
        """Start all monitoring threads"""
        self.running = True
        for monitor in self.monitors:
            thread = threading.Thread(target=monitor.start, daemon=True)
            thread.start()
            
    def start_dashboard(self):
        """Start Flask dashboard in separate thread"""
        app = create_app()
        dashboard_thread = threading.Thread(
            target=lambda: app.run(host='0.0.0.0', port=5000, debug=False),
            daemon=True
        )
        dashboard_thread.start()
        
    def signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        self.logger.info("Shutting down SentinelWatch...")
        self.running = False
        sys.exit(0)
        
    def run(self):
        """Main execution loop"""
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
        
        self.logger.info("Starting SentinelWatch Host IDS")
        
        self.initialize_monitors()
        self.start_monitors()
        self.start_dashboard()
        
        self.logger.info("All monitors started. Dashboard available at http://localhost:5000")
        
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.signal_handler(None, None)

if __name__ == "__main__":
    sentinel = SentinelWatch()
    sentinel.run()