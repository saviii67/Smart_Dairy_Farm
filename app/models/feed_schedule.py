from datetime import datetime

from ..extensions import db


class FeedSchedule(db.Model):
    """Feed schedule for individual animals."""

    __tablename__ = 'feed_schedules'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    feed_id = db.Column(db.Integer, db.ForeignKey('feeds.id'), nullable=False, index=True)
    ration_formulation_id = db.Column(db.Integer, db.ForeignKey('ration_formulations.id'), nullable=True)

    scheduled_date = db.Column(db.Date, nullable=False, index=True)
    scheduled_time = db.Column(db.Time, nullable=True)

    quantity_kg = db.Column(db.Float, nullable=False)
    served_quantity_kg = db.Column(db.Float, nullable=True)

    status = db.Column(db.String(50), default='scheduled', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='feed_schedules')
    feed = db.relationship('Feed', backref='schedules')
    ration_formulation = db.relationship('RationFormulation', backref='schedules')

    def __repr__(self):
        return (
            f'<FeedSchedule id={self.id} cow_id={self.cow_id} '
            f'feed_id={self.feed_id} scheduled_date={self.scheduled_date}>')
