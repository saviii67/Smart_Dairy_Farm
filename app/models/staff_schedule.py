from datetime import datetime

from ..extensions import db


class StaffSchedule(db.Model):
    """Staff roster and shift assignments."""

    __tablename__ = 'staff_schedules'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=True, index=True)
    schedule_date = db.Column(db.Date, nullable=False, index=True)
    shift_name = db.Column(db.String(100), nullable=False)
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)
    status = db.Column(db.String(50), default='scheduled', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    user = db.relationship('User', backref='staff_schedules')
    role = db.relationship('Role', backref='staff_schedules')

    def __repr__(self):
        return (
            f'<StaffSchedule id={self.id} user_id={self.user_id} '
            f'schedule_date={self.schedule_date} shift_name={self.shift_name}>'
        )
