"""Milking & Production Management schemas."""

from marshmallow import Schema, fields, validate


class MilkingSessionSchema(Schema):
    """Milking session serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    session_date = fields.Date(required=True)
    start_time = fields.Time(required=True)
    end_time = fields.Time(allow_none=True)
    duration_minutes = fields.Integer(allow_none=True)
    yield_liters = fields.Float(allow_none=True)
    status = fields.String(default='completed', validate=validate.OneOf(['in-progress', 'completed', 'failed']))
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'session_date', 'start_time', 'end_time', 'duration_minutes', 'yield_liters', 'status', 'metadata', 'created_at', 'updated_at')


class MilkQualitySchema(Schema):
    """Milk quality metrics serialization and validation."""

    id = fields.Integer(dump_only=True)
    session_id = fields.Integer(allow_none=True)
    cow_id = fields.Integer(required=True)
    somatic_cell_count = fields.Float(allow_none=True)
    bacteria_count = fields.Float(allow_none=True)
    temperature = fields.Float(allow_none=True)
    ph_level = fields.Float(allow_none=True)
    recorded_at = fields.DateTime(required=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'session_id', 'cow_id', 'somatic_cell_count', 'bacteria_count', 'temperature', 'ph_level', 'recorded_at', 'metadata', 'created_at')


class ProductionRecordSchema(Schema):
    """Production record serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    production_date = fields.Date(required=True)
    total_yield = fields.Float(allow_none=True)
    quality_score = fields.Float(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'production_date', 'total_yield', 'quality_score', 'metadata', 'created_at')
