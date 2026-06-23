from datetime import datetime

from ..extensions import db


class PredictionScore(db.Model):
    """Stores prediction scores for ML-based event predictions."""

    __tablename__ = 'prediction_scores'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)
    prediction_type = db.Column(db.String(100), nullable=False, index=True)
    score = db.Column(db.Float, nullable=False)
    confidence = db.Column(db.Float, nullable=True)
    risk_level = db.Column(db.String(50), nullable=True)
    reasoning = db.Column(db.Text, nullable=True)
    predicted_date = db.Column(db.Date, nullable=True)
    generated_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    model_version = db.Column(db.String(50), nullable=True)
    actioned = db.Column(db.Boolean, default=False, nullable=False)
    action_notes = db.Column(db.Text, nullable=True)

    cow = db.relationship('Cow', backref='prediction_scores')

    def __repr__(self):
        return f'<PredictionScore id={self.id} cow_id={self.cow_id} type={self.prediction_type} score={self.score}>'
