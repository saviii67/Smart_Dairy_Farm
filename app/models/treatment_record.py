from datetime import datetime

from ..extensions import db


class TreatmentRecord(db.Model):
    """Treatment records for diseases and health events."""

    __tablename__ = 'treatment_records'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    health_event_id = db.Column(db.Integer, db.ForeignKey('health_events.id'), nullable=True, index=True)
    prescribed_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    medicine_name = db.Column(db.String(255), nullable=False)
    dosage = db.Column(db.String(100), nullable=False)
    frequency = db.Column(db.String(100), nullable=True)
    administration_route = db.Column(db.String(100), nullable=True)
    duration_days = db.Column(db.Integer, nullable=True)
    withdrawal_period_days = db.Column(db.Integer, nullable=True)

    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=True)
    status = db.Column(db.String(50), default='ongoing', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='treatment_records')
    health_event = db.relationship('HealthEvent', backref='treatment_records')
    prescribed_by = db.relationship('User', backref='prescribed_treatments')

    def __repr__(self):
        return f'<TreatmentRecord id={self.id} cow_id={self.cow_id} medicine={self.medicine_name}>'
