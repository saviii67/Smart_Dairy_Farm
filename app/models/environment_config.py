from datetime import datetime

from ..extensions import db


class EnvironmentConfig(db.Model):
    """Represents named environment profiles and configuration metadata."""

    __tablename__ = 'environment_configs'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    variables = db.Column(db.JSON, nullable=True)
    profile = db.Column(db.String(50), nullable=True)  # development|testing|production
    active = db.Column(db.Boolean, default=True, nullable=False)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', backref='environment_configs')

    def __repr__(self):
        return f'<EnvironmentConfig name={self.name} profile={self.profile}>'
