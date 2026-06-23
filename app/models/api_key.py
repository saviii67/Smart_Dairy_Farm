from datetime import datetime

from ..extensions import db


class ApiKey(db.Model):
    """Stores API keys for external access and authentication."""

    __tablename__ = 'api_keys'

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('api_clients.id'), nullable=False, index=True)
    key = db.Column(db.String(255), unique=True, nullable=False)
    secret = db.Column(db.String(255), nullable=True)
    active = db.Column(db.Boolean, default=True, nullable=False)
    expires_at = db.Column(db.DateTime, nullable=True)
    permissions = db.Column(db.JSON, nullable=True)
    usage_count = db.Column(db.Integer, default=0, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    client = db.relationship('ApiClient', backref='api_keys')

    def __repr__(self):
        return f'<ApiKey id={self.id} client_id={self.client_id} active={self.active}>'
