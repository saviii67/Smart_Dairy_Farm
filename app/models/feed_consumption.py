from datetime import datetime

from ..extensions import db


class FeedConsumption(db.Model):
    """Actual feed consumption records for individual animals."""

    __tablename__ = 'feed_consumption'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    feed_id = db.Column(db.Integer, db.ForeignKey('feeds.id'), nullable=False, index=True)
    feed_schedule_id = db.Column(db.Integer, db.ForeignKey('feed_schedules.id'), nullable=True)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=True)

    consumption_date = db.Column(db.Date, nullable=False, index=True)
    consumption_time = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    quantity_offered_kg = db.Column(db.Float, nullable=False)
    quantity_consumed_kg = db.Column(db.Float, nullable=True)
    quantity_refused_kg = db.Column(db.Float, nullable=True)

    consumption_percentage = db.Column(db.Float, nullable=True)
    source = db.Column(db.String(50), default='manual', nullable=False)
    status = db.Column(db.String(50), default='recorded', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='feed_consumption')
    feed = db.relationship('Feed', backref='consumption_records')
    feed_schedule = db.relationship('FeedSchedule', backref='consumptions')
    device = db.relationship('Device', backref='feed_consumption_records')

    def __repr__(self):
        return (
            f'<FeedConsumption id={self.id} cow_id={self.cow_id} '
            f'feed_id={self.feed_id} consumption_date={self.consumption_date}>')
