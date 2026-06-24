from datetime import datetime

from ..extensions import db


class ProfitabilityRecord(db.Model):
    """Stores profitability summaries across animals, breeds, sheds, and farms."""

    __tablename__ = 'profitability_records'

    id = db.Column(db.Integer, primary_key=True)
    entity_type = db.Column(db.String(100), nullable=False)
    entity_id = db.Column(db.Integer, nullable=True)
    period_start = db.Column(db.Date, nullable=False)
    period_end = db.Column(db.Date, nullable=False)
    revenue = db.Column(db.Float, nullable=False, default=0.0)
    expenses = db.Column(db.Float, nullable=False, default=0.0)
    profit = db.Column(db.Float, nullable=False, default=0.0)
    meta_data = db.Column(db.JSON, nullable=True)
    calculated_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<ProfitabilityRecord id={self.id} entity={self.entity_type}:{self.entity_id} profit={self.profit}>'
