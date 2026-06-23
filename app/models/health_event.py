from datetime import datetime

from ..extensions import db


class HealthEvent(db.Model):
    """Health events capturing symptoms, diagnosis, and veterinary review."""

    __tablename__ = 'health_events'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    disease_id = db.Column(db.Integer, db.ForeignKey('diseases.id'), nullable=True, index=True)
    reported_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    occurred_at = db.Column(db.DateTime, nullable=True)
    symptoms = db.Column(db.Text, nullable=True)
    diagnosis = db.Column(db.Text, nullable=True)
    diagnosed_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    diagnosis_confirmed = db.Column(db.Boolean, default=False, nullable=False)

    status = db.Column(db.String(50), default='open', nullable=False)
    severity = db.Column(db.String(50), nullable=True)
    source = db.Column(db.String(50), default='clinical', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='health_events')
    disease = db.relationship('Disease', backref='health_events')
    diagnosed_by = db.relationship('User', backref='diagnosed_health_events')

    def __repr__(self):
        return f'<HealthEvent id={self.id} cow_id={self.cow_id} status={self.status}>'
