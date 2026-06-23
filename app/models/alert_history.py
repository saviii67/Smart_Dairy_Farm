from datetime import datetime

from ..extensions import db


class AlertHistory(db.Model):
    """Audit trail for alert lifecycle events."""

    __tablename__ = 'alert_history'

    id = db.Column(db.Integer, primary_key=True)
    alert_id = db.Column(db.Integer, db.ForeignKey('alerts.id'), nullable=False, index=True)
    event_type = db.Column(db.String(100), nullable=False)
    event_details = db.Column(db.Text, nullable=True)
    actor_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    alert = db.relationship('Alert', backref='history')
    actor = db.relationship('User', backref='alert_history_entries')

    def __repr__(self):
        return f'<AlertHistory id={self.id} alert_id={self.alert_id} event_type={self.event_type}>'
