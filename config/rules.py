"""
Detection rules and thresholds for SentinelWatch
"""

# Suspicious process names
SUSPICIOUS_PROCESSES = [
    'powershell.exe', 'cmd.exe', 'wscript.exe', 'cscript.exe',
    'mshta.exe', 'rundll32.exe', 'regsvr32.exe', 'certutil.exe'
]

# Critical file extensions to monitor
CRITICAL_EXTENSIONS = [
    '.exe', '.dll', '.sys', '.bat', '.ps1', '.vbs', '.js', '.jar'
]

# Suspicious network ports
SUSPICIOUS_PORTS = [
    4444, 5555, 6666, 7777, 8888, 9999,  # Common backdoor ports
    1234, 31337, 12345, 54321  # Known malware ports
]

# Windows Event IDs to monitor
CRITICAL_EVENT_IDS = {
    4624: "Successful Logon",
    4625: "Failed Logon", 
    4648: "Logon with Explicit Credentials",
    4720: "User Account Created",
    4728: "User Added to Global Group",
    7034: "Service Crashed",
    7035: "Service Control Manager",
    7036: "Service Started/Stopped"
}

# Registry persistence locations
PERSISTENCE_KEYS = [
    r"SOFTWARE\Microsoft\Windows\CurrentVersion\Run",
    r"SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnce",
    r"SOFTWARE\Microsoft\Windows\CurrentVersion\RunServices",
    r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\Shell"
]

# Thresholds
THRESHOLDS = {
    'cpu_percent': 80,
    'memory_mb': 1024,
    'failed_login_count': 5,
    'failed_login_window': 300,  # 5 minutes
    'file_change_burst': 10,  # files changed in short time
    'network_connections': 50
}