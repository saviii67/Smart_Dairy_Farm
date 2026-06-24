from datetime import datetime

from ..extensions import db


class JobExecution(db.Model):
    """Tracks executions of scheduled jobs, status, runtime and logs."""

    __tablename__ = 'job_executions'

    id = db.Column(db.Integer, primary_key=True)
    job_id = db.Column(db.Integer, db.ForeignKey('scheduled_jobs.id'), nullable=False, index=True)
    started_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), nullable=False, default='running')
    exit_code = db.Column(db.Integer, nullable=True)
    runtime_seconds = db.Column(db.Float, nullable=True)
    logs = db.Column(db.Text, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)

    job = db.relationship('ScheduledJob', backref='executions')

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<JobExecution id={self.id} job_id={self.job_id} status={self.status}>'
