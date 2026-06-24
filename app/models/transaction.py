from datetime import datetime

from ..extensions import db


class Transaction(db.Model):
    """General ledger transaction records supporting cash flow and accounting entries."""

    __tablename__ = 'transactions'

    id = db.Column(db.Integer, primary_key=True)
    transaction_type = db.Column(db.String(100), nullable=False)
    related_model = db.Column(db.String(100), nullable=True)
    related_id = db.Column(db.Integer, nullable=True)
    amount = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), default='USD', nullable=False)
    transaction_date = db.Column(db.Date, nullable=False)
    debit_credit = db.Column(db.String(10), nullable=False)
    description = db.Column(db.Text, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', backref='transactions')

    def __repr__(self):
        return f'<Transaction id={self.id} type={self.transaction_type} amount={self.amount}>'
