from ...models.inventory_item import InventoryItem
from ...services.alerts.alert_service import AlertService
from ...services.alerts.notification_service import NotificationService


class ReorderService:
    """Detect low-stock items and kick off reorder notifications."""

    @staticmethod
    def identify_reorder_candidates():
        return InventoryItem.query.filter(
            InventoryItem.active == True,
            InventoryItem.quantity_on_hand <= InventoryItem.reorder_level,
        ).all()

    @staticmethod
    def notify_reorder_needed():
        candidates = ReorderService.identify_reorder_candidates()
        notifications = []
        for item in candidates:
            message = f'Reorder needed for {item.name}: on hand {item.quantity_on_hand} {item.unit}, reorder level {item.reorder_level} {item.unit}.'
            alert = AlertService.create_alert(
                source_type='inventory',
                severity='high',
                description=message,
                source_id=item.id,
            )
            notification = NotificationService.queue_notification(
                alert_id=alert.id,
                channel='email',
                recipient='inventory@farm.local',
            )
            notifications.append({'alert': alert, 'notification': notification})
        return notifications
