from datetime import datetime

from ..extensions import db


class RestoreRecord(db.Model):
    """Tracks restore operations and verification results."""

    __tablename__ = 'restore_records'

    id = db.Column(db.Integer, primary_key=True)
    backup_id = db.Column(db.Integer, db.ForeignKey('backup_records.id'), nullable=False, index=True)
    started_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), nullable=False, default='pending')
    verified = db.Column(db.Boolean, default=False, nullable=False)
    verification_message = db.Column(db.Text, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    initiated_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    backup = db.relationship('BackupRecord', backref='restore_records')
    initiated_by = db.relationship('User', backref='restore_records')

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<RestoreRecord id={self.id} backup_id={self.backup_id} status={self.status}>'
