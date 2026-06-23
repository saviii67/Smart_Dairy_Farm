"""Feeding & Nutrition Management schemas."""

from marshmallow import Schema, fields, validate


class FeedSchema(Schema):
    """Feed library serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=200))
    feed_type = fields.String(required=True)
    cost_per_unit = fields.Float(allow_none=True)
    unit = fields.String(allow_none=True)
    nutrient_profile = fields.Dict(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'feed_type', 'cost_per_unit', 'unit', 'nutrient_profile', 'metadata', 'created_at', 'updated_at')


class RationFormulationSchema(Schema):
    """Ration formulation serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    target_group = fields.String(allow_none=True)
    ingredients = fields.List(fields.Dict(), allow_none=True)
    nutritional_specs = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'target_group', 'ingredients', 'nutritional_specs', 'created_at', 'updated_at')


class FeedScheduleSchema(Schema):
    """Feed scheduling serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    ration_id = fields.Integer(allow_none=True)
    scheduled_date = fields.Date(required=True)
    time_of_day = fields.Time(allow_none=True)
    quantity = fields.Float(required=True)
    status = fields.String(default='scheduled', validate=validate.OneOf(['scheduled', 'dispensed', 'missed']))
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'ration_id', 'scheduled_date', 'time_of_day', 'quantity', 'status', 'metadata', 'created_at')


class FeedConsumptionSchema(Schema):
    """Feed consumption logging serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    schedule_id = fields.Integer(allow_none=True)
    feed_id = fields.Integer(allow_none=True)
    quantity_consumed = fields.Float(required=True)
    recorded_at = fields.DateTime(required=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'schedule_id', 'feed_id', 'quantity_consumed', 'recorded_at', 'metadata', 'created_at')
