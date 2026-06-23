from datetime import datetime

from ..extensions import db


class ProductionRecord(db.Model):
    """Aggregated production data for an animal per day or shift."""

    __tablename__ = 'production_records'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    record_date = db.Column(db.Date, nullable=False, index=True)

    morning_yield_liters = db.Column(db.Float, nullable=True)
    evening_yield_liters = db.Column(db.Float, nullable=True)
    total_daily_yield_liters = db.Column(db.Float, nullable=True)

    avg_fat_percentage = db.Column(db.Float, nullable=True)
    avg_protein_percentage = db.Column(db.Float, nullable=True)
    avg_lactose_percentage = db.Column(db.Float, nullable=True)
    avg_snf_percentage = db.Column(db.Float, nullable=True)
    avg_density = db.Column(db.Float, nullable=True)

    quality_status = db.Column(db.String(50), default='normal', nullable=False)
    reconciliation_status = db.Column(db.String(50), default='pending', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='production_records')

    def __repr__(self):
        return (
            f'<ProductionRecord id={self.id} cow_id={self.cow_id} '
            f'record_date={self.record_date} total_yield={self.total_daily_yield_liters}L>')
