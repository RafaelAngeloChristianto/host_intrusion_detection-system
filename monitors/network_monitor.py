"""
Network connection monitoring
"""

import psutil
import time
from config.rules import SUSPICIOUS_PORTS, THRESHOLDS
from utils.logger import get_logger

class NetworkMonitor:
    def __init__(self, alert_manager):
        self.alert_manager = alert_manager
        self.logger = get_logger(__name__)
        self.known_connections = set()
        
    def check_suspicious_connections(self):
        """Check for suspicious network connections"""
        connections = psutil.net_connections(kind='inet')
        current_connections = set()
        
        for conn in connections:
            if conn.status == 'ESTABLISHED':
                conn_tuple = (conn.laddr.ip, conn.laddr.port, conn.raddr.ip if conn.raddr else None, conn.raddr.port if conn.raddr else None)
                current_connections.add(conn_tuple)
                
                # Check for new outbound connections
                if conn_tuple not in self.known_connections and conn.raddr:
                    # Check for suspicious ports
                    if conn.raddr.port in SUSPICIOUS_PORTS:
                        self.alert_manager.create_alert(
                            "suspicious_network_connection",
                            f"Connection to suspicious port: {conn.raddr.ip}:{conn.raddr.port}",
                            "high",
                            {"local_addr": f"{conn.laddr.ip}:{conn.laddr.port}", 
                             "remote_addr": f"{conn.raddr.ip}:{conn.raddr.port}",
                             "pid": conn.pid}
                        )
                    
                    # Check for unusual external connections
                    if not self.is_local_ip(conn.raddr.ip):
                        try:
                            proc = psutil.Process(conn.pid) if conn.pid else None
                            proc_name = proc.name() if proc else "Unknown"
                            
                            self.alert_manager.create_alert(
                                "new_external_connection",
                                f"New external connection: {proc_name} -> {conn.raddr.ip}:{conn.raddr.port}",
                                "medium",
                                {"process": proc_name, "pid": conn.pid,
                                 "remote_addr": f"{conn.raddr.ip}:{conn.raddr.port}"}
                            )
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            pass
        
        # Check for connection count threshold
        if len(current_connections) > THRESHOLDS['network_connections']:
            self.alert_manager.create_alert(
                "high_connection_count",
                f"High number of network connections: {len(current_connections)}",
                "medium",
                {"connection_count": len(current_connections)}
            )
            
        self.known_connections = current_connections
        
    def is_local_ip(self, ip):
        """Check if IP address is local/private"""
        local_ranges = [
            '127.', '10.', '192.168.', '172.16.', '172.17.', '172.18.',
            '172.19.', '172.20.', '172.21.', '172.22.', '172.23.',
            '172.24.', '172.25.', '172.26.', '172.27.', '172.28.',
            '172.29.', '172.30.', '172.31.'
        ]
        return any(ip.startswith(prefix) for prefix in local_ranges)
        
    def start(self):
        """Start network monitoring"""
        self.logger.info("Starting network monitoring")
        
        while True:
            try:
                self.check_suspicious_connections()
                time.sleep(30)  # Check every 30 seconds
            except Exception as e:
                self.logger.error(f"Network monitoring error: {e}")
                time.sleep(30)