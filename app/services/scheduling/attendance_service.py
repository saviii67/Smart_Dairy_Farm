from datetime import datetime, date

from ...extensions import db
from ...models.attendance import Attendance
from ...models.user import User


class AttendanceService:
    """Service for tracking attendance and leave."""

    @staticmethod
    def check_in(user_id: int, check_in_at: datetime | None = None):
        user = User.query.get(user_id)
        if not user:
            raise ValueError(f'User with id {user_id} not found.')

        check_in_at = check_in_at or datetime.utcnow()
        attendance_date = check_in_at.date()

        attendance = Attendance.query.filter_by(user_id=user_id, attendance_date=attendance_date).first()
        if not attendance:
            attendance = Attendance(
                user_id=user_id,
                attendance_date=attendance_date,
                check_in_at=check_in_at,
                status='present',
            )
            db.session.add(attendance)
        else:
            attendance.check_in_at = check_in_at
            attendance.status = 'present'

        db.session.commit()
        return attendance

    @staticmethod
    def check_out(user_id: int, check_out_at: datetime | None = None):
        user = User.query.get(user_id)
        if not user:
            raise ValueError(f'User with id {user_id} not found.')

        check_out_at = check_out_at or datetime.utcnow()
        attendance_date = check_out_at.date()

        attendance = Attendance.query.filter_by(user_id=user_id, attendance_date=attendance_date).first()
        if not attendance:
            raise ValueError('Attendance record not found for today.')

        attendance.check_out_at = check_out_at
        db.session.commit()
        return attendance

    @staticmethod
    def record_leave(user_id: int, leave_type: str, leave_reason: str | None = None, leave_date: date | None = None):
        user = User.query.get(user_id)
        if not user:
            raise ValueError(f'User with id {user_id} not found.')

        leave_date = leave_date or date.today()

        attendance = Attendance(
            user_id=user_id,
            attendance_date=leave_date,
            status='leave',
            leave_type=leave_type,
            leave_reason=leave_reason,
        )
        db.session.add(attendance)
        db.session.commit()
        return attendance

    @staticmethod
    def get_attendance_for_user(user_id: int, from_date: date | None = None, to_date: date | None = None):
        query = Attendance.query.filter_by(user_id=user_id)
        if from_date:
            query = query.filter(Attendance.attendance_date >= from_date)
        if to_date:
            query = query.filter(Attendance.attendance_date <= to_date)
        return query.order_by(Attendance.attendance_date.desc()).all()

    @staticmethod
    def get_attendance_for_date(attendance_date: date):
        return Attendance.query.filter_by(attendance_date=attendance_date).order_by(Attendance.user_id).all()
