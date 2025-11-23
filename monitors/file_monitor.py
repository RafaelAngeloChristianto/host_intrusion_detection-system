"""
File Integrity Monitoring using watchdog and SHA256 hashing
"""

import os
import hashlib
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from config.rules import CRITICAL_EXTENSIONS
from utils.logger import get_logger

class FileIntegrityHandler(FileSystemEventHandler):
    def __init__(self, alert_manager):
        self.alert_manager = alert_manager
        self.logger = get_logger(__name__)
        self.file_hashes = {}
        
    def calculate_hash(self, filepath):
        """Calculate SHA256 hash of file"""
        try:
            with open(filepath, 'rb') as f:
                return hashlib.sha256(f.read()).hexdigest()
        except (IOError, OSError):
            return None
            
    def is_critical_file(self, filepath):
        """Check if file extension is critical"""
        return any(filepath.lower().endswith(ext) for ext in CRITICAL_EXTENSIONS)
        
    def on_created(self, event):
        if not event.is_directory and self.is_critical_file(event.src_path):
            self.alert_manager.create_alert(
                "file_created",
                f"Critical file created: {event.src_path}",
                "medium",
                {"file_path": event.src_path}
            )
            
    def on_modified(self, event):
        if not event.is_directory and self.is_critical_file(event.src_path):
            current_hash = self.calculate_hash(event.src_path)
            if current_hash:
                old_hash = self.file_hashes.get(event.src_path)
                if old_hash and old_hash != current_hash:
                    self.alert_manager.create_alert(
                        "file_modified",
                        f"Critical file modified: {event.src_path}",
                        "high",
                        {"file_path": event.src_path, "old_hash": old_hash, "new_hash": current_hash}
                    )
                self.file_hashes[event.src_path] = current_hash
                
    def on_deleted(self, event):
        if not event.is_directory and self.is_critical_file(event.src_path):
            self.alert_manager.create_alert(
                "file_deleted",
                f"Critical file deleted: {event.src_path}",
                "high",
                {"file_path": event.src_path}
            )

class FileMonitor:
    def __init__(self, alert_manager):
        self.alert_manager = alert_manager
        self.logger = get_logger(__name__)
        self.observer = Observer()
        self.handler = FileIntegrityHandler(alert_manager)
        
    def start(self):
        """Start file monitoring"""
        watch_paths = [
            "C:\\Windows\\System32",
            "C:\\Program Files"
        ]
        
        for path in watch_paths:
            if os.path.exists(path):
                self.observer.schedule(self.handler, path, recursive=True)
                self.logger.info(f"Monitoring file changes in: {path}")
                
        self.observer.start()
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.observer.stop()
        self.observer.join()