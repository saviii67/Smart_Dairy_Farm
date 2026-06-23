from datetime import date, datetime, timedelta

from ...extensions import db
from ...models.feed_consumption import FeedConsumption
from ...models.cow import Cow
from ...models.feed import Feed
from ...models.feed_schedule import FeedSchedule


class FeedConsumptionService:
    """Service for logging and tracking feed consumption."""

    @classmethod
    def record_consumption(
        cls,
        cow_id: int,
        feed_id: int,
        quantity_offered_kg: float,
        consumption_date: date | None = None,
        quantity_consumed_kg: float | None = None,
        device_id: int | None = None,
        feed_schedule_id: int | None = None,
        source: str = 'manual',
        notes: str | None = None,
    ):
        """Record feed consumption for an animal."""

        cow = Cow.query.get(cow_id)
        if not cow:
            raise ValueError(f'Cow with id {cow_id} not found.')

        feed = Feed.query.get(feed_id)
        if not feed:
            raise ValueError(f'Feed with id {feed_id} not found.')

        consumption_date = consumption_date or date.today()

        quantity_consumed_kg = quantity_consumed_kg if quantity_consumed_kg is not None else quantity_offered_kg
        quantity_refused_kg = quantity_offered_kg - quantity_consumed_kg

        if quantity_refused_kg < 0:
            quantity_refused_kg = 0.0

        consumption_percentage = (
            (quantity_consumed_kg / quantity_offered_kg * 100.0) if quantity_offered_kg > 0 else 0.0
        )

        consumption = FeedConsumption(
            cow_id=cow_id,
            feed_id=feed_id,
            feed_schedule_id=feed_schedule_id,
            device_id=device_id,
            consumption_date=consumption_date,
            consumption_time=datetime.utcnow(),
            quantity_offered_kg=quantity_offered_kg,
            quantity_consumed_kg=quantity_consumed_kg,
            quantity_refused_kg=quantity_refused_kg,
            consumption_percentage=round(consumption_percentage, 2),
            source=source,
            status='recorded',
            notes=notes,
        )

        db.session.add(consumption)
        db.session.commit()
        return consumption

    @classmethod
    def get_consumption_for_cow(cls, cow_id: int, from_date: date | None = None, to_date: date | None = None):
        """Retrieve consumption records for a cow within a date range."""

        query = FeedConsumption.query.filter_by(cow_id=cow_id)

        if from_date:
            query = query.filter(FeedConsumption.consumption_date >= from_date)

        if to_date:
            query = query.filter(FeedConsumption.consumption_date <= to_date)

        return query.order_by(FeedConsumption.consumption_date.desc(), FeedConsumption.consumption_time).all()

    @classmethod
    def get_daily_consumption_for_cow(cls, cow_id: int, consumption_date: date | None = None):
        """Get all consumption records for a cow on a specific day."""

        consumption_date = consumption_date or date.today()

        records = FeedConsumption.query.filter_by(cow_id=cow_id, consumption_date=consumption_date).all()

        total_offered = sum(r.quantity_offered_kg for r in records)
        total_consumed = sum(r.quantity_consumed_kg for r in records)
        total_refused = sum(r.quantity_refused_kg for r in records)

        avg_consumption_percentage = (
            (total_consumed / total_offered * 100.0) if total_offered > 0 else 0.0
        )

        return {
            'cow_id': cow_id,
            'consumption_date': consumption_date,
            'total_records': len(records),
            'total_offered_kg': round(total_offered, 2),
            'total_consumed_kg': round(total_consumed, 2),
            'total_refused_kg': round(total_refused, 2),
            'avg_consumption_percentage': round(avg_consumption_percentage, 2),
            'records': records,
        }

    @classmethod
    def get_consumption_by_feed(cls, cow_id: int, feed_id: int, from_date: date | None = None, to_date: date | None = None):
        """Get consumption records for a specific feed."""

        query = FeedConsumption.query.filter_by(cow_id=cow_id, feed_id=feed_id)

        if from_date:
            query = query.filter(FeedConsumption.consumption_date >= from_date)

        if to_date:
            query = query.filter(FeedConsumption.consumption_date <= to_date)

        records = query.all()

        if not records:
            return {
                'cow_id': cow_id,
                'feed_id': feed_id,
                'status': 'no_data',
            }

        total_offered = sum(r.quantity_offered_kg for r in records)
        total_consumed = sum(r.quantity_consumed_kg for r in records)

        return {
            'cow_id': cow_id,
            'feed_id': feed_id,
            'period': f'{from_date or "all"} to {to_date or "all"}',
            'total_records': len(records),
            'total_offered_kg': round(total_offered, 2),
            'total_consumed_kg': round(total_consumed, 2),
            'avg_consumption_percentage': round(
                (total_consumed / total_offered * 100.0) if total_offered > 0 else 0.0,
                2,
            ),
        }

    @classmethod
    def get_consumption_trend(cls, cow_id: int, days: int = 30):
        """Get consumption trend data for a cow over a period."""

        from_date = date.today() - timedelta(days=days)
        records = FeedConsumption.query.filter(
            FeedConsumption.cow_id == cow_id,
            FeedConsumption.consumption_date >= from_date,
        ).order_by(FeedConsumption.consumption_date).all()

        consumption_by_date = {}
        for record in records:
            day = record.consumption_date
            if day not in consumption_by_date:
                consumption_by_date[day] = {
                    'date': day,
                    'total_offered_kg': 0.0,
                    'total_consumed_kg': 0.0,
                    'feeds': [],
                }

            consumption_by_date[day]['total_offered_kg'] += record.quantity_offered_kg
            consumption_by_date[day]['total_consumed_kg'] += record.quantity_consumed_kg
            consumption_by_date[day]['feeds'].append({
                'feed_id': record.feed_id,
                'feed_name': record.feed.name,
                'offered_kg': record.quantity_offered_kg,
                'consumed_kg': record.quantity_consumed_kg,
                'consumption_percentage': record.consumption_percentage,
            })

        return {
            'cow_id': cow_id,
            'period_days': days,
            'total_days': len(consumption_by_date),
            'trend_data': sorted(consumption_by_date.values(), key=lambda x: x['date']),
        }

    @classmethod
    def update_consumption(cls, consumption_id: int, **kwargs):
        """Update consumption record."""

        consumption = FeedConsumption.query.get(consumption_id)
        if not consumption:
            raise ValueError(f'FeedConsumption with id {consumption_id} not found.')

        allowed_fields = ['quantity_consumed_kg', 'quantity_refused_kg', 'source', 'status', 'notes']

        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(consumption, field, value)

        if 'quantity_consumed_kg' in kwargs:
            quantity_offered = consumption.quantity_offered_kg
            quantity_consumed = kwargs['quantity_consumed_kg']
            consumption.quantity_refused_kg = quantity_offered - quantity_consumed
            consumption.consumption_percentage = (
                (quantity_consumed / quantity_offered * 100.0) if quantity_offered > 0 else 0.0
            )

        db.session.commit()
        return consumption
