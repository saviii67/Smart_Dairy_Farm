"""Telemetry and Sensor Data schemas."""

from marshmallow import Schema, fields, validate


class SensorDataSchema(Schema):
    """Raw sensor data serialization and validation."""

    id = fields.Integer(dump_only=True)
    device_id = fields.Integer(required=True)
    sensor_type = fields.String(required=True, validate=validate.Length(min=1, max=100))
    value = fields.Float(allow_none=True)
    unit = fields.String(allow_none=True)
    recorded_at = fields.DateTime(required=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'device_id', 'sensor_type', 'value', 'unit', 'recorded_at', 'metadata', 'created_at')


class ProcessedTelemetrySchema(Schema):
    """Processed telemetry data serialization and validation."""

    id = fields.Integer(dump_only=True)
    raw_data_id = fields.Integer(allow_none=True)
    device_id = fields.Integer(required=True)
    metric_type = fields.String(required=True)
    aggregated_value = fields.Float(allow_none=True)
    confidence = fields.Float(allow_none=True)
    period_start = fields.DateTime(required=True)
    period_end = fields.DateTime(required=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'raw_data_id', 'device_id', 'metric_type', 'aggregated_value', 'confidence', 'period_start', 'period_end', 'metadata', 'created_at')


class DeviceSchema(Schema):
    """IoT device serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    device_type = fields.String(required=True)
    location = fields.String(allow_none=True)
    status = fields.String(default='active')
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'device_type', 'location', 'status', 'metadata', 'created_at', 'updated_at')
