"""Sensor integration schemas for device registration and ingestion."""

from marshmallow import Schema, fields, validate


class DeviceRegistrationSchema(Schema):
    """Sensor device registration validation."""

    id = fields.Integer(dump_only=True)
    device_id = fields.String(required=True, validate=validate.Length(min=1, max=100))
    device_type = fields.String(required=True, validate=validate.Length(min=1, max=100))
    manufacturer = fields.String(allow_none=True)
    model = fields.String(allow_none=True)
    installed_at = fields.DateTime(allow_none=True)
    last_seen_at = fields.DateTime(allow_none=True)
    herd_asset_id = fields.Integer(allow_none=True)

    class Meta:
        fields = ('id', 'device_id', 'device_type', 'manufacturer', 'model', 'installed_at', 'last_seen_at', 'herd_asset_id')


class SensorIngestionSchema(Schema):
    """Raw sensor ingestion request validation."""

    id = fields.Integer(dump_only=True)
    device_id = fields.String(required=True, validate=validate.Length(min=1, max=100))
    recorded_at = fields.DateTime(required=True)
    data_type = fields.String(required=True, validate=validate.Length(min=1, max=100))
    value = fields.String(required=True, validate=validate.Length(min=1, max=255))
    unit = fields.String(allow_none=True)
    herd_asset_id = fields.Integer(allow_none=True)

    class Meta:
        fields = ('id', 'device_id', 'recorded_at', 'data_type', 'value', 'unit', 'herd_asset_id')


class SensorBatchIngestionSchema(Schema):
    """Batch sensor ingestion request validation."""

    records = fields.List(fields.Nested(SensorIngestionSchema), required=True, validate=validate.Length(min=1))

    class Meta:
        fields = ('records',)
