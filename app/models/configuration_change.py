from datetime import datetime

from ..extensions import db


class ConfigurationChange(db.Model):
    """Tracks changes made to system and farm configuration settings."""

    __tablename__ = 'configuration_changes'

    id = db.Column(db.Integer, primary_key=True)
    setting_key = db.Column(db.String(200), nullable=False, index=True)
    old_value = db.Column(db.Text, nullable=True)
    new_value = db.Column(db.Text, nullable=True)
    changed_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    change_reason = db.Column(db.Text, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    changed_by = db.relationship('User', backref='configuration_changes')

    def __repr__(self):
        return f'<ConfigurationChange key={self.setting_key} by={self.changed_by_id}>'
