# 🛡️ SentinelWatch - Advanced Windows Host IDS

A comprehensive Host-based Intrusion Detection System (HIDS) designed specifically for Windows environments, featuring real-time monitoring, intelligent alerting, and a modern web dashboard.

## 🚀 Features

### Core Monitoring Capabilities
- **File Integrity Monitoring (FIM)** - Detects unauthorized changes to critical system files using SHA256 hashing
- **Process Monitoring** - Identifies suspicious processes and unusual resource consumption patterns
- **Registry Monitoring** - Watches persistence keys and critical system registry changes
- **Windows Event Log Analysis** - Monitors security events, failed logins, and service modifications
- **Network Monitoring** - Tracks outbound connections and identifies suspicious network activity

### Alerting & Notifications
- **Multi-channel Alerts** - Email notifications, desktop pop-ups, and centralized logging
- **Severity-based Routing** - Critical alerts trigger immediate notifications
- **Alert Correlation** - Intelligent grouping and deduplication of related events

### Dashboard & Visualization
- **Real-time Dashboard** - Flask-powered web interface with Chart.js visualizations
- **Alert Management** - View, filter, and analyze security events
- **System Metrics** - Monitor system health and performance indicators

### Deployment & Portability
- **Docker Support** - Containerized deployment for easy distribution and demos
- **Configurable Rules** - Customizable detection thresholds and monitoring targets
- **SQLite Storage** - Lightweight database for alert and metric storage

## 🏗️ Architecture

```
sentinelwatch/
├── main.py                 # Application orchestrator
├── config/                 # Configuration management
│   ├── settings.py         # System settings
│   └── rules.py           # Detection rules
├── monitors/               # Monitoring modules
│   ├── file_monitor.py    # File integrity monitoring
│   ├── process_monitor.py # Process monitoring
│   ├── registry_monitor.py# Registry monitoring
│   ├── eventlog_monitor.py# Event log analysis
│   └── network_monitor.py # Network monitoring
├── alerts/                 # Alert management
│   ├── alert_manager.py   # Central alert coordinator
│   ├── email_notifier.py  # Email notifications
│   └── desktop_notifier.py# Desktop alerts
├── dashboard/              # Web dashboard
│   ├── app.py             # Flask application
│   └── routes.py          # API endpoints
├── database/               # Data persistence
│   ├── models.py          # SQLAlchemy models
│   └── db_manager.py      # Database operations
└── utils/                  # Utilities
    ├── logger.py          # Logging system
    └── helpers.py         # Common functions
```

## 🛠️ Tech Stack

- **Python 3.11+** - Core application logic
- **Flask** - Web dashboard and API
- **SQLAlchemy** - Database ORM
- **Chart.js** - Dashboard visualizations
- **psutil** - System monitoring
- **watchdog** - File system monitoring
- **pywin32** - Windows API integration
- **Docker** - Containerization

## 📦 Installation

### Prerequisites
- Windows 10/11 or Windows Server 2019+
- Python 3.11 or higher
- Administrator privileges (required for system monitoring)

### Local Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/sentinelwatch.git
   cd sentinelwatch
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

4. **Access the dashboard**
   Open your browser to `http://localhost:5000`

### Docker Deployment

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

2. **Access the dashboard**
   Navigate to `http://localhost:5000`

## ⚙️ Configuration

### Basic Configuration
Edit `config.json` to customize monitoring behavior:

```json
{
  "monitoring": {
    "file_paths": [
      "C:\\Windows\\System32",
      "C:\\Program Files"
    ],
    "process_threshold": 80,
    "scan_interval": 30
  },
  "alerts": {
    "email_enabled": true,
    "email_smtp": "smtp.gmail.com",
    "email_recipients": ["admin@company.com"]
  }
}
```

### Detection Rules
Modify `config/rules.py` to adjust detection thresholds and suspicious indicators.

## 🔍 Monitoring Capabilities

### File Integrity Monitoring
- Monitors critical system directories
- Calculates SHA256 hashes for integrity verification
- Detects file creation, modification, and deletion
- Focuses on executable and system files

### Process Monitoring
- Identifies suspicious process names and behaviors
- Monitors CPU and memory usage patterns
- Detects process injection and hollowing attempts
- Tracks parent-child process relationships

### Registry Monitoring
- Watches persistence mechanism locations
- Monitors Run keys and startup locations
- Detects unauthorized registry modifications
- Tracks privilege escalation attempts

### Network Monitoring
- Monitors outbound network connections
- Identifies connections to suspicious ports
- Tracks unusual network behavior patterns
- Correlates network activity with processes

## 📊 Dashboard Features

- **Real-time Metrics** - Live system status and alert counts
- **Alert Timeline** - Chronological view of security events
- **Severity Distribution** - Visual breakdown of alert criticality
- **System Health** - Monitor service status and performance

## 🚨 Alert Types

| Alert Type | Severity | Description |
|------------|----------|-------------|
| `file_modified` | High | Critical system file changed |
| `suspicious_process` | High | Known malicious process detected |
| `registry_persistence` | High | Persistence mechanism added |
| `brute_force_attempt` | High | Multiple failed login attempts |
| `high_cpu_usage` | Medium | Unusual CPU consumption |
| `new_external_connection` | Medium | New outbound network connection |

## 🔒 Security Considerations

- **Privilege Requirements** - Runs with administrator privileges for system access
- **Data Protection** - Sensitive data encrypted in transit and at rest
- **Access Control** - Dashboard protected with authentication (production deployment)
- **Audit Logging** - All activities logged for forensic analysis

## 🧪 Testing

Run the test suite:
```bash
python -m pytest tests/
```

## 📈 Performance

- **Low Resource Impact** - Optimized for minimal system overhead
- **Scalable Architecture** - Handles high-volume environments
- **Efficient Storage** - Compressed alert storage with rotation
- **Real-time Processing** - Sub-second alert generation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎯 Use Cases

- **Enterprise Security** - Monitor critical Windows servers and workstations
- **Incident Response** - Rapid detection and analysis of security events
- **Compliance** - Meet regulatory requirements for system monitoring
- **Threat Hunting** - Proactive identification of advanced persistent threats
- **Security Research** - Study malware behavior and attack patterns

## 🔮 Roadmap

- [ ] Machine learning-based anomaly detection
- [ ] Integration with SIEM platforms
- [ ] Advanced threat intelligence feeds
- [ ] Behavioral analysis engine
- [ ] Cloud deployment options
- [ ] Mobile dashboard application

## 📞 Support

For questions, issues, or contributions:
- Create an issue on GitHub
- Email: support@sentinelwatch.com
- Documentation: [Wiki](https://github.com/yourusername/sentinelwatch/wiki)

---

**SentinelWatch** - Protecting Windows environments with intelligent monitoring and rapid response capabilities.