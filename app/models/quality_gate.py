from datetime import datetime

from ..extensions import db


class QualityGate(db.Model):
    """Defines quality gate rules and thresholds for CI enforcement."""

    __tablename__ = 'quality_gates'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    min_coverage = db.Column(db.Float, nullable=True)
    require_tests_passed = db.Column(db.Boolean, default=True, nullable=False)
    require_lint = db.Column(db.Boolean, default=False, nullable=False)
    require_static_analysis = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<QualityGate name={self.name} min_coverage={self.min_coverage}>'
