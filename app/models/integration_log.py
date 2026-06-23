from datetime import datetime

from ..extensions import db


class IntegrationLog(db.Model):
    """Stores integration and sync activity logs for audit and troubleshooting."""

    __tablename__ = 'integration_logs'

    id = db.Column(db.Integer, primary_key=True)
    integration_id = db.Column(db.Integer, db.ForeignKey('integrations.id'), nullable=True, index=True)
    event_type = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    message = db.Column(db.Text, nullable=True)
    meta = db.Column(db.JSON, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    integration = db.relationship('Integration', backref='logs')

    def __repr__(self):
        return f'<IntegrationLog id={self.id} integration_id={self.integration_id} status={self.status}>'
