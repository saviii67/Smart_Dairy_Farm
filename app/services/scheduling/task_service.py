from datetime import datetime

from ...extensions import db
from ...models.task import Task
from ...models.user import User


class TaskService:
    """Service for creating, assigning, and completing tasks."""

    @staticmethod
    def create_task(title: str, description: str | None = None, created_by_id: int | None = None, task_type: str | None = None, priority: str = 'medium', due_date=None, related_entity_type: str | None = None, related_entity_id: int | None = None, notes: str | None = None):
        if created_by_id:
            user = User.query.get(created_by_id)
            if not user:
                raise ValueError(f'User with id {created_by_id} not found.')

        task = Task(
            title=title,
            description=description,
            created_by_id=created_by_id,
            priority=priority,
            status='open',
            task_type=task_type,
            due_date=due_date,
            related_entity_type=related_entity_type,
            related_entity_id=related_entity_id,
            notes=notes,
        )
        db.session.add(task)
        db.session.commit()
        return task

    @staticmethod
    def assign_task(task_id: int, assigned_to_id: int):
        task = Task.query.get(task_id)
        if not task:
            raise ValueError(f'Task with id {task_id} not found.')

        user = User.query.get(assigned_to_id)
        if not user:
            raise ValueError(f'User with id {assigned_to_id} not found.')

        task.assigned_to_id = assigned_to_id
        db.session.commit()
        return task

    @staticmethod
    def start_task(task_id: int):
        task = Task.query.get(task_id)
        if not task:
            raise ValueError(f'Task with id {task_id} not found.')

        task.start_at = datetime.utcnow()
        task.status = 'in_progress'
        db.session.commit()
        return task

    @staticmethod
    def complete_task(task_id: int):
        task = Task.query.get(task_id)
        if not task:
            raise ValueError(f'Task with id {task_id} not found.')

        task.completed_at = datetime.utcnow()
        if task.start_at:
            task.duration_seconds = int((task.completed_at - task.start_at).total_seconds())
        task.status = 'completed'
        db.session.commit()
        return task

    @staticmethod
    def update_task(task_id: int, **kwargs):
        task = Task.query.get(task_id)
        if not task:
            raise ValueError(f'Task with id {task_id} not found.')

        allowed_fields = ['title', 'description', 'priority', 'status', 'due_date', 'notes', 'task_type', 'related_entity_type', 'related_entity_id']
        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(task, field, value)
        db.session.commit()
        return task

    @staticmethod
    def get_tasks_for_user(user_id: int):
        return Task.query.filter_by(assigned_to_id=user_id).order_by(Task.due_date).all()

    @staticmethod
    def get_open_tasks():
        return Task.query.filter(Task.status != 'completed').order_by(Task.due_date).all()
