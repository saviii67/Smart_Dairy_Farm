from datetime import datetime

from ..extensions import db


class Integration(db.Model):
    """Represents a configured external system integration."""

    __tablename__ = 'integrations'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    integration_type = db.Column(db.String(100), nullable=False)
    provider = db.Column(db.String(100), nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    active = db.Column(db.Boolean, default=True, nullable=False)
    config = db.Column(db.JSON, nullable=True)
    last_synced_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), nullable=True)
    notes = db.Column(db.Text, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', backref='integrations')

    def __repr__(self):
        return f'<Integration id={self.id} name={self.name} provider={self.provider}>'
