from datetime import datetime

from ....extensions import db
from ....models.webhook import Webhook
from ....models.integration_log import IntegrationLog


class WebhookService:
    """Manages incoming and outgoing webhook registration and delivery tracking."""

    @classmethod
    def register_webhook(cls, name: str, target_url: str, event_types: list[str] | None = None, secret: str | None = None, created_by_id: int | None = None):
        webhook = Webhook(
            name=name,
            target_url=target_url,
            event_types=event_types or [],
            secret=secret,
            active=True,
            created_by_id=created_by_id,
            last_delivery_status=None,
        )
        db.session.add(webhook)
        db.session.commit()
        return webhook

    @classmethod
    def record_delivery(cls, webhook_id: int, status: str, message: str | None = None):
        webhook = Webhook.query.get(webhook_id)
        if not webhook:
            raise ValueError(f'Webhook with id {webhook_id} not found.')
        webhook.last_delivery_status = status
        webhook.last_delivery_at = datetime.utcnow()
        db.session.commit()

        IntegrationLog(
            integration_id=None,
            event_type='webhook_delivery',
            status=status,
            message=message,
            meta={'webhook_id': webhook_id},
        )
        db.session.commit()

        return webhook

    @classmethod
    def get_webhook_by_event(cls, event_type: str):
        return Webhook.query.filter(Webhook.active == True, Webhook.event_types.contains([event_type])).all()
