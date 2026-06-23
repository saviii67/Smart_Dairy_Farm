from datetime import datetime

from ..extensions import db


class MilkingSession(db.Model):
    """Represents a single milking event (morning/evening) for an animal."""

    __tablename__ = 'milking_sessions'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=True)
    session_type = db.Column(db.String(50), nullable=False, default='milking')
    shift = db.Column(db.String(50), nullable=False)

    session_date = db.Column(db.Date, nullable=False, index=True)
    started_at = db.Column(db.DateTime, nullable=False)
    ended_at = db.Column(db.DateTime, nullable=True)

    yield_liters = db.Column(db.Float, nullable=True)
    duration_seconds = db.Column(db.Integer, nullable=True)

    status = db.Column(db.String(50), default='in_progress', nullable=False)
    reconciliation_status = db.Column(db.String(50), default='pending', nullable=False)

    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='milking_sessions')
    device = db.relationship('Device', backref='milking_sessions')
    milk_quality = db.relationship('MilkQuality', backref='milking_session', cascade='all, delete-orphan')

    def __repr__(self):
        return (
            f'<MilkingSession id={self.id} cow_id={self.cow_id} '
            f'shift={self.shift} session_date={self.session_date}>')
