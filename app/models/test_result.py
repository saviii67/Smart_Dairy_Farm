from datetime import datetime

from ..extensions import db


class TestResult(db.Model):
    """Result for individual test case executions within a TestRun."""

    __tablename__ = 'test_results'

    id = db.Column(db.Integer, primary_key=True)
    run_id = db.Column(db.Integer, db.ForeignKey('test_runs.id'), nullable=False, index=True)
    case_id = db.Column(db.Integer, db.ForeignKey('test_cases.id'), nullable=False, index=True)
    outcome = db.Column(db.String(50), nullable=False)  # passed|failed|skipped
    error_message = db.Column(db.Text, nullable=True)
    traceback = db.Column(db.Text, nullable=True)
    started_at = db.Column(db.DateTime, nullable=True)
    completed_at = db.Column(db.DateTime, nullable=True)
    duration_seconds = db.Column(db.Float, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<TestResult run={self.run_id} case={self.case_id} outcome={self.outcome}>'
