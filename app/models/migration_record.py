from datetime import datetime

from ..extensions import db


class MigrationRecord(db.Model):
    """Tracks migration history and execution metadata."""

    __tablename__ = 'migration_records'

    id = db.Column(db.Integer, primary_key=True)
    revision = db.Column(db.String(100), nullable=False, index=True)
    description = db.Column(db.String(255), nullable=True)
    applied_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    applied_by = db.Column(db.String(200), nullable=True)
    status = db.Column(db.String(50), nullable=False, default='applied')
    direction = db.Column(db.String(10), nullable=False, default='upgrade')
    meta_data = db.Column(db.JSON, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<MigrationRecord rev={self.revision} status={self.status}>'
