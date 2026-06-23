from datetime import datetime

from ..extensions import db


class Attendance(db.Model):
    """Attendance and leave records for staff."""

    __tablename__ = 'attendance'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    attendance_date = db.Column(db.Date, nullable=False, index=True)
    check_in_at = db.Column(db.DateTime, nullable=True)
    check_out_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), default='present', nullable=False)
    leave_type = db.Column(db.String(100), nullable=True)
    leave_reason = db.Column(db.Text, nullable=True)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    user = db.relationship('User', backref='attendance_records')

    def __repr__(self):
        return f'<Attendance id={self.id} user_id={self.user_id} attendance_date={self.attendance_date}>'
