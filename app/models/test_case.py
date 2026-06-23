from datetime import datetime

from ..extensions import db


class TestCase(db.Model):
    """Single test case metadata and expected behaviour."""

    __tablename__ = 'test_cases'

    id = db.Column(db.Integer, primary_key=True)
    suite_id = db.Column(db.Integer, db.ForeignKey('test_suites.id'), nullable=False, index=True)
    name = db.Column(db.String(300), nullable=False)
    description = db.Column(db.Text, nullable=True)
    case_type = db.Column(db.String(50), nullable=False, default='unit')
    labels = db.Column(db.JSON, nullable=True)
    priority = db.Column(db.String(50), nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<TestCase name={self.name} suite={self.suite_id}>'
