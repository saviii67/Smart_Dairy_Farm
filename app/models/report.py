from datetime import datetime

from ..extensions import db


class Report(db.Model):
    """Stores generated report metadata, results, and status."""

    __tablename__ = 'reports'

    id = db.Column(db.Integer, primary_key=True)
    report_type = db.Column(db.String(100), nullable=False, index=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(50), default='pending', nullable=False)
    report_period = db.Column(db.String(100), nullable=True)
    period_start = db.Column(db.Date, nullable=True)
    period_end = db.Column(db.Date, nullable=True)
    parameters = db.Column(db.JSON, nullable=True)
    summary_data = db.Column(db.JSON, nullable=True)
    detailed_data = db.Column(db.JSON, nullable=True)
    template_id = db.Column(db.Integer, db.ForeignKey('report_templates.id'), nullable=True, index=True)
    generated_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    generated_at = db.Column(db.DateTime, nullable=True)
    completed_at = db.Column(db.DateTime, nullable=True)
    error_message = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    generated_by = db.relationship('User', backref='reports')
    template = db.relationship('ReportTemplate', backref='reports')

    def __repr__(self):
        return f'<Report id={self.id} type={self.report_type} status={self.status}>'
