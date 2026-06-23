from datetime import datetime
from ..extensions import db


class SensorData(db.Model):
    """Raw ingestion records from sensors and wearables."""

    __tablename__ = 'sensor_data'

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.String(100), nullable=False, index=True)
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    data_type = db.Column(db.String(100), nullable=False)
    value = db.Column(db.String(255), nullable=False)
    unit = db.Column(db.String(50), nullable=True)
    herd_asset_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=True)

    herd_asset = db.relationship('Cow', backref='sensor_data')
