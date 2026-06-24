from datetime import datetime, timedelta

from ...extensions import db
from ...models.scheduled_job import ScheduledJob
from ...models.job_execution import JobExecution
from ...models.system_log import SystemLog


class SchedulerService:
    """Lightweight scheduler foundation to register and run scheduled jobs."""

    @staticmethod
    def register_job(name: str, job_type: str, schedule: str | None = None, retry_policy: dict | None = None, created_by_id: int | None = None):
        job = ScheduledJob(
            name=name,
            job_type=job_type,
            schedule=schedule,
            enabled=True,
            retry_policy=retry_policy or {},
            created_by_id=created_by_id,
        )
        db.session.add(job)
        db.session.commit()
        return job

    @staticmethod
    def run_job(job_id: int):
        job = ScheduledJob.query.get(job_id)
        if not job:
            raise ValueError(f'Job {job_id} not found')
        exec_rec = JobExecution(job_id=job_id, started_at=datetime.utcnow(), status='running')
        db.session.add(exec_rec)
        db.session.commit()

        try:
            exec_rec.logs = 'Execution placeholder: actual job runner runs here.'
            exec_rec.status = 'completed'
            exec_rec.completed_at = datetime.utcnow()
            exec_rec.runtime_seconds = (exec_rec.completed_at - exec_rec.started_at).total_seconds()
            db.session.commit()
        except Exception as exc:
            exec_rec.status = 'failed'
            exec_rec.logs = str(exc)
            exec_rec.completed_at = datetime.utcnow()
            db.session.commit()
        finally:
            job.last_run_at = datetime.utcnow()
            job.next_run_at = job.next_run_at + timedelta(days=1) if job.next_run_at else None
            db.session.commit()

        SystemLog(log_type='scheduler', level='info', message=f'Job {job_id} executed with status {exec_rec.status}', metadata={'execution_id': exec_rec.id}).save = lambda: None
        return exec_rec

    @staticmethod
    def list_jobs(enabled: bool | None = None):
        query = ScheduledJob.query
        if enabled is not None:
            query = query.filter_by(enabled=enabled)
        return query.order_by(ScheduledJob.name).all()
