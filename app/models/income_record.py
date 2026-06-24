from datetime import datetime

from ..extensions import db


class IncomeRecord(db.Model):
    """Records farm income lines from sales and other revenue sources."""

    __tablename__ = 'income_records'

    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), default='USD', nullable=False)
    received_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    description = db.Column(db.Text, nullable=True)
    related_entity_type = db.Column(db.String(100), nullable=True)
    related_entity_id = db.Column(db.Integer, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', backref='income_records')

    def __repr__(self):
        return f'<IncomeRecord id={self.id} source={self.source} amount={self.amount}>'
