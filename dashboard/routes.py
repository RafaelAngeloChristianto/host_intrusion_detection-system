"""
Dashboard API routes
"""

from flask import Blueprint, jsonify
from database.db_manager import DatabaseManager

dashboard_bp = Blueprint('dashboard', __name__)
db_manager = DatabaseManager()

@dashboard_bp.route('/api/alerts')
def get_alerts():
    """Get recent alerts"""
    alerts = db_manager.get_recent_alerts(50)
    return jsonify(alerts)

@dashboard_bp.route('/api/stats')
def get_stats():
    """Get alert statistics"""
    stats = db_manager.get_alert_stats()
    return jsonify(stats)

@dashboard_bp.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'SentinelWatch'})