from datetime import date

from ...extensions import db
from ...models.staff_schedule import StaffSchedule
from ...models.user import User
from ...models.roles import Role


class SchedulingService:
    """Service for staff rosters and shift scheduling."""

    @staticmethod
    def assign_shift(user_id: int, role_id: int | None, schedule_date: date, shift_name: str, start_time, end_time, notes: str | None = None):
        user = User.query.get(user_id)
        if not user:
            raise ValueError(f'User with id {user_id} not found.')

        if role_id:
            role = Role.query.get(role_id)
            if not role:
                raise ValueError(f'Role with id {role_id} not found.')

        schedule = StaffSchedule(
            user_id=user_id,
            role_id=role_id,
            schedule_date=schedule_date,
            shift_name=shift_name,
            start_time=start_time,
            end_time=end_time,
            status='scheduled',
            notes=notes,
        )
        db.session.add(schedule)
        db.session.commit()
        return schedule

    @staticmethod
    def get_schedule_for_user(user_id: int, from_date: date | None = None, to_date: date | None = None):
        query = StaffSchedule.query.filter_by(user_id=user_id)
        if from_date:
            query = query.filter(StaffSchedule.schedule_date >= from_date)
        if to_date:
            query = query.filter(StaffSchedule.schedule_date <= to_date)
        return query.order_by(StaffSchedule.schedule_date, StaffSchedule.start_time).all()

    @staticmethod
    def get_schedule_for_date(schedule_date: date):
        return StaffSchedule.query.filter_by(schedule_date=schedule_date).order_by(StaffSchedule.start_time).all()

    @staticmethod
    def update_schedule(schedule_id: int, **kwargs):
        schedule = StaffSchedule.query.get(schedule_id)
        if not schedule:
            raise ValueError(f'StaffSchedule with id {schedule_id} not found.')

        allowed_fields = ['role_id', 'shift_name', 'start_time', 'end_time', 'status', 'notes']
        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(schedule, field, value)
        db.session.commit()
        return schedule

    @staticmethod
    def cancel_shift(schedule_id: int, notes: str | None = None):
        schedule = StaffSchedule.query.get(schedule_id)
        if not schedule:
            raise ValueError(f'StaffSchedule with id {schedule_id} not found.')

        schedule.status = 'cancelled'
        if notes:
            schedule.notes = notes
        db.session.commit()
        return schedule
