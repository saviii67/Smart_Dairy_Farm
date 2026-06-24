from datetime import datetime
import os

from ...extensions import db
from ...models.backup_record import BackupRecord
from ...models.system_log import SystemLog


class BackupService:
    """Handles backup job creation, metadata, and basic local-file backup placeholders."""

    @staticmethod
    def create_backup_record(backup_type: str = 'full', storage_location: str | None = None, file_name: str | None = None, initiated_by_id: int | None = None, encrypted: bool = False, metadata: dict | None = None):
        rec = BackupRecord(
            backup_type=backup_type,
            started_at=datetime.utcnow(),
            status='running',
            storage_location=storage_location,
            file_name=file_name,
            encrypted=encrypted,
            metadata=metadata or {},
            initiated_by_id=initiated_by_id,
        )
        db.session.add(rec)
        db.session.commit()
        return rec

    @staticmethod
    def complete_backup(backup_id: int, file_path: str | None = None, size_bytes: int | None = None, checksum: str | None = None, status: str = 'completed'):
        rec = BackupRecord.query.get(backup_id)
        if not rec:
            raise ValueError(f'BackupRecord {backup_id} not found')
        rec.completed_at = datetime.utcnow()
        rec.status = status
        rec.file_name = file_path or rec.file_name
        rec.size_bytes = size_bytes or rec.size_bytes
        rec.checksum = checksum or rec.checksum
        db.session.commit()

        SystemLog(log_type='backup', level='info', message=f'Backup {backup_id} completed', metadata={'backup_id': backup_id}).save = lambda: None
        return rec

    @staticmethod
    def list_backups(limit: int = 100):
        return BackupRecord.query.order_by(BackupRecord.started_at.desc()).limit(limit).all()
