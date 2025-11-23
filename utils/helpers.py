"""
Common utility functions
"""

import hashlib
import json
from datetime import datetime

def calculate_file_hash(filepath):
    """Calculate SHA256 hash of a file"""
    try:
        with open(filepath, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    except (IOError, OSError):
        return None

def format_bytes(bytes_value):
    """Format bytes to human readable format"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_value < 1024.0:
            return f"{bytes_value:.1f} {unit}"
        bytes_value /= 1024.0
    return f"{bytes_value:.1f} TB"

def is_suspicious_filename(filename):
    """Check if filename appears suspicious"""
    suspicious_patterns = [
        'temp', 'tmp', 'cache', 'update', 'install',
        'setup', 'config', 'system', 'service'
    ]
    filename_lower = filename.lower()
    return any(pattern in filename_lower for pattern in suspicious_patterns)

def serialize_alert(alert):
    """Serialize alert for JSON storage"""
    return json.dumps(alert, default=str)

def get_timestamp():
    """Get current timestamp in ISO format"""
    return datetime.now().isoformat()