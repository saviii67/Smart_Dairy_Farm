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
    def score_heat_detection(cow_id: int) -> dict:
        """
        Score likelihood of heat (estrus) based on heuristics.
        Returns score 0-100 and risk level.
        """
        cow = Cow.query.get(cow_id)
        if not cow or not cow.active:
            return {'score': 0.0, 'risk_level': 'unknown', 'reason': 'Cow not found or inactive'}

        days_since_last_calving = (datetime.utcnow().date() - cow.last_calving_date.date()).days if cow.last_calving_date else None
        if not days_since_last_calving or days_since_last_calving < 40:
            return {'score': 0.0, 'risk_level': 'low', 'reason': 'Too soon after calving'}

        if days_since_last_calving > 120:
            return {'score': 85.0, 'risk_level': 'high', 'reason': 'Extended period without cycling detected'}

        expected_cycle_days = 21
        days_in_cycle = days_since_last_calving % expected_cycle_days
        if 16 <= days_in_cycle <= 18:
            return {'score': 75.0, 'risk_level': 'high', 'reason': 'Expected heat window'}
        elif 14 <= days_in_cycle <= 20:
            return {'score': 60.0, 'risk_level': 'medium', 'reason': 'Approaching expected heat window'}

        return {'score': 30.0, 'risk_level': 'low', 'reason': 'No indicators of imminent heat'}

    @staticmethod
    def score_disease_risk(cow_id: int) -> dict:
        """
        Score disease risk based on recent health events and trends.
        Returns score 0-100 and risk level.
        """
        cow = Cow.query.get(cow_id)
        if not cow or not cow.active:
            return {'score': 0.0, 'risk_level': 'unknown', 'reason': 'Cow not found or inactive'}

        cutoff_date = datetime.utcnow() - timedelta(days=30)
        recent_events = HealthEvent.query.filter(
            HealthEvent.cow_id == cow_id,
            HealthEvent.event_date >= cutoff_date,
        ).all()

        risk_score = 10.0
        if len(recent_events) >= 3:
            risk_score += 40.0
        elif len(recent_events) >= 2:
            risk_score += 25.0
        elif len(recent_events) >= 1:
            risk_score += 15.0

        critical_events = sum(1 for e in recent_events if e.severity == 'critical')
        high_events = sum(1 for e in recent_events if e.severity == 'high')
        risk_score += critical_events * 20
        risk_score += high_events * 10

        risk_score = min(risk_score, 100.0)

        if risk_score >= 70:
            risk_level = 'high'
        elif risk_score >= 40:
            risk_level = 'medium'
        else:
            risk_level = 'low'

        return {'score': risk_score, 'risk_level': risk_level, 'event_count': len(recent_events)}

    @staticmethod
    def score_mastitis_risk(cow_id: int) -> dict:
        """
        Score mastitis risk based on milking indicators and health trends.
        Returns score 0-100 and risk level.
        """
        cow = Cow.query.get(cow_id)
        if not cow or not cow.active:
            return {'score': 0.0, 'risk_level': 'unknown', 'reason': 'Cow not found or inactive'}

        cutoff_date = datetime.utcnow() - timedelta(days=14)
        recent_mastitis = HealthEvent.query.filter(
            HealthEvent.cow_id == cow_id,
            HealthEvent.event_date >= cutoff_date,
            HealthEvent.disease_type == 'mastitis',
        ).count()

        risk_score = 15.0
        if recent_mastitis > 0:
            risk_score += 50.0

        recent_milking = MilkingSession.query.filter(
            MilkingSession.cow_id == cow_id,
            MilkingSession.session_date >= cutoff_date,
        ).all()

        irregular_milk = sum(1 for m in recent_milking if m.milk_quality and m.milk_quality.somatic_cell_count and m.milk_quality.somatic_cell_count > 500000)
        if irregular_milk >= 2:
            risk_score += 30.0
        elif irregular_milk >= 1:
            risk_score += 15.0

        risk_score = min(risk_score, 100.0)

        if risk_score >= 70:
            risk_level = 'high'
        elif risk_score >= 40:
            risk_level = 'medium'
        else:
            risk_level = 'low'

        return {'score': risk_score, 'risk_level': risk_level, 'recent_mastitis_events': recent_mastitis}

    @staticmethod
    def score_calving_prediction(cow_id: int) -> dict:
        """
        Score likelihood of impending calving based on pregnancy and dates.
        Returns estimated calving date and confidence.
        """
        cow = Cow.query.get(cow_id)
        if not cow or not cow.active:
            return {'score': 0.0, 'risk_level': 'unknown', 'predicted_date': None}

        if not cow.is_pregnant or not cow.expected_calving_date:
            return {'score': 0.0, 'risk_level': 'low', 'predicted_date': None, 'reason': 'Not pregnant'}

        days_to_calving = (cow.expected_calving_date.date() - datetime.utcnow().date()).days
        if days_to_calving < 0:
            return {'score': 0.0, 'risk_level': 'overdue', 'predicted_date': cow.expected_calving_date, 'reason': 'Overdue'}

        if days_to_calving <= 7:
            return {'score': 95.0, 'risk_level': 'imminent', 'predicted_date': cow.expected_calving_date, 'days_remaining': days_to_calving}
        elif days_to_calving <= 14:
            return {'score': 80.0, 'risk_level': 'soon', 'predicted_date': cow.expected_calving_date, 'days_remaining': days_to_calving}
        else:
            return {'score': 60.0, 'risk_level': 'expected', 'predicted_date': cow.expected_calving_date, 'days_remaining': days_to_calving}

    @staticmethod
    def score_feed_optimization(cow_id: int) -> dict:
        """
        Score feed optimization opportunities based on consumption and production.
        Returns recommendations.
        """
        cow = Cow.query.get(cow_id)
        if not cow or not cow.active:
            return {'score': 0.0, 'recommendations': []}

        cutoff_date = datetime.utcnow() - timedelta(days=7)
        recent_consumption = FeedConsumption.query.filter(
            FeedConsumption.cow_id == cow_id,
            FeedConsumption.consumption_date >= cutoff_date,
        ).all()

        recent_milk = MilkingSession.query.filter(
            MilkingSession.cow_id == cow_id,
            MilkingSession.session_date >= cutoff_date,
        ).all()

        total_feed_kg = sum(c.quantity_kg for c in recent_consumption if c.quantity_kg)
        total_milk_liters = sum(m.total_milk_liters for m in recent_milk if m.total_milk_liters)

        recommendations = []
        if total_feed_kg > 0 and total_milk_liters > 0:
            feed_efficiency = total_milk_liters / total_feed_kg
            if feed_efficiency < 1.0:
                recommendations.append('Increase feed quality or optimize ration composition')
            if feed_efficiency > 2.5:
                recommendations.append('Feed consumption is optimal relative to milk production')

        return {'score': min(len(recommendations) * 25, 100), 'recommendations': recommendations}

    @staticmethod
    def score_production_forecast(cow_id: int, forecast_days: int = 30) -> dict:
        """
        Score expected milk production for the next N days.
        Returns forecasted total and daily average.
        """
        cow = Cow.query.get(cow_id)
        if not cow or not cow.active:
            return {'forecasted_milk_liters': 0.0, 'daily_average': 0.0, 'confidence': 'low'}

        cutoff_date = datetime.utcnow() - timedelta(days=30)
        recent_milking = MilkingSession.query.filter(
            MilkingSession.cow_id == cow_id,
            MilkingSession.session_date >= cutoff_date,
        ).all()

        if not recent_milking:
            return {'forecasted_milk_liters': 0.0, 'daily_average': 0.0, 'confidence': 'low', 'reason': 'No recent data'}

        avg_daily_milk = sum(m.total_milk_liters for m in recent_milking if m.total_milk_liters) / 30
        forecasted_total = avg_daily_milk * forecast_days

        return {
            'forecasted_milk_liters': forecasted_total,
            'daily_average': avg_daily_milk,
            'confidence': 'medium' if len(recent_milking) >= 20 else 'low',
            'forecast_days': forecast_days,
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
