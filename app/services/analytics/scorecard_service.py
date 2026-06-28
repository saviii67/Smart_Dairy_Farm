from datetime import datetime, timedelta

from ...extensions import db
from ...models.farm_scorecard import FarmScorecard
from ...models.cow import Cow
from ...models.health_event import HealthEvent
from ...models.milking_session import MilkingSession
from ...models.feed_consumption import FeedConsumption
from ...models.vaccination_record import VaccinationRecord


class ScorecardService:
    """Scorecard service compatible with the current database schema."""

    @staticmethod
    def calculate_health_score(period_days: int = 30):
        cutoff = datetime.utcnow() - timedelta(days=period_days)

        events = (
            HealthEvent.query
            .filter(HealthEvent.reported_at >= cutoff)
            .all()
        )

        score = 100

        for event in events:
            if event.severity == "critical":
                score -= 15
            elif event.severity == "high":
                score -= 8
            else:
                score -= 2

        return max(0, min(score, 100))

    @staticmethod
    def calculate_productivity_score(period_days: int = 30):
        cutoff = datetime.utcnow().date() - timedelta(days=period_days)

        sessions = (
            MilkingSession.query
            .filter(MilkingSession.session_date >= cutoff)
            .all()
        )

        if not sessions:
            return 50
        
        
        total_milk = sum(s.yield_liters or 0 for s in sessions)
        avg = total_milk / len(sessions)

        expected = 15
        return min((avg / expected) * 100, 100)

    @staticmethod
    def calculate_reproductive_efficiency_score():
        cows = Cow.query.filter_by(active=True).all()

        if not cows:
            return 50

        vaccinated = VaccinationRecord.query.count()

        score = 50 + min(vaccinated * 5, 50)

        return min(score, 100)

    @staticmethod
    def calculate_sustainability_score(period_days: int = 30):
        cutoff = datetime.utcnow().date() - timedelta(days=period_days)

        feed = (
            FeedConsumption.query
            .filter(FeedConsumption.consumption_date >= cutoff)
            .all()
        )

        milk = (
            MilkingSession.query
            .filter(MilkingSession.session_date >= cutoff)
            .all()
        )

        total_feed = sum(f.quantity_consumed_kg or 0 for f in feed)
        total_milk = sum(m.yield_liters or 0 for m in milk)

        if total_feed == 0:
            return 50

        efficiency = total_milk / total_feed

        return min((efficiency / 2.0) * 100, 100)
    
    @classmethod
    def create_farm_scorecard(cls):
        period_start = (datetime.utcnow() - timedelta(days=30)).date()
        period_end = datetime.utcnow().date()

        health = cls.calculate_health_score()
        productivity = cls.calculate_productivity_score()
        reproductive = cls.calculate_reproductive_efficiency_score()
        sustainability = cls.calculate_sustainability_score()

        overall = (
            health +
            productivity +
            reproductive +
            sustainability
        ) / 4

        scorecard = FarmScorecard(
            scorecard_period="monthly",
            period_start=period_start,
            period_end=period_end,
            health_score=health,
            productivity_score=productivity,
            reproductive_efficiency_score=reproductive,
            sustainability_score=sustainability,
            overall_score=overall,
            health_details={"source": "health_events"},
            productivity_details={"source": "milking_sessions"},
            efficiency_details={"source": "vaccination_records"},
            sustainability_details={"source": "feed_consumption"},
        )

        db.session.add(scorecard)
        db.session.commit()

        return scorecard
    
    @staticmethod
    def generate_scorecard_recommendations(
        health_score,
        productivity_score,
        efficiency_score,
        sustainability_score,
    ):
        recommendations = []

        if health_score < 70:
            recommendations.append(
                "Improve herd health and disease monitoring."
            )

        if productivity_score < 70:
            recommendations.append(
                "Review milk production and feeding practices."
            )

        if efficiency_score < 70:
            recommendations.append(
                "Increase vaccination and breeding efficiency."
            )

        if sustainability_score < 70:
            recommendations.append(
                "Improve feed efficiency."
            )

        if not recommendations:
            recommendations.append(
                "Farm performance is good."
            )

        return recommendations

    @classmethod
    def get_latest_scorecard(cls):
        return (
            FarmScorecard.query
            .order_by(FarmScorecard.created_at.desc())
            .first()
        )

    @classmethod
    def get_scorecard_history(cls, limit=12):
        return (
            FarmScorecard.query
            .order_by(FarmScorecard.created_at.desc())
            .limit(limit)
            .all()
        )