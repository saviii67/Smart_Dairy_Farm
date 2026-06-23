from datetime import datetime, timedelta

from ...extensions import db
from ...models.sync_job import SyncJob
from ...models.integration import Integration
from ...models.integration_log import IntegrationLog


class SyncService:
    """Foundation for import/export sync jobs, retries, and synchronization tracking."""

    @classmethod
    def create_sync_job(cls, integration_id: int, job_type: str, payload: dict | None = None, external_reference: str | None = None, next_retry_at: datetime | None = None):
        job = SyncJob(
            integration_id=integration_id,
            job_type=job_type,
            payload=payload or {},
            external_reference=external_reference,
            status='pending',
            attempt_count=0,
            next_retry_at=next_retry_at,
        )
        db.session.add(job)
        db.session.commit()
        return job

    @classmethod
    def process_due_jobs(cls):
        now = datetime.utcnow()
        jobs = SyncJob.query.filter(SyncJob.status.in_(['pending', 'failed']), SyncJob.next_retry_at <= now).all()
        processed = []
        for job in jobs:
            try:
                job.status = 'running'
                job.attempt_count += 1
                job.last_attempt_at = now
                db.session.commit()

                job.status = 'completed'
                job.error_message = None
                job.next_retry_at = None
                db.session.commit()
                processed.append(job)
                cls.log_sync_event(job, 'completed', 'Sync job completed as placeholder.')
            except Exception as exc:
                job.status = 'failed'
                job.error_message = str(exc)
                job.next_retry_at = now + timedelta(minutes=15)
                db.session.commit()
                cls.log_sync_event(job, 'failed', str(exc))
        return processed

    @classmethod
    def log_sync_event(cls, job: SyncJob, status: str, message: str | None = None):
        log = IntegrationLog(
            integration_id=job.integration_id,
            event_type=f'sync_{job.job_type}',
            status=status,
            message=message,
            meta={
                'sync_job_id': job.id,
                'attempt_count': job.attempt_count,
            },
        )
        db.session.add(log)
        db.session.commit()
        return log
