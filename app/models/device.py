from ..extensions import db


class Device(db.Model):
    """Represents a sensor or wearable device attached to a herd asset."""

    __tablename__ = 'devices'

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.String(100), unique=True, nullable=False, index=True)
    device_type = db.Column(db.String(100), nullable=False)
    manufacturer = db.Column(db.String(100), nullable=True)
    model = db.Column(db.String(100), nullable=True)
    installed_at = db.Column(db.DateTime, nullable=True)
    last_seen_at = db.Column(db.DateTime, nullable=True)
    herd_asset_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=True)

    herd_asset = db.relationship('Cow', backref='devices')
