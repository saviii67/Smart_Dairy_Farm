from datetime import datetime

from ..extensions import db


class OnboardingGuide(db.Model):
    """Structured onboarding guides for new users, roles, and workflows."""

    __tablename__ = 'onboarding_guides'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), nullable=False, unique=True)
    audience = db.Column(db.String(100), nullable=True)
    summary = db.Column(db.Text, nullable=True)
    steps = db.Column(db.JSON, nullable=True)
    related_guides = db.Column(db.JSON, nullable=True)
    published = db.Column(db.Boolean, default=True, nullable=False)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<OnboardingGuide title={self.title} audience={self.audience}>'
