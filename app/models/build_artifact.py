from datetime import datetime

from ..extensions import db


class BuildArtifact(db.Model):
    """Represents build artifacts produced by pipelines (docker images, wheels, zips)."""

    __tablename__ = 'build_artifacts'

    id = db.Column(db.Integer, primary_key=True)
    pipeline_run_id = db.Column(db.Integer, db.ForeignKey('pipeline_runs.id'), nullable=True, index=True)
    name = db.Column(db.String(400), nullable=False)
    artifact_type = db.Column(db.String(100), nullable=True)
    location = db.Column(db.String(1000), nullable=True)
    size_bytes = db.Column(db.BigInteger, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<BuildArtifact name={self.name} type={self.artifact_type}>'
