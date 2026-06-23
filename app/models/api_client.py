from datetime import datetime

from ..extensions import db


class ApiClient(db.Model):
    """Represents an external integration client or third-party application."""

    __tablename__ = 'api_clients'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    client_type = db.Column(db.String(100), nullable=True)
    contact_email = db.Column(db.String(255), nullable=True)
    active = db.Column(db.Boolean, default=True, nullable=False)
    configuration = db.Column(db.JSON, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<ApiClient id={self.id} name={self.name}>'
