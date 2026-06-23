from datetime import datetime, timedelta
from sqlalchemy import func

from ...extensions import db
from ...models.time_series_analytic import TimeSeriesAnalytic
from ...models.milking_session import MilkingSession
from ...models.feed_consumption import FeedConsumption
from ...models.health_event import HealthEvent
from ...models.processed_telemetry import ProcessedTelemetry


class TimeSeriesAnalyticsService:
    """Service for calculating time-series analytics and trends."""

    @staticmethod
    def calculate_milk_production_trend(herd_id: int | None = None, days: int = 30, aggregation: str = 'daily'):
        """Calculate milk production trend for the last N days."""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = MilkingSession.query.filter(MilkingSession.session_date >= cutoff_date)
        if herd_id:
            query = query.filter(MilkingSession.herd_id == herd_id)

        sessions = query.all()
        trend_data = []

        if aggregation == 'daily':
            daily_totals = {}
            for session in sessions:
                date_key = session.session_date.date()
                if date_key not in daily_totals:
                    daily_totals[date_key] = 0.0
                daily_totals[date_key] += session.total_milk_liters if session.total_milk_liters else 0.0

            for date_key in sorted(daily_totals.keys()):
                trend_data.append({
                    'timestamp': datetime.combine(date_key, datetime.min.time()),
                    'value': daily_totals[date_key],
                })

        return trend_data

    @staticmethod
    def calculate_feed_consumption_trend(herd_id: int | None = None, days: int = 30, aggregation: str = 'daily'):
        """Calculate feed consumption trend for the last N days."""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = FeedConsumption.query.filter(FeedConsumption.consumption_date >= cutoff_date)
        if herd_id:
            query = query.filter(FeedConsumption.herd_id == herd_id)

        consumptions = query.all()
        trend_data = []

        if aggregation == 'daily':
            daily_totals = {}
            for consumption in consumptions:
                date_key = consumption.consumption_date.date()
                if date_key not in daily_totals:
                    daily_totals[date_key] = 0.0
                daily_totals[date_key] += consumption.quantity_kg if consumption.quantity_kg else 0.0

            for date_key in sorted(daily_totals.keys()):
                trend_data.append({
                    'timestamp': datetime.combine(date_key, datetime.min.time()),
                    'value': daily_totals[date_key],
                })

        return trend_data

    @staticmethod
    def calculate_health_event_trend(herd_id: int | None = None, days: int = 30, aggregation: str = 'daily'):
        """Calculate health event trend (count per period)."""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = HealthEvent.query.filter(HealthEvent.event_date >= cutoff_date)
        if herd_id:
            query = query.filter(HealthEvent.herd_id == herd_id)

        events = query.all()
        trend_data = []

        if aggregation == 'daily':
            daily_counts = {}
            for event in events:
                date_key = event.event_date.date()
                if date_key not in daily_counts:
                    daily_counts[date_key] = 0
                daily_counts[date_key] += 1

            for date_key in sorted(daily_counts.keys()):
                trend_data.append({
                    'timestamp': datetime.combine(date_key, datetime.min.time()),
                    'value': daily_counts[date_key],
                })

        return trend_data

    @staticmethod
    def calculate_sensor_trend(sensor_type: str | None = None, device_id: int | None = None, days: int = 30, aggregation: str = 'hourly'):
        """Calculate sensor data trend from telemetry."""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = ProcessedTelemetry.query.filter(ProcessedTelemetry.recorded_at >= cutoff_date)

        if sensor_type:
            query = query.filter(ProcessedTelemetry.sensor_type == sensor_type)
        if device_id:
            query = query.filter(ProcessedTelemetry.device_id == device_id)

        telemetry_data = query.order_by(ProcessedTelemetry.recorded_at).all()
        trend_data = []

        if aggregation == 'hourly':
            hourly_values = {}
            for telemetry in telemetry_data:
                hour_key = telemetry.recorded_at.replace(minute=0, second=0, microsecond=0)
                if hour_key not in hourly_values:
                    hourly_values[hour_key] = []
                if telemetry.sensor_value is not None:
                    hourly_values[hour_key].append(telemetry.sensor_value)

            for hour_key in sorted(hourly_values.keys()):
                values = hourly_values[hour_key]
                avg_value = sum(values) / len(values) if values else None
                trend_data.append({
                    'timestamp': hour_key,
                    'value': avg_value,
                })

        return trend_data

    @staticmethod
    def calculate_environmental_trend(env_type: str, days: int = 30, aggregation: str = 'daily'):
        """Calculate environmental metrics trend (temperature, humidity, etc.)."""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = ProcessedTelemetry.query.filter(
            ProcessedTelemetry.recorded_at >= cutoff_date,
            ProcessedTelemetry.sensor_type == env_type,
        )

        telemetry_data = query.order_by(ProcessedTelemetry.recorded_at).all()
        trend_data = []

        if aggregation == 'daily':
            daily_values = {}
            for telemetry in telemetry_data:
                date_key = telemetry.recorded_at.date()
                if date_key not in daily_values:
                    daily_values[date_key] = []
                if telemetry.sensor_value is not None:
                    daily_values[date_key].append(telemetry.sensor_value)

            for date_key in sorted(daily_values.keys()):
                values = daily_values[date_key]
                avg_value = sum(values) / len(values) if values else None
                max_value = max(values) if values else None
                min_value = min(values) if values else None
                trend_data.append({
                    'timestamp': datetime.combine(date_key, datetime.min.time()),
                    'avg_value': avg_value,
                    'max_value': max_value,
                    'min_value': min_value,
                })

        return trend_data

    @classmethod
    def store_time_series_data(cls, analytic_type: str, analytic_name: str, timestamp: datetime, value: float, farm_id: int | None = None, herd_id: int | None = None, cow_id: int | None = None, aggregation_period: str | None = None, aggregation_method: str | None = None, additional_data: dict | None = None):
        """Store a time-series data point in the database."""
        data_point = TimeSeriesAnalytic(
            analytic_type=analytic_type,
            analytic_name=analytic_name,
            timestamp=timestamp,
            value=value,
            farm_id=farm_id,
            herd_id=herd_id,
            cow_id=cow_id,
            aggregation_period=aggregation_period,
            aggregation_method=aggregation_method,
            additional_data=additional_data,
        )
        db.session.add(data_point)
        db.session.commit()
        return data_point

    @classmethod
    def bulk_store_time_series(cls, data_points: list):
        """Bulk store multiple time-series data points."""
        time_series_objects = []
        for point in data_points:
            ts = TimeSeriesAnalytic(**point)
            time_series_objects.append(ts)

        db.session.add_all(time_series_objects)
        db.session.commit()
        return time_series_objects
