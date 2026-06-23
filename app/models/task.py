from datetime import datetime

from ..extensions import db


class Task(db.Model):
    """Task assignments and completion tracking."""

    __tablename__ = 'tasks'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    assigned_to_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True, index=True)
    priority = db.Column(db.String(50), default='medium', nullable=False)
    status = db.Column(db.String(50), default='open', nullable=False)
    start_at = db.Column(db.DateTime, nullable=True)
    due_date = db.Column(db.Date, nullable=True, index=True)
    completed_at = db.Column(db.DateTime, nullable=True)
    duration_seconds = db.Column(db.Integer, nullable=True)
    task_type = db.Column(db.String(100), nullable=True)
    related_entity_type = db.Column(db.String(100), nullable=True)
    related_entity_id = db.Column(db.Integer, nullable=True)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', foreign_keys=[created_by_id], backref='created_tasks')
    assigned_to = db.relationship('User', foreign_keys=[assigned_to_id], backref='assigned_tasks')

    def __repr__(self):
        return f'<Task id={self.id} title={self.title} status={self.status}>'
