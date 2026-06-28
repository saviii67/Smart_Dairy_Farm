from datetime import datetime, timedelta
from sqlalchemy import func

from ...extensions import db
from ...models.animal_ranking import AnimalRanking
from ...models.cow import Cow
from ...models.milking_session import MilkingSession
from ...models.health_event import HealthEvent
from ...models.production_record import ProductionRecord


class RankingService:
    """Ranking service compatible with the current database schema."""

    @staticmethod
    def calculate_milk_yield_ranking(period_days=30):
        cutoff = datetime.utcnow().date() - timedelta(days=period_days)

        sessions = (
            MilkingSession.query
            .filter(MilkingSession.session_date >= cutoff)
            .all()
        )

        totals = {}

        for session in sessions:
            totals.setdefault(session.cow_id, 0)
            totals[session.cow_id] += session.yield_liters or 0

        ranked = sorted(
            totals.items(),
            key=lambda x: x[1],
            reverse=True
        )

        total_animals = len(ranked)

        return [
            {
                "cow_id": cow_id,
                "rank": index + 1,
                "score": score,
                "total_animals": total_animals,
                "percentile": (
                    (total_animals - index - 1)
                    / total_animals
                ) * 100 if total_animals else 0,
            }
            for index, (cow_id, score) in enumerate(ranked)
        ]

    @staticmethod
    def calculate_health_ranking(period_days=30):
        cutoff = datetime.utcnow() - timedelta(days=period_days)

        cows = Cow.query.filter_by(active=True).all()

        rankings = []

        for cow in cows:
            events = (
                HealthEvent.query
                .filter(
                    HealthEvent.cow_id == cow.id,
                    HealthEvent.reported_at >= cutoff
                )
                .all()
            )

            score = 100

            for event in events:
                if event.severity == "critical":
                    score -= 20
                elif event.severity == "high":
                    score -= 10
                else:
                    score -= 3

            rankings.append(
                (cow.id, max(score, 0))
            )

        rankings.sort(
            key=lambda x: x[1],
            reverse=True
        )

        total_animals = len(rankings)

        return [
            {
                "cow_id": cow_id,
                "rank": index + 1,
                "score": score,
                "total_animals": total_animals,
                "percentile": (
                    (total_animals - index - 1)
                    / total_animals
                ) * 100 if total_animals else 0,
            }
            for index, (cow_id, score) in enumerate(rankings)
        ]

    @staticmethod
    def calculate_productivity_ranking(period_days=30):
        milk = RankingService.calculate_milk_yield_ranking(period_days)
        health = RankingService.calculate_health_ranking(period_days)

        health_map = {
            h["cow_id"]: h["score"]
            for h in health
        }

        productivity = []

        for item in milk:
            combined = (
                item["score"] * 0.7
            ) + (
                health_map.get(item["cow_id"], 50) * 0.3
            )

            productivity.append(
                (
                    item["cow_id"],
                    combined
                )
            )

        productivity.sort(
            key=lambda x: x[1],
            reverse=True
        )

        total_animals = len(productivity)

        return [
            {
                "cow_id": cow_id,
                "rank": index + 1,
                "score": score,
                "total_animals": total_animals,
            }
            for index, (cow_id, score) in enumerate(productivity)
        ]

    
    @staticmethod
    def compare_breed_performance(period_days=30):
        cutoff = datetime.utcnow().date() - timedelta(days=period_days)

        breeds = {}

        cows = Cow.query.filter_by(active=True).all()

        for cow in cows:
            breed_name = (
                cow.breed.name
                if getattr(cow, "breed", None)
                else "Unknown"
            )

            sessions = (
                MilkingSession.query
                .filter(
                    MilkingSession.cow_id == cow.id,
                    MilkingSession.session_date >= cutoff
                )
                .all()
            )

            total = sum(s.yield_liters or 0 for s in sessions)

            breeds.setdefault(
                breed_name,
                {
                    "count": 0,
                    "milk": 0
                }
            )

            breeds[breed_name]["count"] += 1
            breeds[breed_name]["milk"] += total

        result = []

        for breed, data in breeds.items():
            result.append({
                "breed": breed,
                "animals": data["count"],
                "average_yield": (
                    data["milk"] / data["count"]
                    if data["count"]
                    else 0
                )
            })

        return sorted(
            result,
            key=lambda x: x["average_yield"],
            reverse=True
        )

    @staticmethod
    def compare_yield_performance(period_days=30):
        cutoff = datetime.utcnow().date() - timedelta(days=period_days)

        sessions = (
            MilkingSession.query
            .filter(
                MilkingSession.session_date >= cutoff
            )
            .all()
        )

        yields = [s.yield_liters or 0 for s in sessions]

        if not yields:
            return {}

        return {
            "total_sessions": len(yields),
            "total_yield": sum(yields),
            "average_yield": sum(yields) / len(yields),
            "highest_yield": max(yields),
            "lowest_yield": min(yields)
        }

    @classmethod
    def store_animal_ranking(
        cls,
        cow_id,
        ranking_type,
        rank,
        total_animals,
        score,
        percentile=None
    ):
        ranking = AnimalRanking(
            cow_id=cow_id,
            ranking_type=ranking_type,
            ranking_period="30_days",
            period_start=(datetime.utcnow() - timedelta(days=30)).date(),
            period_end=datetime.utcnow().date(),
            rank=rank,
            total_animals=total_animals,
            score=score,
            percentile=percentile,
        )

        db.session.add(ranking)
        db.session.commit()

        return ranking

    @classmethod
    def bulk_store_rankings(
        cls,
        rankings,
        ranking_type
    ):
        objects = []

        for item in rankings:
            objects.append(
                AnimalRanking(
                    cow_id=item["cow_id"],
                    ranking_type=ranking_type,
                    ranking_period="30_days",
                    period_start=(datetime.utcnow() - timedelta(days=30)).date(),
                    period_end=datetime.utcnow().date(),
                    rank=item["rank"],
                    total_animals=item["total_animals"],
                    score=item["score"],
                    percentile=item.get("percentile"),
                )
            )

        db.session.add_all(objects)
        db.session.commit()

        return objects


