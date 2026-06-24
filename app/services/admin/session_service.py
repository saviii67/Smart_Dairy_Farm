from ...extensions import db
from ...models.session_event import SessionEvent
from ...models.user import User


class SessionService:
    """Tracks login, logout, account lock, and session lifecycle events."""

    @staticmethod
    def record_session_event(user_id: int | None, session_id: str | None, event: str, status: str | None = None, source_ip: str | None = None, user_agent: str | None = None, message: str | None = None, metadata: dict | None = None):
        if user_id:
            user = User.query.get(user_id)
            if not user:
                raise ValueError(f'User with id {user_id} not found.')

        entry = SessionEvent(
            user_id=user_id,
            session_id=session_id,
            event=event,
            status=status,
            source_ip=source_ip,
            user_agent=user_agent,
            message=message,
            metadata=metadata or {},
        )
        db.session.add(entry)
        db.session.commit()
        return entry

    @staticmethod
    def get_session_history(user_id: int | None = None, session_id: str | None = None, limit: int = 100):
        query = SessionEvent.query.order_by(SessionEvent.created_at.desc())
        if user_id:
            query = query.filter_by(user_id=user_id)
        if session_id:
            query = query.filter_by(session_id=session_id)
        return query.limit(limit).all()
