"""
Process monitoring using psutil
"""

import psutil
import time
from config.rules import SUSPICIOUS_PROCESSES, THRESHOLDS
from utils.logger import get_logger

class ProcessMonitor:
    def __init__(self, alert_manager):
        self.alert_manager = alert_manager
        self.logger = get_logger(__name__)
        self.known_processes = set()
        
    def check_suspicious_process(self, proc):
        """Check if process is suspicious"""
        try:
            name = proc.name().lower()
            if name in [p.lower() for p in SUSPICIOUS_PROCESSES]:
                cmdline = ' '.join(proc.cmdline())
                self.alert_manager.create_alert(
                    "suspicious_process",
                    f"Suspicious process detected: {name}",
                    "high",
                    {"pid": proc.pid, "name": name, "cmdline": cmdline}
                )
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
            
    def check_resource_usage(self, proc):
        """Check for unusual resource usage"""
        try:
            cpu_percent = proc.cpu_percent()
            memory_mb = proc.memory_info().rss / 1024 / 1024
            
            if cpu_percent > THRESHOLDS['cpu_percent']:
                self.alert_manager.create_alert(
                    "high_cpu_usage",
                    f"High CPU usage: {proc.name()} ({cpu_percent:.1f}%)",
                    "medium",
                    {"pid": proc.pid, "name": proc.name(), "cpu_percent": cpu_percent}
                )
                
            if memory_mb > THRESHOLDS['memory_mb']:
                self.alert_manager.create_alert(
                    "high_memory_usage",
                    f"High memory usage: {proc.name()} ({memory_mb:.1f}MB)",
                    "medium",
                    {"pid": proc.pid, "name": proc.name(), "memory_mb": memory_mb}
                )
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
            
    def scan_processes(self):
        """Scan all running processes"""
        current_processes = set()
        
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                current_processes.add(proc.pid)
                
                # Check for new processes
                if proc.pid not in self.known_processes:
                    self.check_suspicious_process(proc)
                    
                # Check resource usage
                self.check_resource_usage(proc)
                
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
                
        self.known_processes = current_processes
        
    def start(self):
        """Start process monitoring"""
        self.logger.info("Starting process monitoring")
        
        while True:
            try:
                self.scan_processes()
                time.sleep(30)  # Scan every 30 seconds
            except Exception as e:
                self.logger.error(f"Process monitoring error: {e}")
                time.sleep(30)