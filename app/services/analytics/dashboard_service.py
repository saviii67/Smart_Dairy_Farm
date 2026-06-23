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
    """Service for calculating dashboard KPIs and metrics."""

    @staticmethod
    def calculate_herd_size_metrics(herd_id: int | None = None, farm_id: int | None = None):
        """Calculate herd size overview metrics."""
        query = Cow.query.filter_by(active=True)
        if herd_id:
            query = query.filter_by(herd_id=herd_id)
        if farm_id:
            query = query.filter_by(farm_id=farm_id)

        total_cows = query.count()
        lactating_cows = query.filter(Cow.lactation_number > 0).count()
        dry_cows = query.filter(Cow.lactation_number == 0).count()
        pregnant_cows = query.filter(Cow.is_pregnant == True).count()

        return {
            'total_cows': total_cows,
            'lactating_cows': lactating_cows,
            'dry_cows': dry_cows,
            'pregnant_cows': pregnant_cows,
        }

    @staticmethod
    def calculate_milk_production_metrics(herd_id: int | None = None, days: int = 7):
        """Calculate milk production summary for the last N days."""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = MilkingSession.query.filter(MilkingSession.session_date >= cutoff_date)
        if herd_id:
            query = query.filter(MilkingSession.herd_id == herd_id)

        sessions = query.all()
        total_sessions = len(sessions)
        total_milk = sum(s.total_milk_liters for s in sessions if s.total_milk_liters)
        avg_milk_per_session = total_milk / total_sessions if total_sessions > 0 else 0.0
        avg_milk_per_cow = total_milk / total_sessions if total_sessions > 0 else 0.0

        return {
            'period_days': days,
            'total_sessions': total_sessions,
            'total_milk_liters': total_milk,
            'avg_milk_per_session': avg_milk_per_session,
            'avg_milk_per_cow': avg_milk_per_cow,
        }

    @staticmethod
    def calculate_feed_consumption_metrics(herd_id: int | None = None, days: int = 7):
        """Calculate feed consumption summary for the last N days."""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = FeedConsumption.query.filter(FeedConsumption.consumption_date >= cutoff_date)
        if herd_id:
            query = query.filter(FeedConsumption.herd_id == herd_id)

        consumptions = query.all()
        total_kg = sum(c.quantity_kg for c in consumptions if c.quantity_kg)
        total_records = len(consumptions)
        avg_daily_consumption = total_kg / days if days > 0 else 0.0

        return {
            'period_days': days,
            'total_records': total_records,
            'total_kg': total_kg,
            'avg_daily_consumption_kg': avg_daily_consumption,
        }

    @staticmethod
    def calculate_health_events_metrics(herd_id: int | None = None, days: int = 7):
        """Calculate health events summary for the last N days."""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = HealthEvent.query.filter(HealthEvent.event_date >= cutoff_date)
        if herd_id:
            query = query.filter(HealthEvent.herd_id == herd_id)

        events = query.all()
        total_events = len(events)
        critical_events = sum(1 for e in events if e.severity == 'critical')
        high_events = sum(1 for e in events if e.severity == 'high')
        resolved_events = sum(1 for e in events if e.status == 'resolved')
        active_events = sum(1 for e in events if e.status == 'active')

        return {
            'period_days': days,
            'total_events': total_events,
            'critical_events': critical_events,
            'high_events': high_events,
            'resolved_events': resolved_events,
            'active_events': active_events,
        }

    @staticmethod
    def calculate_active_alerts_metrics(herd_id: int | None = None):
        """Calculate active alerts summary."""
        query = Alert.query.filter_by(status='active')
        alerts = query.all()
        total_active = len(alerts)
        critical_alerts = sum(1 for a in alerts if a.severity == 'critical')
        high_alerts = sum(1 for a in alerts if a.severity == 'high')
        medium_alerts = sum(1 for a in alerts if a.severity == 'medium')
        acknowledged_alerts = sum(1 for a in alerts if a.status == 'acknowledged')

        return {
            'total_active_alerts': total_active,
            'critical_alerts': critical_alerts,
            'high_alerts': high_alerts,
            'medium_alerts': medium_alerts,
            'acknowledged_alerts': acknowledged_alerts,
        }

    @staticmethod
    def calculate_inventory_status_metrics():
        """Calculate inventory status summary."""
        all_items = InventoryItem.query.filter_by(active=True).all()
        total_items = len(all_items)
        low_stock_items = sum(1 for i in all_items if i.quantity_on_hand <= i.reorder_level)
        feed_items = sum(1 for i in all_items if i.item_type == 'feed')
        medicine_items = sum(1 for i in all_items if i.item_type == 'medicine')
        consumable_items = sum(1 for i in all_items if i.item_type == 'consumable')

        return {
            'total_items': total_items,
            'low_stock_items': low_stock_items,
            'feed_items': feed_items,
            'medicine_items': medicine_items,
            'consumable_items': consumable_items,
        }

    @classmethod
    def store_metric(cls, metric_type: str, metric_name: str, metric_value: float, period_start, period_end, farm_id: int | None = None, herd_id: int | None = None, cow_id: int | None = None, additional_data: dict | None = None):
        """Store a calculated metric in the database."""
        metric = AnalyticsMetric(
            metric_type=metric_type,
            metric_name=metric_name,
            metric_value=metric_value,
            period_start=period_start,
            period_end=period_end,
            farm_id=farm_id,
            herd_id=herd_id,
            cow_id=cow_id,
            additional_data=additional_data,
        )
        db.session.add(metric)
        db.session.commit()
        return metric

    @classmethod
    def get_dashboard_summary(cls, herd_id: int | None = None, farm_id: int | None = None):
        """Get complete dashboard summary with all metrics."""
        return {
            'herd_size': cls.calculate_herd_size_metrics(herd_id=herd_id, farm_id=farm_id),
            'milk_production': cls.calculate_milk_production_metrics(herd_id=herd_id, days=7),
            'feed_consumption': cls.calculate_feed_consumption_metrics(herd_id=herd_id, days=7),
            'health_events': cls.calculate_health_events_metrics(herd_id=herd_id, days=7),
            'active_alerts': cls.calculate_active_alerts_metrics(),
            'inventory_status': cls.calculate_inventory_status_metrics(),
        }
