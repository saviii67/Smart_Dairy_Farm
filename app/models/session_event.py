from datetime import datetime

from ..extensions import db


class SessionEvent(db.Model):
    """Tracks session lifecycle events such as login, logout, and lockouts."""

    __tablename__ = 'session_events'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True, index=True)
    session_id = db.Column(db.String(255), nullable=True, index=True)
    event = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), nullable=True)
    source_ip = db.Column(db.String(100), nullable=True)
    user_agent = db.Column(db.String(255), nullable=True)
    message = db.Column(db.Text, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    user = db.relationship('User', backref='session_events')

    def __repr__(self):
        return f'<SessionEvent id={self.id} user_id={self.user_id} event={self.event}>'
