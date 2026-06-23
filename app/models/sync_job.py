from datetime import datetime

from ..extensions import db


class SyncJob(db.Model):
    """Tracks synchronization jobs and retry status for external data exchange."""

    __tablename__ = 'sync_jobs'

    id = db.Column(db.Integer, primary_key=True)
    integration_id = db.Column(db.Integer, db.ForeignKey('integrations.id'), nullable=False, index=True)
    external_reference = db.Column(db.String(255), nullable=True)
    job_type = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), nullable=False, default='pending')
    payload = db.Column(db.JSON, nullable=True)
    attempt_count = db.Column(db.Integer, default=0, nullable=False)
    last_attempt_at = db.Column(db.DateTime, nullable=True)
    next_retry_at = db.Column(db.DateTime, nullable=True)
    error_message = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    integration = db.relationship('Integration', backref='sync_jobs')

    def __repr__(self):
        return f'<SyncJob id={self.id} integration_id={self.integration_id} status={self.status}>'
