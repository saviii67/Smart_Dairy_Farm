from datetime import datetime, timedelta

from ...extensions import db
from ...models.analytics_metric import AnalyticsMetric
from ...models.cow import Cow
from ...models.milking_session import MilkingSession
from ...models.feed_consumption import FeedConsumption
from ...models.health_event import HealthEvent
from ...models.alert import Alert
from ...models.inventory_item import InventoryItem


class DashboardService:
    """Analytics dashboard service compatible with the current database schema."""

    @staticmethod
    def calculate_herd_size_metrics():
        query = Cow.query.filter_by(active=True)

        return {
            "total_cows": query.count()
        }

    @staticmethod
    def calculate_milk_production_metrics(days: int = 7):
        cutoff = datetime.utcnow().date() - timedelta(days=days)

        sessions = (
            MilkingSession.query
            .filter(MilkingSession.session_date >= cutoff)
            .all()
        )

        total_sessions = len(sessions)
        total_milk = sum(s.yield_liters or 0 for s in sessions)

        return {
            "period_days": days,
            "total_sessions": total_sessions,
            "yield_liters": total_milk,
            "average_yield": (
                total_milk / total_sessions
                if total_sessions else 0
            )
        }

    @staticmethod
    def calculate_feed_consumption_metrics(days: int = 7):
        cutoff = datetime.utcnow().date() - timedelta(days=days)

        consumptions = (
            FeedConsumption.query
            .filter(FeedConsumption.consumption_date >= cutoff)
            .all()
        )

        total = sum(
            c.quantity_consumed_kg or 0
            for c in consumptions
        )

        return {
            "period_days": days,
            "records": len(consumptions),
            "total_consumed_kg": total
        }

    @staticmethod
    def calculate_health_events_metrics(days: int = 7):
        cutoff = datetime.utcnow() - timedelta(days=days)

        events = (
            HealthEvent.query
            .filter(HealthEvent.reported_at >= cutoff)
            .all()
        )

        return {
            "period_days": days,
            "total_events": len(events),
            "critical": sum(
                1 for e in events
                if e.severity == "critical"
            ),
            "high": sum(
                1 for e in events
                if e.severity == "high"
            ),
            "resolved": sum(
                1 for e in events
                if e.status == "resolved"
            ),
            "open": sum(
                1 for e in events
                if e.status == "open"
            )
        }
    @staticmethod
    def calculate_active_alerts_metrics():
        alerts = Alert.query.filter_by(status="active").all()

        return {
            "total_active": len(alerts),
            "critical": sum(
                1 for a in alerts
                if a.severity == "critical"
            ),
            "high": sum(
                1 for a in alerts
                if a.severity == "high"
            ),
            "medium": sum(
                1 for a in alerts
                if a.severity == "medium"
            )
        }

    @staticmethod
    def calculate_inventory_status_metrics():
        items = InventoryItem.query.filter_by(active=True).all()

        return {
            "total_items": len(items),
            "low_stock_items": sum(
                1
                for item in items
                if item.quantity_on_hand <= item.reorder_level
            ),
            "feed_items": sum(
                1
                for item in items
                if item.item_type == "feed"
            ),
            "medicine_items": sum(
                1
                for item in items
                if item.item_type == "medicine"
            ),
            "consumable_items": sum(
                1
                for item in items
                if item.item_type == "consumable"
            ),
        }

    @classmethod
    def store_metric(
        cls,
        metric_type,
        metric_name,
        metric_value,
        period_start,
        period_end,
        farm_id=None,
        cow_id=None,
        additional_data=None,
    ):
        metric = AnalyticsMetric(
            metric_type=metric_type,
            metric_name=metric_name,
            metric_value=metric_value,
            period_start=period_start,
            period_end=period_end,
            farm_id=farm_id,
            cow_id=cow_id,
            additional_data=additional_data,
        )

        db.session.add(metric)
        db.session.commit()

        return metric

    @classmethod
    def get_dashboard_summary(cls):
        return {
            "herd_size": cls.calculate_herd_size_metrics(),
            "milk_production": cls.calculate_milk_production_metrics(),
            "feed_consumption": cls.calculate_feed_consumption_metrics(),
            "health_events": cls.calculate_health_events_metrics(),
            "active_alerts": cls.calculate_active_alerts_metrics(),
            "inventory_status": cls.calculate_inventory_status_metrics(),
        }