from datetime import date, datetime, time

from ...extensions import db
from ...models.feed_schedule import FeedSchedule
from ...models.cow import Cow
from ...models.feed import Feed
from ...models.ration_formulation import RationFormulation


class FeedScheduleService:
    """Service for managing feeding schedules."""

    @classmethod
    def schedule_feeding(
        cls,
        cow_id: int,
        feed_id: int,
        scheduled_date: date,
        quantity_kg: float,
        scheduled_time: time | None = None,
        ration_formulation_id: int | None = None,
        notes: str | None = None,
    ):
        """Schedule a feeding for an animal."""

        cow = Cow.query.get(cow_id)
        if not cow:
            raise ValueError(f'Cow with id {cow_id} not found.')

        feed = Feed.query.get(feed_id)
        if not feed:
            raise ValueError(f'Feed with id {feed_id} not found.')

        if ration_formulation_id:
            ration = RationFormulation.query.get(ration_formulation_id)
            if not ration:
                raise ValueError(f'RationFormulation with id {ration_formulation_id} not found.')

        schedule = FeedSchedule(
            cow_id=cow_id,
            feed_id=feed_id,
            ration_formulation_id=ration_formulation_id,
            scheduled_date=scheduled_date,
            scheduled_time=scheduled_time,
            quantity_kg=quantity_kg,
            status='scheduled',
            notes=notes,
        )
        db.session.add(schedule)
        db.session.commit()
        return schedule

    @classmethod
    def get_schedules_for_cow(cls, cow_id: int, from_date: date | None = None, to_date: date | None = None):
        """Get all feeding schedules for a cow within a date range."""

        query = FeedSchedule.query.filter_by(cow_id=cow_id)

        if from_date:
            query = query.filter(FeedSchedule.scheduled_date >= from_date)

        if to_date:
            query = query.filter(FeedSchedule.scheduled_date <= to_date)

        return query.order_by(FeedSchedule.scheduled_date, FeedSchedule.scheduled_time).all()

    @classmethod
    def get_schedules_for_date(cls, scheduled_date: date):
        """Get all feeding schedules for a specific date."""

        return FeedSchedule.query.filter_by(scheduled_date=scheduled_date).order_by(FeedSchedule.scheduled_time).all()

    @classmethod
    def mark_as_served(cls, schedule_id: int, served_quantity_kg: float):
        """Mark a feeding schedule as served."""

        schedule = FeedSchedule.query.get(schedule_id)
        if not schedule:
            raise ValueError(f'FeedSchedule with id {schedule_id} not found.')

        schedule.served_quantity_kg = served_quantity_kg
        schedule.status = 'served'
        db.session.commit()
        return schedule

    @classmethod
    def cancel_schedule(cls, schedule_id: int):
        """Cancel a feeding schedule."""

        schedule = FeedSchedule.query.get(schedule_id)
        if not schedule:
            raise ValueError(f'FeedSchedule with id {schedule_id} not found.')

        schedule.status = 'cancelled'
        db.session.commit()
        return schedule

    @classmethod
    def get_pending_schedules(cls, scheduled_date: date | None = None):
        """Get all pending feeding schedules for a date."""

        scheduled_date = scheduled_date or date.today()

        return FeedSchedule.query.filter_by(scheduled_date=scheduled_date, status='scheduled').order_by(
            FeedSchedule.scheduled_time
        ).all()

    @classmethod
    def bulk_schedule_from_ration(cls, cow_id: int, ration_formulation_id: int, start_date: date, days: int = 1):
        """Create daily feeding schedules from a ration formulation for multiple days."""

        ration = RationFormulation.query.get(ration_formulation_id)
        if not ration:
            raise ValueError(f'RationFormulation with id {ration_formulation_id} not found.')

        created_schedules = []

        for day_offset in range(days):
            scheduled_date = start_date + __import__('datetime').timedelta(days=day_offset)

            for ingredient in ration.ingredients:
                schedule = FeedSchedule(
                    cow_id=cow_id,
                    feed_id=ingredient.feed_id,
                    ration_formulation_id=ration_formulation_id,
                    scheduled_date=scheduled_date,
                    quantity_kg=ingredient.quantity_kg,
                    status='scheduled',
                )
                db.session.add(schedule)
                created_schedules.append(schedule)

        db.session.commit()
        return created_schedules
