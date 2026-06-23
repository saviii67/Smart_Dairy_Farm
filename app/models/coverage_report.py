from datetime import datetime

from ..extensions import db


class CoverageReport(db.Model):
    """Stores code coverage snapshots and basic metrics."""

    __tablename__ = 'coverage_reports'

    id = db.Column(db.Integer, primary_key=True)
    run_id = db.Column(db.Integer, db.ForeignKey('test_runs.id'), nullable=True, index=True)
    total_lines = db.Column(db.Integer, nullable=True)
    covered_lines = db.Column(db.Integer, nullable=True)
    coverage_percent = db.Column(db.Float, nullable=True)
    report_json = db.Column(db.JSON, nullable=True)
    generated_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<CoverageReport id={self.id} coverage={self.coverage_percent}>'
