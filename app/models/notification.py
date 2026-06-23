from datetime import datetime

from ..extensions import db


class Notification(db.Model):
    """Notification record for alert recipients and channels."""

    __tablename__ = 'notifications'

    id = db.Column(db.Integer, primary_key=True)
    alert_id = db.Column(db.Integer, db.ForeignKey('alerts.id'), nullable=False, index=True)
    channel = db.Column(db.String(50), nullable=False)
    recipient = db.Column(db.String(255), nullable=False)
    sent_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), default='pending', nullable=False)
    delivered_at = db.Column(db.DateTime, nullable=True)
    failure_reason = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    alert = db.relationship('Alert', backref='notifications')

    def __repr__(self):
        return f'<Notification id={self.id} alert_id={self.alert_id} channel={self.channel} status={self.status}>'
