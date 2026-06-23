from datetime import datetime

from ..extensions import db


class Reminder(db.Model):
    """Reminders for upcoming tasks, maintenance, and missed actions."""

    __tablename__ = 'reminders'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True, index=True)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id'), nullable=True, index=True)
    maintenance_schedule_id = db.Column(db.Integer, db.ForeignKey('maintenance_schedules.id'), nullable=True, index=True)
    alert_id = db.Column(db.Integer, db.ForeignKey('alerts.id'), nullable=True, index=True)
    source_type = db.Column(db.String(100), nullable=True)
    source_id = db.Column(db.Integer, nullable=True)
    message = db.Column(db.Text, nullable=False)
    scheduled_at = db.Column(db.DateTime, nullable=False, index=True)
    sent_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), default='pending', nullable=False)
    channel = db.Column(db.String(50), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    user = db.relationship('User', backref='reminders')
    task = db.relationship('Task', backref='reminders')
    maintenance_schedule = db.relationship('MaintenanceSchedule', backref='reminders')
    alert = db.relationship('Alert', backref='reminders')

    def __repr__(self):
        return (
            f'<Reminder id={self.id} user_id={self.user_id} scheduled_at={self.scheduled_at} ' 
            f'status={self.status}>'
        )
