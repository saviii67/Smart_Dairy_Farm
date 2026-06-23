"""Farm & Herd Management schemas."""

from marshmallow import Schema, fields, validate


class BreedSchema(Schema):
    """Breed serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=200))
    description = fields.String(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'description', 'created_at', 'updated_at')


class CowSchema(Schema):
    """Cow profile serialization and validation."""

    id = fields.Integer(dump_only=True)
    farm_id = fields.Integer(allow_none=True)
    tag_id = fields.String(required=True, validate=validate.Length(min=1, max=100))
    name = fields.String(allow_none=True)
    breed_id = fields.Integer(allow_none=True)
    birth_date = fields.Date(allow_none=True)
    gender = fields.String(allow_none=True, validate=validate.OneOf(['male', 'female']))
    status = fields.String(default='active', validate=validate.OneOf(['active', 'inactive', 'retired']))
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'farm_id', 'tag_id', 'name', 'breed_id', 'birth_date', 'gender', 'status', 'metadata', 'created_at', 'updated_at')


class BreedingRecordSchema(Schema):
    """Breeding record serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    sire_id = fields.Integer(allow_none=True)
    breeding_date = fields.Date(required=True)
    expected_calving_date = fields.Date(allow_none=True)
    outcome = fields.String(allow_none=True, validate=validate.OneOf(['pending', 'successful', 'failed']))
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'sire_id', 'breeding_date', 'expected_calving_date', 'outcome', 'metadata', 'created_at')


class FarmSchema(Schema):
    """Farm profile serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=255))
    location = fields.String(allow_none=True)
    total_herd_size = fields.Integer(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'location', 'total_herd_size', 'metadata', 'created_at', 'updated_at')
