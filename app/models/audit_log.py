from datetime import datetime

from ..extensions import db


class AuditLog(db.Model):
    """Captures audit trail entries for actions across the platform."""

    __tablename__ = 'audit_logs'

    id = db.Column(db.Integer, primary_key=True)
    event_type = db.Column(db.String(100), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True, index=True)
    actor = db.Column(db.String(100), nullable=True)
    target_type = db.Column(db.String(100), nullable=True)
    target_id = db.Column(db.Integer, nullable=True)
    action = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    message = db.Column(db.Text, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    source_ip = db.Column(db.String(100), nullable=True)
    user_agent = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    user = db.relationship('User', backref='audit_logs')

    def __repr__(self):
        return f'<AuditLog id={self.id} event_type={self.event_type} status={self.status}>'
