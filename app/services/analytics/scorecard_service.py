from datetime import datetime, timedelta

from ...extensions import db
from ...models.farm_scorecard import FarmScorecard
from ...models.cow import Cow
from ...models.health_event import HealthEvent
from ...models.milking_session import MilkingSession
from ...models.feed_consumption import FeedConsumption
from ...models.vaccination_record import VaccinationRecord


class ScorecardService:
    """Service for calculating farm scorecards (health, productivity, efficiency, sustainability)."""

    @staticmethod
    def calculate_health_score(herd_id: int | None = None, period_days: int = 30) -> float:
        """
        Calculate health score (0-100) based on disease events and vaccinations.
        Higher score = healthier herd.
        """
        cutoff_date = datetime.utcnow() - timedelta(days=period_days)
        base_score = 100.0

        query = HealthEvent.query.filter(HealthEvent.event_date >= cutoff_date)
        if herd_id:
            query = query.filter(HealthEvent.herd_id == herd_id)

        health_events = query.all()
        critical_events = sum(1 for e in health_events if e.severity == 'critical')
        high_events = sum(1 for e in health_events if e.severity == 'high')

        base_score -= critical_events * 15
        base_score -= high_events * 8
        base_score -= len(health_events) * 2

        base_score = max(0, min(base_score, 100.0))
        return base_score

    @staticmethod
    def calculate_productivity_score(herd_id: int | None = None, period_days: int = 30) -> float:
        """
        Calculate productivity score (0-100) based on milk production.
        Higher score = higher milk yield.
        """
        cutoff_date = datetime.utcnow() - timedelta(days=period_days)
        query = MilkingSession.query.filter(MilkingSession.session_date >= cutoff_date)
        if herd_id:
            query = query.filter(MilkingSession.herd_id == herd_id)

        sessions = query.all()
        if not sessions:
            return 50.0

        total_milk = sum(s.total_milk_liters for s in sessions if s.total_milk_liters)
        avg_milk_per_session = total_milk / len(sessions) if sessions else 0.0

        expected_avg = 15.0
        if avg_milk_per_session >= expected_avg:
            score = 100.0
        else:
            score = (avg_milk_per_session / expected_avg) * 100.0

        return min(score, 100.0)

    @staticmethod
    def calculate_reproductive_efficiency_score(herd_id: int | None = None) -> float:
        """
        Calculate reproductive efficiency score (0-100) based on calving intervals and pregnancy status.
        """
        query = Cow.query.filter_by(active=True)
        if herd_id:
            query = query.filter_by(herd_id=herd_id)

        cows = query.all()
        if not cows:
            return 50.0

        pregnant_cows = sum(1 for c in cows if c.is_pregnant)
        lactating_cows = sum(1 for c in cows if c.lactation_number > 0)

        ideal_calving_interval = 365
        total_interval_score = 0.0
        valid_intervals = 0

        for cow in cows:
            if cow.last_calving_date:
                if cow.is_pregnant and cow.expected_calving_date:
                    days_since_last = (datetime.utcnow().date() - cow.last_calving_date.date()).days
                    if days_since_last > 0:
                        interval_score = (ideal_calving_interval / max(days_since_last, 1)) * 100
                        total_interval_score += min(interval_score, 100.0)
                        valid_intervals += 1

        if valid_intervals > 0:
            avg_interval_score = total_interval_score / valid_intervals
        else:
            avg_interval_score = 50.0

        return min(avg_interval_score, 100.0)

    @staticmethod
    def calculate_sustainability_score(herd_id: int | None = None, period_days: int = 30) -> float:
        """
        Calculate sustainability score (0-100) based on feed efficiency and resource usage.
        """
        cutoff_date = datetime.utcnow() - timedelta(days=period_days)

        feed_query = FeedConsumption.query.filter(FeedConsumption.consumption_date >= cutoff_date)
        if herd_id:
            feed_query = feed_query.filter(FeedConsumption.herd_id == herd_id)

        milk_query = MilkingSession.query.filter(MilkingSession.session_date >= cutoff_date)
        if herd_id:
            milk_query = milk_query.filter(MilkingSession.herd_id == herd_id)

        total_feed_kg = sum(f.quantity_kg for f in feed_query.all() if f.quantity_kg)
        total_milk_liters = sum(m.total_milk_liters for m in milk_query.all() if m.total_milk_liters)

        if total_feed_kg > 0 and total_milk_liters > 0:
            feed_efficiency = total_milk_liters / total_feed_kg
            optimal_efficiency = 2.0
            efficiency_score = (feed_efficiency / optimal_efficiency) * 100.0
        else:
            efficiency_score = 50.0

        return min(efficiency_score, 100.0)

    @classmethod
    def create_farm_scorecard(cls, herd_id: int | None = None, farm_id: int | None = None, scorecard_period: str = 'monthly', period_start: datetime | None = None, period_end: datetime | None = None):
        """Create a comprehensive farm scorecard."""
        if not period_start:
            period_start = (datetime.utcnow() - timedelta(days=30)).date()
        if not period_end:
            period_end = datetime.utcnow().date()

        health_score = cls.calculate_health_score(herd_id=herd_id, period_days=30)
        productivity_score = cls.calculate_productivity_score(herd_id=herd_id, period_days=30)
        efficiency_score = cls.calculate_reproductive_efficiency_score(herd_id=herd_id)
        sustainability_score = cls.calculate_sustainability_score(herd_id=herd_id, period_days=30)

        overall_score = (health_score + productivity_score + efficiency_score + sustainability_score) / 4.0

        scorecard = FarmScorecard(
            farm_id=farm_id,
            herd_id=herd_id,
            scorecard_period=scorecard_period,
            period_start=period_start,
            period_end=period_end,
            health_score=health_score,
            productivity_score=productivity_score,
            reproductive_efficiency_score=efficiency_score,
            sustainability_score=sustainability_score,
            overall_score=overall_score,
            health_details={'calculation_basis': 'health_events', 'period_days': 30},
            productivity_details={'calculation_basis': 'milk_production', 'period_days': 30},
            efficiency_details={'calculation_basis': 'calving_intervals', 'pregnancy_rate': 0.0},
            sustainability_details={'calculation_basis': 'feed_efficiency', 'period_days': 30},
        )
        db.session.add(scorecard)
        db.session.commit()

        recommendations = cls.generate_scorecard_recommendations(
            health_score=health_score,
            productivity_score=productivity_score,
            efficiency_score=efficiency_score,
            sustainability_score=sustainability_score,
        )
        scorecard.recommendations = '\n'.join(recommendations)
        db.session.commit()

        return scorecard

    @staticmethod
    def generate_scorecard_recommendations(health_score: float, productivity_score: float, efficiency_score: float, sustainability_score: float) -> list:
        """Generate recommendations based on scorecard scores."""
        recommendations = []

        if health_score < 70:
            recommendations.append('Priority: Improve herd health - increase vaccination program and disease monitoring.')
        if productivity_score < 70:
            recommendations.append('Milk production is below target - review ration and feeding schedule.')
        if efficiency_score < 70:
            recommendations.append('Reproductive efficiency is low - consider breeding program review.')
        if sustainability_score < 70:
            recommendations.append('Feed efficiency needs improvement - optimize feed composition and reduce waste.')

        if health_score >= 85 and productivity_score >= 85:
            recommendations.append('Excellent performance - maintain current management practices.')

        return recommendations if recommendations else ['Continue monitoring and maintain current performance levels.']

    @classmethod
    def get_latest_scorecard(cls, herd_id: int | None = None, farm_id: int | None = None):
        """Get the latest farm scorecard."""
        query = FarmScorecard.query
        if herd_id:
            query = query.filter_by(herd_id=herd_id)
        if farm_id:
            query = query.filter_by(farm_id=farm_id)

        return query.order_by(FarmScorecard.created_at.desc()).first()

    @classmethod
    def get_scorecard_history(cls, herd_id: int | None = None, farm_id: int | None = None, limit: int = 12):
        """Get scorecard history (e.g., last 12 months)."""
        query = FarmScorecard.query
        if herd_id:
            query = query.filter_by(herd_id=herd_id)
        if farm_id:
            query = query.filter_by(farm_id=farm_id)

        return query.order_by(FarmScorecard.created_at.desc()).limit(limit).all()
