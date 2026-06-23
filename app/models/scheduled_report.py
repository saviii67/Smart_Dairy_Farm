from datetime import datetime

from ..extensions import db


class ScheduledReport(db.Model):
    """Tracks scheduled report jobs and history for automatic generation."""

    __tablename__ = 'scheduled_reports'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    template_id = db.Column(db.Integer, db.ForeignKey('report_templates.id'), nullable=True, index=True)
    schedule_frequency = db.Column(db.String(50), nullable=False, default='daily')
    schedule_settings = db.Column(db.JSON, nullable=True)
    next_run_at = db.Column(db.DateTime, nullable=True)
    last_run_at = db.Column(db.DateTime, nullable=True)
    active = db.Column(db.Boolean, default=True, nullable=False)
    recipient_emails = db.Column(db.JSON, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    last_run_status = db.Column(db.String(50), nullable=True)
    last_run_message = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    template = db.relationship('ReportTemplate', backref='scheduled_reports')
    created_by = db.relationship('User', backref='scheduled_reports')

    def __repr__(self):
        return f'<ScheduledReport id={self.id} name={self.name} frequency={self.schedule_frequency}>'
