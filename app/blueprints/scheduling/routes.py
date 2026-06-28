from flask import jsonify, request
from . import bp
from ...services.scheduling import *
from ...models.task import Task
from ...models.staff_schedule import StaffSchedule
from datetime import date, time, datetime

from ...services.scheduling.scheduling_service import SchedulingService
from ...services.scheduling.task_service import TaskService


@bp.route('/schedules', methods=['GET'])
def list_schedules():
    schedules = StaffSchedule.query.all()

    return jsonify([
        {
            "id": schedule.id
        }
        for schedule in schedules
    ])


@bp.route('/schedule', methods=['POST'])
def create_schedule():
    payload = request.json or {}

    schedule_date = date.fromisoformat(payload["schedule_date"])
    start_time = time.fromisoformat(payload["start_time"])
    end_time = time.fromisoformat(payload["end_time"])

    schedule = SchedulingService.assign_shift(
        user_id=payload["user_id"],
        role_id=payload.get("role_id"),
        schedule_date=schedule_date,
        shift_name=payload["shift_name"],
        start_time=start_time,
        end_time=end_time,
        notes=payload.get("notes"),
    )

    return jsonify({
        "id": schedule.id,
        "user_id": schedule.user_id,
        "shift_name": schedule.shift_name,
        "status": schedule.status,
    }), 201


@bp.route('/tasks', methods=['GET'])
def list_tasks():
   tasks = Task.query.all()

   return jsonify([
    {
        "id": task.id,
        "title": task.title,
        "status": task.status,
        "priority": task.priority
    }
    for task in tasks
])


@bp.route('/task', methods=['POST'])
def create_task():
    payload = request.json or {}

    due_date = payload.get("due_date")
    if due_date:
        due_date = datetime.fromisoformat(due_date)

    task = TaskService.create_task(
        title=payload["title"],
        description=payload.get("description"),
        created_by_id=payload.get("created_by_id"),
        task_type=payload.get("task_type"),
        priority=payload.get("priority", "medium"),
        due_date=due_date,
        related_entity_type=payload.get("related_entity_type"),
        related_entity_id=payload.get("related_entity_id"),
        notes=payload.get("notes"),
    )

    return jsonify({
        "id": task.id,
        "title": task.title,
        "status": task.status,
        "priority": task.priority,
    }), 201