from datetime import datetime

from ..extensions import db


class PipelineRun(db.Model):
    """Tracks individual pipeline runs and outcomes."""

    __tablename__ = 'pipeline_runs'

    id = db.Column(db.Integer, primary_key=True)
    pipeline_id = db.Column(db.Integer, db.ForeignKey('pipeline_definitions.id'), nullable=False, index=True)
    triggered_by = db.Column(db.String(200), nullable=True)
    commit = db.Column(db.String(200), nullable=True)
    status = db.Column(db.String(50), nullable=False, default='running')
    started_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    completed_at = db.Column(db.DateTime, nullable=True)
    duration_seconds = db.Column(db.Float, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)

    def __repr__(self):
        return f'<PipelineRun id={self.id} pipeline={self.pipeline_id} status={self.status}>'
