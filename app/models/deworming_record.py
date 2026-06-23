from datetime import datetime

from ..extensions import db


class DewormingRecord(db.Model):
    """Deworming treatment history and schedule."""

    __tablename__ = 'deworming_records'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    drug_name = db.Column(db.String(200), nullable=False)
    dosage = db.Column(db.String(100), nullable=False)
    administered_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    administered_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    next_due_date = db.Column(db.Date, nullable=True)
    withdrawal_period_days = db.Column(db.Integer, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(50), default='completed', nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='deworming_records')
    administered_by = db.relationship('User', backref='deworming_records')

    def __repr__(self):
        return f'<DewormingRecord id={self.id} cow_id={self.cow_id} drug={self.drug_name}>'
