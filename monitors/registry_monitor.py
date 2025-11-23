"""
Registry monitoring for persistence detection
"""

import winreg
import time
from config.rules import PERSISTENCE_KEYS
from utils.logger import get_logger

class RegistryMonitor:
    def __init__(self, alert_manager):
        self.alert_manager = alert_manager
        self.logger = get_logger(__name__)
        self.registry_snapshots = {}
        
    def get_registry_values(self, hive, key_path):
        """Get all values from a registry key"""
        values = {}
        try:
            key = winreg.OpenKey(hive, key_path)
            i = 0
            while True:
                try:
                    name, value, _ = winreg.EnumValue(key, i)
                    values[name] = value
                    i += 1
                except WindowsError:
                    break
            winreg.CloseKey(key)
        except WindowsError:
            pass
        return values
        
    def monitor_persistence_keys(self):
        """Monitor registry keys for persistence"""
        hives = {
            'HKLM': winreg.HKEY_LOCAL_MACHINE,
            'HKCU': winreg.HKEY_CURRENT_USER
        }
        
        for hive_name, hive in hives.items():
            for key_path in PERSISTENCE_KEYS:
                full_key = f"{hive_name}\\{key_path}"
                current_values = self.get_registry_values(hive, key_path)
                
                if full_key in self.registry_snapshots:
                    old_values = self.registry_snapshots[full_key]
                    
                    # Check for new values
                    for name, value in current_values.items():
                        if name not in old_values:
                            self.alert_manager.create_alert(
                                "registry_persistence_added",
                                f"New persistence entry: {full_key}\\{name}",
                                "high",
                                {"key": full_key, "name": name, "value": str(value)}
                            )
                        elif old_values[name] != value:
                            self.alert_manager.create_alert(
                                "registry_persistence_modified",
                                f"Modified persistence entry: {full_key}\\{name}",
                                "medium",
                                {"key": full_key, "name": name, "old_value": str(old_values[name]), "new_value": str(value)}
                            )
                    
                    # Check for deleted values
                    for name in old_values:
                        if name not in current_values:
                            self.alert_manager.create_alert(
                                "registry_persistence_deleted",
                                f"Deleted persistence entry: {full_key}\\{name}",
                                "medium",
                                {"key": full_key, "name": name}
                            )
                
                self.registry_snapshots[full_key] = current_values
                
    def start(self):
        """Start registry monitoring"""
        self.logger.info("Starting registry monitoring")
        
        # Initial snapshot
        self.monitor_persistence_keys()
        
        while True:
            try:
                self.monitor_persistence_keys()
                time.sleep(60)  # Check every minute
            except Exception as e:
                self.logger.error(f"Registry monitoring error: {e}")
                time.sleep(60)