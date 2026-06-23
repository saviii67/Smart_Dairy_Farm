from datetime import datetime

from ..extensions import db


class TestSuite(db.Model):
    """Represents a logical collection of test cases (unit/integration/e2e)."""

    __tablename__ = 'test_suites'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    suite_type = db.Column(db.String(50), nullable=False, default='unit')
    tags = db.Column(db.JSON, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<TestSuite name={self.name} type={self.suite_type}>'
