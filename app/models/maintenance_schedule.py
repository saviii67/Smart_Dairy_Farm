from datetime import datetime

from ..extensions import db


class MaintenanceSchedule(db.Model):
    """Equipment maintenance tasks and recurring schedules."""

    __tablename__ = 'maintenance_schedules'

    id = db.Column(db.Integer, primary_key=True)
    equipment_name = db.Column(db.String(200), nullable=False)
    task_description = db.Column(db.Text, nullable=True)
    assigned_to_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True, index=True)
    scheduled_date = db.Column(db.Date, nullable=False, index=True)
    due_date = db.Column(db.Date, nullable=True, index=True)
    completed_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), default='scheduled', nullable=False)
    recurring_rule = db.Column(db.String(200), nullable=True)
    priority = db.Column(db.String(50), default='medium', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    assigned_to = db.relationship('User', backref='maintenance_schedules')

    def __repr__(self):
        return f'<MaintenanceSchedule id={self.id} equipment={self.equipment_name} status={self.status}>'
