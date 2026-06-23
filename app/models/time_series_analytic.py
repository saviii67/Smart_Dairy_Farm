from datetime import datetime

from ..extensions import db


class TimeSeriesAnalytic(db.Model):
    """Stores time-series analytics data points for trends."""

    __tablename__ = 'time_series_analytics'

    id = db.Column(db.Integer, primary_key=True)
    analytic_type = db.Column(db.String(100), nullable=False, index=True)
    analytic_name = db.Column(db.String(200), nullable=False)
    timestamp = db.Column(db.DateTime, nullable=False, index=True)
    value = db.Column(db.Float, nullable=False)
    farm_id = db.Column(db.Integer, nullable=True, index=True)
    herd_id = db.Column(db.Integer, nullable=True, index=True)
    cow_id = db.Column(db.Integer, nullable=True, index=True)
    aggregation_period = db.Column(db.String(50), nullable=True)
    aggregation_method = db.Column(db.String(50), nullable=True)
    additional_data = db.Column(db.JSON, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<TimeSeriesAnalytic id={self.id} type={self.analytic_type} value={self.value} at={self.timestamp}>'
