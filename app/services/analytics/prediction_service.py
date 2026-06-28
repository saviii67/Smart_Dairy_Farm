from datetime import datetime, timedelta

from ...extensions import db
from ...models.prediction_score import PredictionScore
from ...models.cow import Cow
from ...models.health_event import HealthEvent
from ...models.vaccination_record import VaccinationRecord
from ...models.milking_session import MilkingSession
from ...models.feed_consumption import FeedConsumption


class PredictionService:
    """Service for AI prediction foundations (scoring, not actual ML models)."""

    
    @staticmethod
    def score_disease_risk(cow_id: int):
        cow = Cow.query.get(cow_id)

        if not cow or not cow.active:
            return {
                "score": 0,
                "risk_level": "unknown"
            }

        cutoff = datetime.utcnow() - timedelta(days=30)

        events = (
            HealthEvent.query
            .filter(
                HealthEvent.cow_id == cow_id,
                HealthEvent.reported_at >= cutoff
            )
            .all()
        )

        score = 10

        score += len(events) * 15

        score += sum(
            20 for e in events
            if e.severity == "critical"
        )

        score += sum(
            10 for e in events
            if e.severity == "high"
        )

        score = min(score, 100)

        if score >= 70:
            level = "high"
        elif score >= 40:
            level = "medium"
        else:
            level = "low"

        return {
            "score": score,
            "risk_level": level,
            "event_count": len(events)
        }
    @staticmethod
    def score_mastitis_risk(cow_id: int):
        cow = Cow.query.get(cow_id)

        if not cow or not cow.active:
            return {
                "score": 0,
                "risk_level": "unknown"
            }

        cutoff = datetime.utcnow() - timedelta(days=14)

        events = (
            HealthEvent.query
            .filter(
                HealthEvent.cow_id == cow_id,
                HealthEvent.reported_at >= cutoff
            )
            .all()
        )

        mastitis_events = sum(
            1
            for e in events
            if e.diagnosis
            and "mastitis" in e.diagnosis.lower()
        )

        score = 20 + mastitis_events * 30
        score = min(score, 100)

        if score >= 70:
            level = "high"
        elif score >= 40:
            level = "medium"
        else:
            level = "low"

        return {
            "score": score,
            "risk_level": level,
            "recent_mastitis_events": mastitis_events
        }
    @classmethod
    def create_prediction_score(cls, cow_id: int, prediction_type: str, score: float, confidence: float | None = None, risk_level: str | None = None, reasoning: str | None = None, predicted_date: datetime | None = None, model_version: str = 'v1'):
        """Create and store a prediction score."""
        pred_score = PredictionScore(
            cow_id=cow_id,
            prediction_type=prediction_type,
            score=score,
            confidence=confidence,
            risk_level=risk_level,
            reasoning=reasoning,
            predicted_date=predicted_date,
            model_version=model_version,
        )
        db.session.add(pred_score)
        db.session.commit()
        return pred_score

    @classmethod
    def get_latest_predictions(cls, cow_id: int, prediction_type: str | None = None):
        """Get latest predictions for a cow."""
        query = PredictionScore.query.filter_by(cow_id=cow_id)
        if prediction_type:
            query = query.filter_by(prediction_type=prediction_type)

        return query.order_by(PredictionScore.generated_at.desc()).all()
