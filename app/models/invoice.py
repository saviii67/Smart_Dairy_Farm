from datetime import datetime

from ..extensions import db


class Invoice(db.Model):
    """Represents customer invoices and supplier bills."""

    __tablename__ = 'invoices'

    id = db.Column(db.Integer, primary_key=True)
    invoice_number = db.Column(db.String(100), nullable=False, unique=True, index=True)
    invoice_type = db.Column(db.String(50), nullable=False)
    party_name = db.Column(db.String(200), nullable=True)
    party_contact = db.Column(db.String(255), nullable=True)
    invoice_date = db.Column(db.Date, nullable=False)
    due_date = db.Column(db.Date, nullable=True)
    total_amount = db.Column(db.Float, nullable=False)
    balance_due = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), default='USD', nullable=False)
    status = db.Column(db.String(50), default='pending', nullable=False)
    notes = db.Column(db.Text, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', backref='invoices')

    def __repr__(self):
        return f'<Invoice id={self.id} number={self.invoice_number} status={self.status}>'
