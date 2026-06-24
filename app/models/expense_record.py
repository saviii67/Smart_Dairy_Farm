from datetime import datetime

from ..extensions import db


class ExpenseRecord(db.Model):
    """Tracks farm expenses by category and linked costs."""

    __tablename__ = 'expense_records'

    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), default='USD', nullable=False)
    incurred_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    vendor = db.Column(db.String(200), nullable=True)
    description = db.Column(db.Text, nullable=True)
    related_entity_type = db.Column(db.String(100), nullable=True)
    related_entity_id = db.Column(db.Integer, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    status = db.Column(db.String(50), default='recorded', nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', backref='expense_records')

    def __repr__(self):
        return f'<ExpenseRecord id={self.id} category={self.category} amount={self.amount}>'
