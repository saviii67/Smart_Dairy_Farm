from datetime import datetime

from ...extensions import db
from ...models.pipeline_definition import PipelineDefinition
from ...models.pipeline_run import PipelineRun
from ...models.pipeline_stage import PipelineStage


class PipelineService:
    """Manage pipeline definitions and trigger lightweight pipeline runs (placeholders)."""

    @staticmethod
    def create_definition(name: str, repository: str | None = None, branch: str | None = None, config: dict | None = None):
        pd = PipelineDefinition(name=name, repository=repository, branch=branch, config=config or {})
        db.session.add(pd)
        db.session.commit()
        return pd

    @staticmethod
    def add_stage(pipeline_id: int, name: str, order: int = 0, jobs: dict | None = None, timeout_seconds: int | None = None):
        st = PipelineStage(pipeline_id=pipeline_id, name=name, order=order, jobs=jobs or [], timeout_seconds=timeout_seconds)
        db.session.add(st)
        db.session.commit()
        return st

    @staticmethod
    def start_pipeline(pipeline_id: int, triggered_by: str | None = None, commit: str | None = None, metadata: dict | None = None):
        pr = PipelineRun(pipeline_id=pipeline_id, triggered_by=triggered_by, commit=commit, status='running', started_at=datetime.utcnow(), metadata=metadata or {})
        db.session.add(pr)
        db.session.commit()
        # Placeholder: actual pipeline runner would orchestrate stages and jobs
        pr.status = 'completed'
        pr.completed_at = datetime.utcnow()
        pr.duration_seconds = (pr.completed_at - pr.started_at).total_seconds()
        db.session.commit()
        return pr

    @staticmethod
    def list_definitions():
        return PipelineDefinition.query.order_by(PipelineDefinition.name).all()

    @staticmethod
    def recent_runs(limit: int = 50):
        return PipelineRun.query.order_by(PipelineRun.started_at.desc()).limit(limit).all()
