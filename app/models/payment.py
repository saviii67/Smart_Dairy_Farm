from datetime import datetime

from ..extensions import db


class Payment(db.Model):
    """Records payments made against invoices and bills."""

    __tablename__ = 'payments'

    id = db.Column(db.Integer, primary_key=True)
    invoice_id = db.Column(db.Integer, db.ForeignKey('invoices.id'), nullable=False, index=True)
    payment_date = db.Column(db.Date, nullable=False)
    amount = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), default='USD', nullable=False)
    payment_method = db.Column(db.String(100), nullable=True)
    payment_reference = db.Column(db.String(200), nullable=True)
    status = db.Column(db.String(50), default='completed', nullable=False)
    meta_data = db.Column(db.JSON, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    invoice = db.relationship('Invoice', backref='payments')
    created_by = db.relationship('User', backref='payments')

    def __repr__(self):
        return f'<Payment id={self.id} invoice_id={self.invoice_id} amount={self.amount}>'
