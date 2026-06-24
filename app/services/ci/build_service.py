from datetime import datetime

from ...extensions import db
from ...models.build_artifact import BuildArtifact
from ...models.pipeline_run import PipelineRun


class BuildService:
    """Record and manage build artifacts associated with pipeline runs."""

    @staticmethod
    def record_artifact(pipeline_run_id: int | None, name: str, artifact_type: str | None = None, location: str | None = None, size_bytes: int | None = None, metadata: dict | None = None):
        art = BuildArtifact(pipeline_run_id=pipeline_run_id, name=name, artifact_type=artifact_type, location=location, size_bytes=size_bytes, metadata=metadata or {})
        db.session.add(art)
        db.session.commit()
        return art

    @staticmethod
    def list_artifacts(pipeline_run_id: int | None = None, limit: int = 100):
        q = BuildArtifact.query
        if pipeline_run_id:
            q = q.filter_by(pipeline_run_id=pipeline_run_id)
        return q.order_by(BuildArtifact.created_at.desc()).limit(limit).all()

    @staticmethod
    def associate_run(pipeline_run_id: int, run_metadata: dict | None = None):
        pr = PipelineRun.query.get(pipeline_run_id)
        if not pr:
            raise ValueError(f'PipelineRun {pipeline_run_id} not found')
        pr.metadata = pr.metadata or {}
        if run_metadata:
            pr.metadata.update(run_metadata)
        db.session.commit()
        return pr
