from datetime import datetime

from ..extensions import db


class ServiceMonitor(db.Model):
    """Stores periodic service monitoring metrics and status snapshots."""

    __tablename__ = 'service_monitors'

    id = db.Column(db.Integer, primary_key=True)
    service_name = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    cpu_percent = db.Column(db.Float, nullable=True)
    memory_percent = db.Column(db.Float, nullable=True)
    disk_percent = db.Column(db.Float, nullable=True)
    details = db.Column(db.JSON, nullable=True)
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<ServiceMonitor service={self.service_name} status={self.status}>'
