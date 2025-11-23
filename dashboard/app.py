"""
Flask application for SentinelWatch dashboard
"""

from flask import Flask, render_template_string
from dashboard.routes import dashboard_bp

def create_app():
    app = Flask(__name__)
    app.secret_key = 'sentinelwatch-secret-key'
    
    # Register blueprints
    app.register_blueprint(dashboard_bp)
    
    # Main dashboard template
    dashboard_template = """
<!DOCTYPE html>
<html>
<head>
    <title>SentinelWatch Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .header { background: #2c3e50; color: white; padding: 20px; margin: -20px -20px 20px -20px; }
        .stats { display: flex; gap: 20px; margin-bottom: 20px; }
        .stat-card { background: white; padding: 20px; border-radius: 8px; flex: 1; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        .chart-container { background: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        .alerts-table { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background: #f8f9fa; }
        .severity-high { color: #dc3545; font-weight: bold; }
        .severity-medium { color: #fd7e14; font-weight: bold; }
        .severity-low { color: #28a745; }
    </style>
</head>
<body>
    <div class="header">
        <h1>🛡️ SentinelWatch Dashboard</h1>
        <p>Advanced Windows Host Intrusion Detection System</p>
    </div>
    
    <div class="stats">
        <div class="stat-card">
            <h3>Total Alerts</h3>
            <h2 id="total-alerts">0</h2>
        </div>
        <div class="stat-card">
            <h3>High Severity</h3>
            <h2 id="high-alerts" class="severity-high">0</h2>
        </div>
        <div class="stat-card">
            <h3>Active Monitors</h3>
            <h2>5</h2>
        </div>
        <div class="stat-card">
            <h3>System Status</h3>
            <h2 style="color: #28a745;">Online</h2>
        </div>
    </div>
    
    <div class="chart-container">
        <h3>Alert Trends (Last 24 Hours)</h3>
        <canvas id="alertChart" width="400" height="100"></canvas>
    </div>
    
    <div class="alerts-table">
        <h3>Recent Alerts</h3>
        <table id="alerts-table">
            <thead>
                <tr>
                    <th>Time</th>
                    <th>Type</th>
                    <th>Severity</th>
                    <th>Message</th>
                </tr>
            </thead>
            <tbody id="alerts-body">
            </tbody>
        </table>
    </div>
    
    <script>
        // Initialize chart
        const ctx = document.getElementById('alertChart').getContext('2d');
        const alertChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: [],
                datasets: [{
                    label: 'Alerts',
                    data: [],
                    borderColor: '#dc3545',
                    backgroundColor: 'rgba(220, 53, 69, 0.1)',
                    tension: 0.1
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: { beginAtZero: true }
                }
            }
        });
        
        // Update dashboard data
        function updateDashboard() {
            fetch('/api/stats')
                .then(response => response.json())
                .then(data => {
                    document.getElementById('total-alerts').textContent = data.total;
                    document.getElementById('high-alerts').textContent = data.by_severity.high || 0;
                });
                
            fetch('/api/alerts')
                .then(response => response.json())
                .then(alerts => {
                    const tbody = document.getElementById('alerts-body');
                    tbody.innerHTML = '';
                    alerts.slice(0, 10).forEach(alert => {
                        const row = tbody.insertRow();
                        row.innerHTML = `
                            <td>${new Date(alert.timestamp).toLocaleString()}</td>
                            <td>${alert.type}</td>
                            <td class="severity-${alert.severity}">${alert.severity.toUpperCase()}</td>
                            <td>${alert.message}</td>
                        `;
                    });
                });
        }
        
        // Update every 5 seconds
        updateDashboard();
        setInterval(updateDashboard, 5000);
    </script>
</body>
</html>
    """
    
    @app.route('/')
    def dashboard():
        return render_template_string(dashboard_template)
    
    return app