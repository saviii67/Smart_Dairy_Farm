from datetime import datetime

from ...extensions import db
from ...models.notification import Notification
from ...models.alert import Alert


class NotificationService:
    """Service for managing notification records and channel placeholders."""

    CHANNELS = ('email', 'sms', 'push')
    STATUS_VALUES = ('pending', 'sent', 'failed')

    @classmethod
    def queue_notification(cls, alert_id: int, channel: str, recipient: str):
        if channel not in cls.CHANNELS:
            raise ValueError(f'Invalid notification channel: {channel}')

        notification = Notification(
            alert_id=alert_id,
            channel=channel,
            recipient=recipient,
            status='pending',
        )
        db.session.add(notification)
        db.session.commit()
        return notification

    @classmethod
    def mark_sent(cls, notification_id: int):
        notification = Notification.query.get(notification_id)
        if not notification:
            raise ValueError(f'Notification with id {notification_id} not found.')

        notification.status = 'sent'
        notification.sent_at = datetime.utcnow()
        notification.delivered_at = datetime.utcnow()
        db.session.commit()
        return notification

    @classmethod
    def mark_failed(cls, notification_id: int, failure_reason: str):
        notification = Notification.query.get(notification_id)
        if not notification:
            raise ValueError(f'Notification with id {notification_id} not found.')

        notification.status = 'failed'
        notification.failure_reason = failure_reason
        notification.sent_at = datetime.utcnow()
        db.session.commit()
        return notification

    @staticmethod
    def get_pending_notifications():
        return Notification.query.filter_by(status='pending').order_by(Notification.created_at).all()

    @staticmethod
    def get_notifications_for_alert(alert_id: int):
        return Notification.query.filter_by(alert_id=alert_id).order_by(Notification.created_at).all()

    @staticmethod
    def get_notification_summary(alert_id: int):
        notifications = Notification.query.filter_by(alert_id=alert_id).all()
        return {
            'alert_id': alert_id,
            'total': len(notifications),
            'sent': sum(1 for n in notifications if n.status == 'sent'),
            'failed': sum(1 for n in notifications if n.status == 'failed'),
            'pending': sum(1 for n in notifications if n.status == 'pending'),
        }
