from datetime import datetime

from ...extensions import db
from ...models.system_log import SystemLog


class LoggingService:
    """Simple wrapper around SystemLog to persist operational logs."""

    @staticmethod
    def log(log_type: str, level: str, message: str, source: str | None = None, metadata: dict | None = None):
        rec = SystemLog(
            log_type=log_type,
            level=level,
            message=message,
            source=source,
            metadata=metadata or {},
            created_at=datetime.utcnow(),
        )
        db.session.add(rec)
        db.session.commit()
        return rec

    @staticmethod
    def recent(limit: int = 100):
        return SystemLog.query.order_by(SystemLog.created_at.desc()).limit(limit).all()
