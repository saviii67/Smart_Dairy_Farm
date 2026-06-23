from datetime import datetime, timedelta, date

from ...extensions import db
from ...models.milking_session import MilkingSession
from ...models.milk_quality import MilkQuality
from ...models.production_record import ProductionRecord
from ...models.cow import Cow
from ...models.device import Device


class MilkingSessionService:
    """Service for managing milking sessions and yield recording."""

    SESSION_SHIFTS = ('morning', 'evening', 'custom')
    SESSION_STATUSES = ('in_progress', 'completed', 'incomplete', 'error')
    RECONCILIATION_STATUSES = ('pending', 'reconciled', 'discrepancy')

    @classmethod
    def start_session(cls, cow_id: int, shift: str, device_id: int | None = None, session_date: date | None = None):
        """Start a new milking session for an animal."""

        if shift not in cls.SESSION_SHIFTS:
            raise ValueError(f'Invalid shift: {shift}. Must be one of {cls.SESSION_SHIFTS}')

        cow = Cow.query.get(cow_id)
        if not cow:
            raise ValueError(f'Cow with id {cow_id} not found.')

        if device_id:
            device = Device.query.get(device_id)
            if not device:
                raise ValueError(f'Device with id {device_id} not found.')

        session_date = session_date or date.today()
        now = datetime.utcnow()

        session = MilkingSession(
            cow_id=cow_id,
            device_id=device_id,
            session_type='milking',
            shift=shift,
            session_date=session_date,
            started_at=now,
            status='in_progress',
            reconciliation_status='pending',
        )
        db.session.add(session)
        db.session.commit()
        return session

    @classmethod
    def end_session(cls, session_id: int, yield_liters: float | None = None, notes: str | None = None):
        """End a milking session and record yield."""

        session = MilkingSession.query.get(session_id)
        if not session:
            raise ValueError(f'MilkingSession with id {session_id} not found.')

        if session.status == 'completed':
            raise ValueError(f'Session {session_id} is already completed.')

        now = datetime.utcnow()
        session.ended_at = now
        session.yield_liters = yield_liters
        session.status = 'completed'

        if session.started_at and session.ended_at:
            duration = (session.ended_at - session.started_at).total_seconds()
            session.duration_seconds = int(duration)

        if notes:
            session.notes = notes

        db.session.commit()
        return session

    @classmethod
    def get_session(cls, session_id: int):
        """Retrieve a single milking session by id."""
        return MilkingSession.query.get(session_id)

    @classmethod
    def get_sessions_for_cow(cls, cow_id: int, from_date: date | None = None, to_date: date | None = None):
        """Retrieve all sessions for a cow within a date range."""

        query = MilkingSession.query.filter_by(cow_id=cow_id)

        if from_date:
            query = query.filter(MilkingSession.session_date >= from_date)

        if to_date:
            query = query.filter(MilkingSession.session_date <= to_date)

        return query.order_by(MilkingSession.session_date.desc(), MilkingSession.shift).all()

    @classmethod
    def get_sessions_by_shift(cls, shift: str, session_date: date | None = None):
        """Retrieve all sessions for a specific shift on a given date."""

        if shift not in cls.SESSION_SHIFTS:
            raise ValueError(f'Invalid shift: {shift}. Must be one of {cls.SESSION_SHIFTS}')

        session_date = session_date or date.today()
        query = MilkingSession.query.filter_by(shift=shift, session_date=session_date)
        return query.order_by(MilkingSession.started_at).all()

    @classmethod
    def reconcile_sessions(cls, session_date: date | None = None):
        """Mark sessions as reconciled for a date; placeholder for future reconciliation logic."""

        session_date = session_date or date.today()
        sessions = MilkingSession.query.filter_by(session_date=session_date).all()

        for session in sessions:
            if session.status == 'completed':
                session.reconciliation_status = 'reconciled'

        db.session.commit()
        return len(sessions)

    @classmethod
    def get_daily_yield(cls, cow_id: int, session_date: date | None = None):
        """Calculate total daily yield for a cow."""

        session_date = session_date or date.today()
        sessions = MilkingSession.query.filter_by(cow_id=cow_id, session_date=session_date, status='completed').all()

        total_yield = sum(s.yield_liters for s in sessions if s.yield_liters)
        return total_yield

    @classmethod
    def get_shift_yield(cls, cow_id: int, shift: str, session_date: date | None = None):
        """Get yield for a specific shift."""

        if shift not in cls.SESSION_SHIFTS:
            raise ValueError(f'Invalid shift: {shift}. Must be one of {cls.SESSION_SHIFTS}')

        session_date = session_date or date.today()
        sessions = MilkingSession.query.filter_by(
            cow_id=cow_id,
            shift=shift,
            session_date=session_date,
            status='completed',
        ).all()

        total_yield = sum(s.yield_liters for s in sessions if s.yield_liters)
        return total_yield
