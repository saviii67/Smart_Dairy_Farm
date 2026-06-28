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
    def calculate_milk_production_trend(
        herd_id: int | None = None,
        days: int = 30,
        aggregation: str = "daily",
    ):
        """
        Calculate milk production trend.
        herd_id is ignored because MilkingSession has no herd_id field.
        """

        cutoff_date = datetime.utcnow().date() - timedelta(days=days)

        sessions = (
            MilkingSession.query
            .filter(MilkingSession.session_date >= cutoff_date)
            .order_by(MilkingSession.session_date)
            .all()
        )

        trend_data = []

        if aggregation == "daily":

            daily_totals = {}

            for session in sessions:

                date_key = session.session_date

                if date_key not in daily_totals:
                    daily_totals[date_key] = 0.0

                daily_totals[date_key] += (
                    session.yield_liters
                    if session.yield_liters is not None
                    else 0.0
                )

            for date_key in sorted(daily_totals.keys()):

                trend_data.append(
                    {
                        "timestamp": datetime.combine(
                            date_key,
                            datetime.min.time(),
                        ),
                        "value": daily_totals[date_key],
                    }
                )

        return trend_data


    @staticmethod
    def calculate_feed_consumption_trend(
        herd_id: int | None = None,
        days: int = 30,
        aggregation: str = "daily",
    ):
        """
        Calculate feed consumption trend.
        herd_id is ignored because FeedConsumption has no herd_id field.
        """

        cutoff_date = datetime.utcnow().date() - timedelta(days=days)

        consumptions = (
            FeedConsumption.query
            .filter(FeedConsumption.consumption_date >= cutoff_date)
            .order_by(FeedConsumption.consumption_date)
            .all()
        )

        trend_data = []

        if aggregation == "daily":

            daily_totals = {}

            for consumption in consumptions:

                date_key = consumption.consumption_date

                if date_key not in daily_totals:
                    daily_totals[date_key] = 0.0

                daily_totals[date_key] += (
                    consumption.quantity_consumed_kg
                    if consumption.quantity_consumed_kg is not None
                    else 0.0
                )

            for date_key in sorted(daily_totals.keys()):

                trend_data.append(
                    {
                        "timestamp": datetime.combine(
                            date_key,
                            datetime.min.time(),
                        ),
                        "value": daily_totals[date_key],
                    }
                )

        return trend_data


    @staticmethod
    def calculate_health_event_trend(
        herd_id: int | None = None,
        days: int = 30,
        aggregation: str = "daily",
    ):
        """Calculate health event trend."""

        cutoff_date = datetime.utcnow() - timedelta(days=days)

        query = (
            HealthEvent.query
            .filter(HealthEvent.reported_at >= cutoff_date)
        )

        events = query.all()

        trend_data = []

        if aggregation == "daily":
            daily_counts = {}

            for event in events:
                date_key = event.reported_at.date()

                if date_key not in daily_counts:
                    daily_counts[date_key] = 0

                daily_counts[date_key] += 1

            for date_key in sorted(daily_counts.keys()):
                trend_data.append({
                    "timestamp": datetime.combine(date_key, datetime.min.time()),
                    "value": daily_counts[date_key],
                })

        return trend_data


    @staticmethod
    def calculate_sensor_trend(
        sensor_type: str | None = None,
        device_id: int | None = None,
        days: int = 30,
        aggregation: str = "hourly",
    ):
        """
        Calculate sensor trend from ProcessedTelemetry.
        Uses existing model fields:
        - data_type
        - device_instance_id
        - normalized_value
        """

        cutoff_date = datetime.utcnow() - timedelta(days=days)

        query = ProcessedTelemetry.query.filter(
            ProcessedTelemetry.recorded_at >= cutoff_date
        )

        if sensor_type:
            query = query.filter(
                ProcessedTelemetry.data_type == sensor_type
            )

        if device_id:
            query = query.filter(
                ProcessedTelemetry.device_instance_id == device_id
            )

        telemetry = (
            query.order_by(ProcessedTelemetry.recorded_at)
            .all()
        )

        trend_data = []

        if aggregation == "hourly":

            hourly_values = {}

            for record in telemetry:

                hour = record.recorded_at.replace(
                    minute=0,
                    second=0,
                    microsecond=0,
                )

                hourly_values.setdefault(hour, [])

                if record.normalized_value is not None:
                    hourly_values[hour].append(
                        record.normalized_value
                    )

            for hour in sorted(hourly_values.keys()):

                values = hourly_values[hour]

                trend_data.append(
                    {
                        "timestamp": hour,
                        "value": (
                            sum(values) / len(values)
                            if values
                            else 0
                        ),
                    }
                )

        return trend_data
    

    @staticmethod
    def calculate_environmental_trend(
        env_type: str,
        days: int = 30,
        aggregation: str = "daily",
    ):
        """
        Calculate environmental trend from processed telemetry.
        Uses:
        - data_type
        - normalized_value
        """

        cutoff_date = datetime.utcnow() - timedelta(days=days)

        telemetry = (
            ProcessedTelemetry.query
            .filter(
                ProcessedTelemetry.recorded_at >= cutoff_date,
                ProcessedTelemetry.data_type == env_type,
            )
            .order_by(ProcessedTelemetry.recorded_at)
            .all()
        )

        trend_data = []

        if aggregation == "daily":

            daily_values = {}

            for record in telemetry:

                date_key = record.recorded_at.date()

                daily_values.setdefault(date_key, [])

                if record.normalized_value is not None:
                    daily_values[date_key].append(
                        record.normalized_value
                    )

            for date_key in sorted(daily_values.keys()):

                values = daily_values[date_key]

                trend_data.append(
                    {
                        "timestamp": datetime.combine(
                            date_key,
                            datetime.min.time(),
                        ),
                        "avg_value": (
                            sum(values) / len(values)
                            if values
                            else 0
                        ),
                        "max_value": (
                            max(values)
                            if values
                            else 0
                        ),
                        "min_value": (
                            min(values)
                            if values
                            else 0
                        ),
                    }
                )

        return trend_data


    @classmethod
    def store_time_series_data(
        cls,
        analytic_type: str,
        analytic_name: str,
        timestamp: datetime,
        value: float,
        farm_id: int | None = None,
        cow_id: int | None = None,
        aggregation_period: str | None = None,
        aggregation_method: str | None = None,
        additional_data: dict | None = None,
    ):
        """
        Store a single time-series point.
        """

        point = TimeSeriesAnalytic(
            analytic_type=analytic_type,
            analytic_name=analytic_name,
            timestamp=timestamp,
            value=value,
            farm_id=farm_id,
            cow_id=cow_id,
            aggregation_period=aggregation_period,
            aggregation_method=aggregation_method,
            additional_data=additional_data,
        )

        db.session.add(point)
        db.session.commit()

        return point

    @classmethod
    def bulk_store_time_series(cls, data_points: list):
        """
        Bulk insert multiple time-series points.
        """

        objects = []

        for point in data_points:
            objects.append(
                TimeSeriesAnalytic(
                    analytic_type=point["analytic_type"],
                    analytic_name=point["analytic_name"],
                    timestamp=point["timestamp"],
                    value=point["value"],
                    farm_id=point.get("farm_id"),
                    cow_id=point.get("cow_id"),
                    aggregation_period=point.get("aggregation_period"),
                    aggregation_method=point.get("aggregation_method"),
                    additional_data=point.get("additional_data"),
                )
            )

        db.session.add_all(objects)
        db.session.commit()

        return objects    
