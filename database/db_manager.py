"""
Database operations manager
"""

import json
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from database.models import Base, Alert, SystemMetric
from config.settings import Settings
from utils.logger import get_logger

class DatabaseManager:
    def __init__(self):
        self.settings = Settings()
        self.logger = get_logger(__name__)
        self.engine = create_engine(f"sqlite:///{self.settings.get('database.path')}")
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
        
    def store_alert(self, alert_data):
        """Store alert in database"""
        try:
            alert = Alert(
                id=alert_data['id'],
                type=alert_data['type'],
                message=alert_data['message'],
                severity=alert_data['severity'],
                alert_metadata=json.dumps(alert_data['metadata'])
            )
            self.session.add(alert)
            self.session.commit()
        except Exception as e:
            self.logger.error(f"Failed to store alert: {e}")
            self.session.rollback()
            
    def get_recent_alerts(self, limit=100):
        """Get recent alerts"""
        try:
            alerts = self.session.query(Alert).order_by(Alert.timestamp.desc()).limit(limit).all()
            return [alert.to_dict() for alert in alerts]
        except Exception as e:
            self.logger.error(f"Failed to get alerts: {e}")
            return []
            
    def get_alert_stats(self):
        """Get alert statistics"""
        try:
            total = self.session.query(Alert).count()
            by_severity = self.session.query(
                Alert.severity, func.count(Alert.id)
            ).group_by(Alert.severity).all()
            
            by_type = self.session.query(
                Alert.type, func.count(Alert.id)
            ).group_by(Alert.type).limit(10).all()
            
            return {
                'total': total,
                'by_severity': dict(by_severity),
                'by_type': dict(by_type)
            }
        except Exception as e:
            self.logger.error(f"Failed to get alert stats: {e}")
            return {'total': 0, 'by_severity': {}, 'by_type': {}}
            
    def store_metric(self, metric_type, value):
        """Store system metric"""
        try:
            metric = SystemMetric(metric_type=metric_type, value=str(value))
            self.session.add(metric)
            self.session.commit()
        except Exception as e:
            self.logger.error(f"Failed to store metric: {e}")
            self.session.rollback()