from datetime import datetime

from ..extensions import db


class MilkQuality(db.Model):
    """Milk quality parameters recorded for a milking session."""

    __tablename__ = 'milk_quality'

    id = db.Column(db.Integer, primary_key=True)
    milking_session_id = db.Column(db.Integer, db.ForeignKey('milking_sessions.id'), nullable=False, index=True)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=True)
    processed_telemetry_id = db.Column(db.Integer, db.ForeignKey('processed_telemetry.id'), nullable=True)

    recorded_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    fat_percentage = db.Column(db.Float, nullable=True)
    protein_percentage = db.Column(db.Float, nullable=True)
    lactose_percentage = db.Column(db.Float, nullable=True)
    snf_percentage = db.Column(db.Float, nullable=True)
    density = db.Column(db.Float, nullable=True)

    quality_status = db.Column(db.String(50), default='normal', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    device = db.relationship('Device', backref='milk_quality_records')
    processed_telemetry = db.relationship('ProcessedTelemetry', backref='milk_quality_records')

    def __repr__(self):
        return (
            f'<MilkQuality id={self.id} milking_session_id={self.milking_session_id} '
            f'fat={self.fat_percentage}% protein={self.protein_percentage}%>')
