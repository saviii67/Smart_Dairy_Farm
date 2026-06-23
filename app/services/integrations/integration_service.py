from datetime import datetime

from ...extensions import db
from ...models.integration import Integration
from ...models.integration_log import IntegrationLog


class IntegrationService:
    """Manages integration registration, metadata, and audit logs."""

    @classmethod
    def register_integration(cls, name: str, integration_type: str, provider: str | None = None, metadata: dict | None = None, config: dict | None = None, created_by_id: int | None = None):
        integration = Integration(
            name=name,
            integration_type=integration_type,
            provider=provider,
            metadata=metadata or {},
            config=config or {},
            active=True,
            created_by_id=created_by_id,
            status='registered',
            last_synced_at=None,
        )
        db.session.add(integration)
        db.session.commit()
        return integration

    @classmethod
    def log_event(cls, integration_id: int, event_type: str, status: str, message: str | None = None, meta: dict | None = None):
        log = IntegrationLog(
            integration_id=integration_id,
            event_type=event_type,
            status=status,
            message=message,
            meta=meta or {},
        )
        db.session.add(log)
        db.session.commit()
        return log

    @classmethod
    def set_status(cls, integration_id: int, status: str, message: str | None = None):
        integration = Integration.query.get(integration_id)
        if not integration:
            raise ValueError(f'Integration with id {integration_id} not found.')
        integration.status = status
        integration.last_synced_at = datetime.utcnow()
        db.session.commit()
        if message:
            cls.log_event(integration_id, 'status_update', status, message)
        return integration
