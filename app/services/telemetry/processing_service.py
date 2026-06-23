from datetime import datetime, timedelta

from ...extensions import db
from ...models.processed_telemetry import ProcessedTelemetry
from ...models.sensor_data import SensorData
from ...models.device import Device
from ...models.cow import Cow


class TelemetryProcessingService:
    """Service layer for normalizing, aggregating, and retaining processed telemetry."""

    SUPPORTED_DATA_TYPES = {
        'temperature': {'unit': 'celsius', 'aliases': ['c', 'celcius', 'fahrenheit', 'f']},
        'activity': {'unit': 'count', 'aliases': ['steps', 'activity_count']},
        'milk_flow': {'unit': 'liters_per_minute', 'aliases': ['lpm', 'l/min']},
        'milk_volume': {'unit': 'liters', 'aliases': ['l', 'litre', 'litres']},
        'heart_rate': {'unit': 'bpm', 'aliases': ['beats_per_minute']},
    }

    RETENTION_STATES = ('active', 'archived', 'expired')

    @staticmethod
    def normalize_unit(data_type: str, value: float, unit: str | None):
        normalized_unit = unit.lower() if unit else None
        normalized_value = float(value)

        if data_type == 'temperature':
            if normalized_unit in ('f', 'fahrenheit'):
                normalized_value = (normalized_value - 32) * 5.0 / 9.0
                normalized_unit = 'celsius'
            elif normalized_unit in ('c', 'celsius', 'celcius'):
                normalized_unit = 'celsius'
            else:
                normalized_unit = 'celsius'

        elif data_type == 'milk_volume':
            if normalized_unit in ('ml', 'milliliters', 'millilitres'):
                normalized_value = normalized_value / 1000.0
                normalized_unit = 'liters'
            elif normalized_unit in ('l', 'liter', 'litre', 'liters', 'litres'):
                normalized_unit = 'liters'
            else:
                normalized_unit = 'liters'

        elif data_type == 'milk_flow':
            if normalized_unit in ('lpm', 'l/min'):
                normalized_unit = 'liters_per_minute'
            else:
                normalized_unit = 'liters_per_minute'

        elif data_type == 'heart_rate':
            normalized_unit = 'bpm'

        elif data_type == 'activity':
            normalized_unit = 'count'

        return normalized_value, normalized_unit

    @staticmethod
    def validate_payload(data_type: str, value: str, unit: str | None):
        if not data_type or not value:
            raise ValueError('Telemetry record must include data_type and value.')

        try:
            numeric_value = float(value)
        except ValueError as exc:
            raise ValueError('Telemetry value must be a numeric string.') from exc

        if unit is not None and not isinstance(unit, str):
            raise ValueError('Telemetry unit must be a string when provided.')

        return numeric_value

    @classmethod
    def get_data_type_key(cls, data_type: str):
        normalized_type = data_type.strip().lower()
        for key, meta in cls.SUPPORTED_DATA_TYPES.items():
            if normalized_type == key or normalized_type in meta['aliases']:
                return key
        return normalized_type

    @classmethod
    def process_raw_sensor(cls, sensor_record: SensorData):
        numeric_value = cls.validate_payload(sensor_record.data_type, sensor_record.value, sensor_record.unit)
        data_type_key = cls.get_data_type_key(sensor_record.data_type)
        normalized_value, normalized_unit = cls.normalize_unit(data_type_key, numeric_value, sensor_record.unit)

        processed = ProcessedTelemetry(
            device_id=sensor_record.device_id,
            device_instance_id=cls._resolve_device_id(sensor_record.device_id),
            herd_asset_id=sensor_record.herd_asset_id,
            raw_sensor_data_id=sensor_record.id,
            data_type=data_type_key,
            recorded_at=sensor_record.recorded_at or datetime.utcnow(),
            raw_value=sensor_record.value,
            raw_unit=sensor_record.unit,
            normalized_value=normalized_value,
            normalized_unit=normalized_unit,
            status='normalized',
            retention_status='active',
        )
        db.session.add(processed)
        db.session.commit()
        return processed

    @classmethod
    def aggregate_time_window(cls, device_id: str, data_type: str, window_minutes: int = 15):
        window_end = datetime.utcnow()
        window_start = window_end - timedelta(minutes=window_minutes)
        normalized_type = cls.get_data_type_key(data_type)

        query = ProcessedTelemetry.query.filter_by(
            device_id=device_id,
            data_type=normalized_type,
            retention_status='active',
        ).filter(ProcessedTelemetry.recorded_at >= window_start, ProcessedTelemetry.recorded_at <= window_end)

        records = query.all()
        if not records:
            return None

        values = [record.normalized_value for record in records if record.normalized_value is not None]
        if not values:
            return None

        return {
            'device_id': device_id,
            'data_type': normalized_type,
            'window_start': window_start,
            'window_end': window_end,
            'count': len(values),
            'min': min(values),
            'max': max(values),
            'average': sum(values) / len(values),
        }

    @staticmethod
    def apply_retention_policy(retention_days: int = 90):
        retention_cutoff = datetime.utcnow() - timedelta(days=retention_days)
        records = ProcessedTelemetry.query.filter(
            ProcessedTelemetry.recorded_at < retention_cutoff,
            ProcessedTelemetry.retention_status == 'active',
        ).all()

        for record in records:
            record.retention_status = 'archived'
            record.archived_at = datetime.utcnow()
            record.notes = 'Scheduled retention archiving placeholder.'

        db.session.commit()
        return len(records)

    @staticmethod
    def _resolve_device_id(device_id: str):
        if not device_id:
            return None
        device = Device.query.filter_by(device_id=device_id).first()
        return device.id if device else None

    @staticmethod
    def resolve_herd_asset(asset_identifier: str | int):
        if asset_identifier is None:
            return None
        if isinstance(asset_identifier, int):
            return Cow.query.get(asset_identifier)
        return Cow.query.filter_by(animal_id=str(asset_identifier)).first()
