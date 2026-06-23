from datetime import datetime

from ..extensions import db


class PipelineStage(db.Model):
    """Defines stages within a pipeline and their configuration."""

    __tablename__ = 'pipeline_stages'

    id = db.Column(db.Integer, primary_key=True)
    pipeline_id = db.Column(db.Integer, db.ForeignKey('pipeline_definitions.id'), nullable=False, index=True)
    name = db.Column(db.String(200), nullable=False)
    order = db.Column(db.Integer, nullable=False, default=0)
    jobs = db.Column(db.JSON, nullable=True)
    timeout_seconds = db.Column(db.Integer, nullable=True)

    def __repr__(self):
        return f'<PipelineStage pipeline={self.pipeline_id} name={self.name}>'
