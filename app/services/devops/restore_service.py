from datetime import datetime

from ...extensions import db
from ...models.restore_record import RestoreRecord
from ...models.backup_record import BackupRecord
from ...models.system_log import SystemLog


class RestoreService:
    """Handles restore operations and verification placeholders."""

    @staticmethod
    def start_restore(backup_id: int, initiated_by_id: int | None = None, metadata: dict | None = None):
        backup = BackupRecord.query.get(backup_id)
        if not backup:
            raise ValueError(f'BackupRecord {backup_id} not found')
        rec = RestoreRecord(
            backup_id=backup_id,
            started_at=datetime.utcnow(),
            status='running',
            metadata=metadata or {},
            initiated_by_id=initiated_by_id,
        )
        db.session.add(rec)
        db.session.commit()
        return rec

    @staticmethod
    def complete_restore(restore_id: int, verified: bool = False, verification_message: str | None = None, status: str = 'completed'):
        rec = RestoreRecord.query.get(restore_id)
        if not rec:
            raise ValueError(f'RestoreRecord {restore_id} not found')
        rec.completed_at = datetime.utcnow()
        rec.status = status
        rec.verified = verified
        rec.verification_message = verification_message
        db.session.commit()
        SystemLog(log_type='restore', level='info', message=f'Restore {restore_id} completed').save = lambda: None
        return rec

    @staticmethod
    def get_restore_history(limit: int = 100):
        return RestoreRecord.query.order_by(RestoreRecord.started_at.desc()).limit(limit).all()
