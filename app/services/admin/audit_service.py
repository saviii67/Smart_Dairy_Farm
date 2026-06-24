from ...extensions import db
from ...models.audit_log import AuditLog


class AuditService:
    """Provides audit logging and retrieval for platform events."""

    @staticmethod
    def log_event(event_type: str, user_id: int | None = None, action: str | None = None, status: str = 'success', message: str | None = None, target_type: str | None = None, target_id: int | None = None, metadata: dict | None = None, source_ip: str | None = None, user_agent: str | None = None):
        entry = AuditLog(
            event_type=event_type,
            user_id=user_id,
            action=action or event_type,
            status=status,
            message=message,
            target_type=target_type,
            target_id=target_id,
            metadata=metadata or {},
            source_ip=source_ip,
            user_agent=user_agent,
        )
        db.session.add(entry)
        db.session.commit()
        return entry

    @staticmethod
    def get_audit_trail(user_id: int | None = None, event_type: str | None = None, limit: int = 100):
        query = AuditLog.query.order_by(AuditLog.created_at.desc())
        if user_id:
            query = query.filter_by(user_id=user_id)
        if event_type:
            query = query.filter_by(event_type=event_type)
        return query.limit(limit).all()
