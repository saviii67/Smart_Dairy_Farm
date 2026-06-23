from datetime import datetime

from ...extensions import db
from ...models.reminder import Reminder
from ...models.user import User
from ...models.task import Task
from ...models.maintenance_schedule import MaintenanceSchedule
from ...models.alert import Alert


class ReminderService:
    """Service for scheduling and managing reminders."""

    @staticmethod
    def create_reminder(user_id: int | None, message: str, scheduled_at: datetime, task_id: int | None = None, maintenance_schedule_id: int | None = None, alert_id: int | None = None, source_type: str | None = None, source_id: int | None = None, channel: str | None = None):
        if user_id:
            user = User.query.get(user_id)
            if not user:
                raise ValueError(f'User with id {user_id} not found.')

        if task_id:
            task = Task.query.get(task_id)
            if not task:
                raise ValueError(f'Task with id {task_id} not found.')

        if maintenance_schedule_id:
            maintenance = MaintenanceSchedule.query.get(maintenance_schedule_id)
            if not maintenance:
                raise ValueError(f'MaintenanceSchedule with id {maintenance_schedule_id} not found.')

        if alert_id:
            alert = Alert.query.get(alert_id)
            if not alert:
                raise ValueError(f'Alert with id {alert_id} not found.')

        reminder = Reminder(
            user_id=user_id,
            task_id=task_id,
            maintenance_schedule_id=maintenance_schedule_id,
            alert_id=alert_id,
            source_type=source_type,
            source_id=source_id,
            message=message,
            scheduled_at=scheduled_at,
            status='pending',
            channel=channel,
        )
        db.session.add(reminder)
        db.session.commit()
        return reminder

    @staticmethod
    def mark_sent(reminder_id: int):
        reminder = Reminder.query.get(reminder_id)
        if not reminder:
            raise ValueError(f'Reminder with id {reminder_id} not found.')

        reminder.status = 'sent'
        reminder.sent_at = datetime.utcnow()
        db.session.commit()
        return reminder

    @staticmethod
    def get_due_reminders(current_time: datetime | None = None):
        current_time = current_time or datetime.utcnow()
        return Reminder.query.filter(Reminder.scheduled_at <= current_time, Reminder.status == 'pending').order_by(Reminder.scheduled_at).all()

    @staticmethod
    def get_reminders_for_user(user_id: int):
        return Reminder.query.filter_by(user_id=user_id).order_by(Reminder.scheduled_at).all()

    @staticmethod
    def update_reminder(reminder_id: int, **kwargs):
        reminder = Reminder.query.get(reminder_id)
        if not reminder:
            raise ValueError(f'Reminder with id {reminder_id} not found.')

        allowed_fields = ['message', 'scheduled_at', 'status', 'channel', 'notes']
        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(reminder, field, value)
        db.session.commit()
        return reminder
