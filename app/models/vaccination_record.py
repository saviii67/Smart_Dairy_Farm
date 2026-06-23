from datetime import datetime

from ..extensions import db


class VaccinationRecord(db.Model):
    """Vaccination history and schedule for individual animals."""

    __tablename__ = 'vaccination_records'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    disease_id = db.Column(db.Integer, db.ForeignKey('diseases.id'), nullable=True, index=True)
    administered_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    vaccine_name = db.Column(db.String(255), nullable=False)
    batch_number = db.Column(db.String(100), nullable=True)
    dose_ml = db.Column(db.Float, nullable=True)
    route = db.Column(db.String(100), nullable=True)
    site = db.Column(db.String(100), nullable=True)

    administered_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    next_due_date = db.Column(db.Date, nullable=True)
    withdrawal_period_days = db.Column(db.Integer, nullable=True)
    status = db.Column(db.String(50), default='completed', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='vaccination_records')
    disease = db.relationship('Disease', backref='vaccination_records')
    administered_by = db.relationship('User', backref='vaccination_records')

    def __repr__(self):
        return f'<VaccinationRecord id={self.id} cow_id={self.cow_id} vaccine={self.vaccine_name}>'
