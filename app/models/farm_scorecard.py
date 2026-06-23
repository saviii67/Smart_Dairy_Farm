from datetime import datetime

from ..extensions import db


class FarmScorecard(db.Model):
    """Stores calculated farm scorecard metrics (health, productivity, efficiency, sustainability)."""

    __tablename__ = 'farm_scorecards'

    id = db.Column(db.Integer, primary_key=True)
    farm_id = db.Column(db.Integer, nullable=True, index=True)
    herd_id = db.Column(db.Integer, nullable=True, index=True)
    scorecard_period = db.Column(db.String(50), nullable=False)
    period_start = db.Column(db.Date, nullable=False)
    period_end = db.Column(db.Date, nullable=False)
    health_score = db.Column(db.Float, nullable=True)
    productivity_score = db.Column(db.Float, nullable=True)
    reproductive_efficiency_score = db.Column(db.Float, nullable=True)
    sustainability_score = db.Column(db.Float, nullable=True)
    overall_score = db.Column(db.Float, nullable=True)
    health_details = db.Column(db.JSON, nullable=True)
    productivity_details = db.Column(db.JSON, nullable=True)
    efficiency_details = db.Column(db.JSON, nullable=True)
    sustainability_details = db.Column(db.JSON, nullable=True)
    recommendations = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<FarmScorecard id={self.id} period={self.scorecard_period} overall={self.overall_score}>'
