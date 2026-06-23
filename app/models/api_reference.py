from datetime import datetime

from ..extensions import db


class APIReference(db.Model):
    """Stores API endpoint documentation, request/response examples, and versioning notes."""

    __tablename__ = 'api_references'

    id = db.Column(db.Integer, primary_key=True)
    endpoint = db.Column(db.String(255), nullable=False)
    method = db.Column(db.String(10), nullable=False)
    summary = db.Column(db.Text, nullable=True)
    request_example = db.Column(db.Text, nullable=True)
    response_example = db.Column(db.Text, nullable=True)
    authentication = db.Column(db.Text, nullable=True)
    error_codes = db.Column(db.JSON, nullable=True)
    version = db.Column(db.String(50), nullable=True)
    tags = db.Column(db.JSON, nullable=True)
    published = db.Column(db.Boolean, default=True, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<APIReference endpoint={self.endpoint} method={self.method}>'
