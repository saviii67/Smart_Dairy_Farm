from datetime import datetime, timedelta
from sqlalchemy import func

from ...extensions import db
from ...models.animal_ranking import AnimalRanking
from ...models.cow import Cow
from ...models.milking_session import MilkingSession
from ...models.health_event import HealthEvent
from ...models.production_record import ProductionRecord


class RankingService:
    """Service for calculating animal rankings and comparisons."""

    @staticmethod
    def calculate_milk_yield_ranking(herd_id: int | None = None, period_days: int = 30, ranking_type: str = 'milk_yield'):
        """Calculate milk yield ranking for all cows."""
        cutoff_date = datetime.utcnow() - timedelta(days=period_days)

        query = MilkingSession.query.filter(MilkingSession.session_date >= cutoff_date)
        if herd_id:
            query = query.filter(MilkingSession.herd_id == herd_id)

        sessions = query.all()
        cow_totals = {}

        for session in sessions:
            if session.cow_id not in cow_totals:
                cow_totals[session.cow_id] = 0.0
            cow_totals[session.cow_id] += session.total_milk_liters if session.total_milk_liters else 0.0

        if not cow_totals:
            return []

        sorted_cows = sorted(cow_totals.items(), key=lambda x: x[1], reverse=True)
        total_animals = len(sorted_cows)
        rankings = []

        for rank, (cow_id, total_milk) in enumerate(sorted_cows, 1):
            percentile = ((total_animals - rank) / total_animals) * 100 if total_animals > 0 else 0
            rankings.append({
                'cow_id': cow_id,
                'rank': rank,
                'total_animals': total_animals,
                'score': total_milk,
                'percentile': percentile,
            })

        return rankings

    @staticmethod
    def calculate_health_ranking(herd_id: int | None = None, period_days: int = 30):
        """Calculate health score ranking (fewer health events = higher rank)."""
        cutoff_date = datetime.utcnow() - timedelta(days=period_days)

        query = Cow.query.filter_by(active=True)
        if herd_id:
            query = query.filter_by(herd_id=herd_id)

        cows = query.all()
        cow_health_scores = {}

        for cow in cows:
            health_events = HealthEvent.query.filter(
                HealthEvent.cow_id == cow.id,
                HealthEvent.event_date >= cutoff_date,
            ).all()

            event_count = len(health_events)
            critical_count = sum(1 for e in health_events if e.severity == 'critical')
            high_count = sum(1 for e in health_events if e.severity == 'high')

            health_score = 100.0 - (critical_count * 25) - (high_count * 10) - (event_count * 2)
            health_score = max(0, min(health_score, 100.0))

            cow_health_scores[cow.id] = health_score

        if not cow_health_scores:
            return []

        sorted_cows = sorted(cow_health_scores.items(), key=lambda x: x[1], reverse=True)
        total_animals = len(sorted_cows)
        rankings = []

        for rank, (cow_id, score) in enumerate(sorted_cows, 1):
            percentile = ((total_animals - rank) / total_animals) * 100 if total_animals > 0 else 0
            rankings.append({
                'cow_id': cow_id,
                'rank': rank,
                'total_animals': total_animals,
                'score': score,
                'percentile': percentile,
            })

        return rankings

    @staticmethod
    def calculate_productivity_ranking(herd_id: int | None = None, period_days: int = 30):
        """Calculate overall productivity ranking (milk + health combined)."""
        cutoff_date = datetime.utcnow() - timedelta(days=period_days)

        query = Cow.query.filter_by(active=True)
        if herd_id:
            query = query.filter_by(herd_id=herd_id)

        cows = query.all()
        cow_scores = {}

        for cow in cows:
            milk_sessions = MilkingSession.query.filter(
                MilkingSession.cow_id == cow.id,
                MilkingSession.session_date >= cutoff_date,
            ).all()

            total_milk = sum(s.total_milk_liters for s in milk_sessions if s.total_milk_liters)
            health_events = HealthEvent.query.filter(
                HealthEvent.cow_id == cow.id,
                HealthEvent.event_date >= cutoff_date,
            ).count()

            milk_score = min(total_milk / 100.0 * 100, 100.0)
            health_score = max(100.0 - (health_events * 5), 0.0)
            combined_score = (milk_score * 0.7) + (health_score * 0.3)

            cow_scores[cow.id] = combined_score

        if not cow_scores:
            return []

        sorted_cows = sorted(cow_scores.items(), key=lambda x: x[1], reverse=True)
        total_animals = len(sorted_cows)
        rankings = []

        for rank, (cow_id, score) in enumerate(sorted_cows, 1):
            percentile = ((total_animals - rank) / total_animals) * 100 if total_animals > 0 else 0
            rankings.append({
                'cow_id': cow_id,
                'rank': rank,
                'total_animals': total_animals,
                'score': score,
                'percentile': percentile,
            })

        return rankings

    @staticmethod
    def compare_breed_performance(herd_id: int | None = None, period_days: int = 30):
        """Compare milk production performance by breed."""
        cutoff_date = datetime.utcnow() - timedelta(days=period_days)

        query = Cow.query.filter_by(active=True)
        if herd_id:
            query = query.filter_by(herd_id=herd_id)

        cows = query.all()
        breed_stats = {}

        for cow in cows:
            breed = cow.breed if cow.breed else 'Unknown'
            if breed not in breed_stats:
                breed_stats[breed] = {
                    'count': 0,
                    'total_milk': 0.0,
                    'total_events': 0,
                }

            breed_stats[breed]['count'] += 1

            milk_sessions = MilkingSession.query.filter(
                MilkingSession.cow_id == cow.id,
                MilkingSession.session_date >= cutoff_date,
            ).all()

            breed_stats[breed]['total_milk'] += sum(s.total_milk_liters for s in milk_sessions if s.total_milk_liters)

            health_events = HealthEvent.query.filter(
                HealthEvent.cow_id == cow.id,
                HealthEvent.event_date >= cutoff_date,
            ).count()

            breed_stats[breed]['total_events'] += health_events

        breed_comparison = []
        for breed, stats in breed_stats.items():
            avg_milk = stats['total_milk'] / stats['count'] if stats['count'] > 0 else 0.0
            avg_events = stats['total_events'] / stats['count'] if stats['count'] > 0 else 0.0

            breed_comparison.append({
                'breed': breed,
                'count': stats['count'],
                'avg_milk_liters': avg_milk,
                'avg_health_events': avg_events,
            })

        return sorted(breed_comparison, key=lambda x: x['avg_milk_liters'], reverse=True)

    @staticmethod
    def compare_yield_performance(herd_id: int | None = None, period_days: int = 30):
        """Compare yield metrics across multiple dimensions."""
        cutoff_date = datetime.utcnow() - timedelta(days=period_days)

        query = MilkingSession.query.filter(MilkingSession.session_date >= cutoff_date)
        if herd_id:
            query = query.filter(MilkingSession.herd_id == herd_id)

        sessions = query.all()
        if not sessions:
            return {}

        total_sessions = len(sessions)
        total_milk = sum(s.total_milk_liters for s in sessions if s.total_milk_liters)

        return {
            'total_sessions': total_sessions,
            'total_milk_liters': total_milk,
            'avg_per_session': total_milk / total_sessions if total_sessions > 0 else 0.0,
            'max_session': max((s.total_milk_liters for s in sessions if s.total_milk_liters), default=0.0),
            'min_session': min((s.total_milk_liters for s in sessions if s.total_milk_liters), default=0.0),
        }

    @classmethod
    def store_animal_ranking(cls, cow_id: int, ranking_type: str, rank: int, total_animals: int, score: float, herd_id: int | None = None, percentile: float | None = None, comparison_data: dict | None = None):
        """Store an animal ranking in the database."""
        cow = Cow.query.get(cow_id)
        breed = cow.breed if cow else 'Unknown'

        ranking = AnimalRanking(
            cow_id=cow_id,
            ranking_type=ranking_type,
            ranking_period='30_days',
            period_start=(datetime.utcnow() - timedelta(days=30)).date(),
            period_end=datetime.utcnow().date(),
            rank=rank,
            total_animals=total_animals,
            score=score,
            percentile=percentile,
            herd_id=herd_id,
            breed=breed,
            comparison_data=comparison_data,
        )
        db.session.add(ranking)
        db.session.commit()
        return ranking

    @classmethod
    def bulk_store_rankings(cls, rankings: list, ranking_type: str, herd_id: int | None = None):
        """Bulk store multiple animal rankings."""
        ranking_objects = []
        for ranking_data in rankings:
            ranking = AnimalRanking(
                cow_id=ranking_data['cow_id'],
                ranking_type=ranking_type,
                ranking_period='30_days',
                period_start=(datetime.utcnow() - timedelta(days=30)).date(),
                period_end=datetime.utcnow().date(),
                rank=ranking_data['rank'],
                total_animals=ranking_data['total_animals'],
                score=ranking_data['score'],
                percentile=ranking_data.get('percentile'),
                herd_id=herd_id,
            )
            ranking_objects.append(ranking)

        db.session.add_all(ranking_objects)
        db.session.commit()
        return ranking_objects
