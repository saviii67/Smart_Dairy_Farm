from datetime import datetime
from ...models.sensor_data import SensorData
from ...extensions import db


class SensorIngestionService:
    """Service placeholder for receiving and storing raw sensor payloads."""

    @staticmethod
    def ingest(device_id: str, data_type: str, value: str, unit: str = None, herd_asset_id: int = None):
        payload = SensorData(
            device_id=device_id,
            recorded_at=datetime.utcnow(),
            data_type=data_type,
            value=value,
            unit=unit,
            herd_asset_id=herd_asset_id,
        )
        db.session.add(payload)
        db.session.commit()
        return payload
