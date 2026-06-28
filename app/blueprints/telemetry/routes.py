from flask import jsonify, request
from . import bp
from ...services.telemetry.processing_service import TelemetryProcessingService


from ...models.sensor_data import SensorData

@bp.route('/telemetry', methods=['GET'])
def list_telemetry():
    telemetry = SensorData.query.all()

    return jsonify([
        {
            "id": item.id,
            "device_id": item.device_id,
            "data_type": item.data_type,
            "value": item.value
        }
        for item in telemetry
    ])

from ...extensions import db

@bp.route('/telemetry', methods=['POST'])
def ingest_telemetry():
    payload = request.json or {}

    telemetry = SensorData(
        device_id=payload.get("device_id"),
        data_type=payload.get("data_type"),
        value=payload.get("value"),
        unit=payload.get("unit"),
    )

    db.session.add(telemetry)
    db.session.commit()

    return jsonify({
        "id": telemetry.id,
        "device_id": telemetry.device_id,
        "data_type": telemetry.data_type,
        "value": telemetry.value,
    }), 201


@bp.route('/telemetry/process', methods=['POST'])
def process_telemetry():
    payload = request.json or {}

    sensor = SensorData.query.get(payload.get("sensor_data_id"))

    if not sensor:
        return jsonify({"error": "Sensor data not found"}), 404

    processed = TelemetryProcessingService.process_raw_sensor(sensor)

    return jsonify({
    "message": "Telemetry processed",
    "result": {
        "id": processed.id,
        "device_id": processed.device_id,
        "raw_sensor_data_id": processed.raw_sensor_data_id,
        "data_type": processed.data_type,
        "raw_value": processed.raw_value,
        "normalized_value": processed.normalized_value,
        "normalized_unit": processed.normalized_unit,
        "status": processed.status,
        "recorded_at": processed.recorded_at.isoformat() if processed.recorded_at else None,
    }
}), 200