from datetime import datetime

from ..extensions import db


class AnalyticsMetric(db.Model):
    """Stores calculated dashboard KPIs and metrics snapshots."""

    __tablename__ = 'analytics_metrics'

    id = db.Column(db.Integer, primary_key=True)
    metric_type = db.Column(db.String(100), nullable=False, index=True)
    metric_name = db.Column(db.String(200), nullable=False)
    metric_value = db.Column(db.Float, nullable=False)
    period_start = db.Column(db.DateTime, nullable=False)
    period_end = db.Column(db.DateTime, nullable=False)
    farm_id = db.Column(db.Integer, nullable=True, index=True)
    herd_id = db.Column(db.Integer, nullable=True, index=True)
    cow_id = db.Column(db.Integer, nullable=True, index=True)
    additional_data = db.Column(db.JSON, nullable=True)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<AnalyticsMetric id={self.id} type={self.metric_type} name={self.metric_name} value={self.metric_value}>'
