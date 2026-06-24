from datetime import datetime

from ..extensions import db


class ScheduledJob(db.Model):
    """Records scheduled job definitions and metadata."""

    __tablename__ = 'scheduled_jobs'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    job_type = db.Column(db.String(100), nullable=False)
    schedule = db.Column(db.String(100), nullable=True)
    enabled = db.Column(db.Boolean, default=True, nullable=False)
    last_run_at = db.Column(db.DateTime, nullable=True)
    next_run_at = db.Column(db.DateTime, nullable=True)
    retry_policy = db.Column(db.JSON, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', backref='scheduled_jobs')

    def __repr__(self):
        return f'<ScheduledJob id={self.id} name={self.name} enabled={self.enabled}>'
