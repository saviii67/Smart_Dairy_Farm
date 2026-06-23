from datetime import datetime

from ..extensions import db


class AnalyticsReport(db.Model):
    """Stores pre-calculated analytics reports and snapshots."""

    __tablename__ = 'analytics_reports'

    id = db.Column(db.Integer, primary_key=True)
    report_type = db.Column(db.String(100), nullable=False, index=True)
    report_name = db.Column(db.String(200), nullable=False)
    report_period = db.Column(db.String(50), nullable=False)
    period_start = db.Column(db.Date, nullable=False)
    period_end = db.Column(db.Date, nullable=False)
    farm_id = db.Column(db.Integer, nullable=True, index=True)
    herd_id = db.Column(db.Integer, nullable=True, index=True)
    summary_data = db.Column(db.JSON, nullable=True)
    detailed_data = db.Column(db.JSON, nullable=True)
    chart_data = db.Column(db.JSON, nullable=True)
    kpi_summary = db.Column(db.JSON, nullable=True)
    key_findings = db.Column(db.Text, nullable=True)
    recommendations = db.Column(db.Text, nullable=True)
    generated_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    cached_until = db.Column(db.DateTime, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    generated_by = db.relationship('User', backref='analytics_reports')

    def __repr__(self):
        return f'<AnalyticsReport id={self.id} type={self.report_type} period={self.report_period}>'
