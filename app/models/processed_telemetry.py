from datetime import datetime

from ..extensions import db


class ProcessedTelemetry(db.Model):
    """Normalized and aggregated telemetry records for time-series processing."""

    __tablename__ = 'processed_telemetry'

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.String(100), nullable=False, index=True)
    device_instance_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=True)
    herd_asset_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=True)
    raw_sensor_data_id = db.Column(db.Integer, db.ForeignKey('sensor_data.id'), nullable=True)

    data_type = db.Column(db.String(100), nullable=False, index=True)
    recorded_at = db.Column(db.DateTime, nullable=False, index=True)
    processed_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    raw_value = db.Column(db.String(255), nullable=False)
    raw_unit = db.Column(db.String(50), nullable=True)
    normalized_value = db.Column(db.Float, nullable=True)
    normalized_unit = db.Column(db.String(50), nullable=True)

    status = db.Column(db.String(50), default='normalized', nullable=False)
    retention_status = db.Column(db.String(50), default='active', nullable=False)
    archived_at = db.Column(db.DateTime, nullable=True)
    notes = db.Column(db.String(255), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    device = db.relationship('Device', backref='processed_telemetry')
    herd_asset = db.relationship('Cow', backref='processed_telemetry')
    raw_sensor_data = db.relationship('SensorData', backref=db.backref('processed_telemetry', uselist=False))

    def __repr__(self):
        return (
            f'<ProcessedTelemetry id={self.id} device_id={self.device_id} '
            f'data_type={self.data_type} recorded_at={self.recorded_at}>')
