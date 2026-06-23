from datetime import datetime

from ..extensions import db


class Webhook(db.Model):
    """Represents registered webhook endpoints and subscription metadata."""

    __tablename__ = 'webhooks'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    target_url = db.Column(db.String(512), nullable=False)
    event_types = db.Column(db.JSON, nullable=True)
    secret = db.Column(db.String(255), nullable=True)
    active = db.Column(db.Boolean, default=True, nullable=False)
    last_delivery_at = db.Column(db.DateTime, nullable=True)
    last_delivery_status = db.Column(db.String(50), nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', backref='webhooks')

    def __repr__(self):
        return f'<Webhook id={self.id} target_url={self.target_url}>'
