from datetime import datetime

from ..extensions import db


class PipelineDefinition(db.Model):
    """Represents a CI pipeline definition and stages metadata."""

    __tablename__ = 'pipeline_definitions'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    repository = db.Column(db.String(400), nullable=True)
    branch = db.Column(db.String(200), nullable=True)
    config = db.Column(db.JSON, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<PipelineDefinition name={self.name} repo={self.repository}>'
