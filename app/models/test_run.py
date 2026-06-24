from datetime import datetime

from ..extensions import db


class TestRun(db.Model):
    """Represents an execution run of a test suite or collection of cases."""

    __tablename__ = 'test_runs'

    id = db.Column(db.Integer, primary_key=True)
    suite_id = db.Column(db.Integer, db.ForeignKey('test_suites.id'), nullable=True, index=True)
    initiated_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    started_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), nullable=False, default='running')
    total_cases = db.Column(db.Integer, nullable=True)
    passed = db.Column(db.Integer, nullable=True)
    failed = db.Column(db.Integer, nullable=True)
    duration_seconds = db.Column(db.Float, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<TestRun id={self.id} suite={self.suite_id} status={self.status}>'
