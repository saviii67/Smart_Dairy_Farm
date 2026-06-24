from datetime import datetime

from ...extensions import db
from ...models.migration_record import MigrationRecord


class MigrationService:
    """Foundation for executing and recording DB migrations."""

    @staticmethod
    def record_migration(revision: str, description: str | None = None, applied_by: str | None = None, direction: str = 'upgrade', metadata: dict | None = None):
        rec = MigrationRecord(
            revision=revision,
            description=description,
            applied_at=datetime.utcnow(),
            applied_by=applied_by,
            status='applied' if direction == 'upgrade' else 'reverted',
            direction=direction,
            metadata=metadata or {},
        )
        db.session.add(rec)
        db.session.commit()
        return rec

    @staticmethod
    def get_history(limit: int = 100):
        return MigrationRecord.query.order_by(MigrationRecord.applied_at.desc()).limit(limit).all()
