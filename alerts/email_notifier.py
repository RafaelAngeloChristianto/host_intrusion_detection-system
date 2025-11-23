"""
Email notification system
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config.settings import Settings
from utils.logger import get_logger

class EmailNotifier:
    def __init__(self):
        self.settings = Settings()
        self.logger = get_logger(__name__)
        
    def send_alert(self, alert):
        """Send email alert"""
        if not self.settings.get('alerts.email_enabled'):
            return
            
        try:
            msg = MIMEMultipart()
            msg['From'] = self.settings.get('alerts.email_user')
            msg['Subject'] = f"SentinelWatch Alert - {alert['severity'].upper()}"
            
            body = f"""
SentinelWatch Security Alert

Type: {alert['type']}
Severity: {alert['severity'].upper()}
Time: {alert['timestamp']}
Message: {alert['message']}

Metadata:
{self._format_metadata(alert['metadata'])}

--
SentinelWatch Host IDS
            """
            
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP(
                self.settings.get('alerts.email_smtp'),
                self.settings.get('alerts.email_port')
            )
            server.starttls()
            server.login(
                self.settings.get('alerts.email_user'),
                self.settings.get('alerts.email_password')
            )
            
            recipients = self.settings.get('alerts.email_recipients', [])
            for recipient in recipients:
                msg['To'] = recipient
                server.send_message(msg)
                
            server.quit()
            self.logger.info(f"Email alert sent for {alert['type']}")
            
        except Exception as e:
            self.logger.error(f"Failed to send email alert: {e}")
            
    def _format_metadata(self, metadata):
        """Format metadata for email display"""
        if not metadata:
            return "None"
        return '\n'.join([f"  {k}: {v}" for k, v in metadata.items()])