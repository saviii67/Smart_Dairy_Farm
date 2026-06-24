from datetime import datetime

from ..extensions import db


class BackupRecord(db.Model):
    """Metadata and history for backup operations (full and incremental)."""

    __tablename__ = 'backup_records'

    id = db.Column(db.Integer, primary_key=True)
    backup_type = db.Column(db.String(50), nullable=False)  # full|incremental
    started_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), nullable=False, default='pending')
    storage_location = db.Column(db.String(512), nullable=True)
    file_name = db.Column(db.String(512), nullable=True)
    size_bytes = db.Column(db.BigInteger, nullable=True)
    checksum = db.Column(db.String(255), nullable=True)
    encrypted = db.Column(db.Boolean, default=False, nullable=False)
    retention_until = db.Column(db.DateTime, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    initiated_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    initiated_by = db.relationship('User', backref='backup_records')

    def __repr__(self):
        return f'<BackupRecord id={self.id} type={self.backup_type} status={self.status}>'
