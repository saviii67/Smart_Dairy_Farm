from datetime import datetime

from ..extensions import db


class SystemLog(db.Model):
    """Generic logging for application, deployment, backup, restore, and job events."""

    __tablename__ = 'system_logs'

    id = db.Column(db.Integer, primary_key=True)
    log_type = db.Column(db.String(100), nullable=False)
    level = db.Column(db.String(50), nullable=False, default='info')
    message = db.Column(db.Text, nullable=False)
    source = db.Column(db.String(200), nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<SystemLog id={self.id} type={self.log_type} level={self.level}>'
