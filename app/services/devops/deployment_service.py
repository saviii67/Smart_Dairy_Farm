from datetime import datetime

from ...extensions import db
from ...models.deployment_record import DeploymentRecord
from ...models.system_log import SystemLog


class DeploymentService:
    """Handles recording deployments and rollbacks (placeholders)."""

    @staticmethod
    def record_deployment(version: str, deployed_by: str | None = None, status: str = 'deployed', notes: str | None = None, metadata: dict | None = None):
        rec = DeploymentRecord(
            version=version,
            deployed_at=datetime.utcnow(),
            deployed_by=deployed_by,
            status=status,
            notes=notes,
            metadata=metadata or {},
        )
        db.session.add(rec)
        db.session.commit()
        SystemLog(log_type='deployment', level='info', message=f'Deployment {version} recorded').save = lambda: None
        return rec

    @staticmethod
    def list_deployments(limit: int = 50):
        return DeploymentRecord.query.order_by(DeploymentRecord.deployed_at.desc()).limit(limit).all()
