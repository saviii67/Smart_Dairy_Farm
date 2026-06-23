from datetime import datetime

from ..extensions import db


class TroubleshootingGuide(db.Model):
    """Operational troubleshooting guides for common failures and recovery steps."""

    __tablename__ = 'troubleshooting_guides'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), nullable=False, unique=True)
    problem = db.Column(db.Text, nullable=True)
    solution = db.Column(db.Text, nullable=True)
    steps = db.Column(db.JSON, nullable=True)
    severity = db.Column(db.String(50), nullable=True)
    published = db.Column(db.Boolean, default=True, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<TroubleshootingGuide title={self.title}>'
