from datetime import datetime

from ..extensions import db


class SystemHealthCheck(db.Model):
    """Records periodic health checks and system monitoring state."""

    __tablename__ = 'system_health_checks'

    id = db.Column(db.Integer, primary_key=True)
    component = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    details = db.Column(db.JSON, nullable=True)
    checked_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<SystemHealthCheck id={self.id} component={self.component} status={self.status}>'
