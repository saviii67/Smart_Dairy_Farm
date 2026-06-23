from datetime import datetime

from ..extensions import db


class VeterinaryVisit(db.Model):
    """Veterinary visits and clinical notes for individual animals."""

    __tablename__ = 'veterinary_visits'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    veterinarian_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    visit_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    visit_purpose = db.Column(db.String(255), nullable=True)
    findings = db.Column(db.Text, nullable=True)
    recommendations = db.Column(db.Text, nullable=True)
    follow_up_date = db.Column(db.Date, nullable=True)
    visit_type = db.Column(db.String(50), default='routine', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='veterinary_visits')
    veterinarian = db.relationship('User', backref='veterinary_visits')

    def __repr__(self):
        return f'<VeterinaryVisit id={self.id} cow_id={self.cow_id} visit_date={self.visit_date}>'
