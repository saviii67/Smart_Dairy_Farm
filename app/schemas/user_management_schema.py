"""User and role management schemas."""

from marshmallow import Schema, fields, validate


ROLE_VALUES = (
    'farm_owner',
    'farm_manager',
    'worker',
    'veterinarian',
    'ai_technician',
    'milk_collection_agent',
    'auditor',
    'government_officer',
)


class UserSchema(Schema):
    """User serialization and administration validation."""

    id = fields.Integer(dump_only=True)
    email = fields.Email(required=True)
    role = fields.String(required=True, validate=validate.OneOf(ROLE_VALUES))
    active = fields.Boolean(load_default=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'email', 'role', 'active', 'created_at')


class UserCreateSchema(UserSchema):
    """User creation validation."""

    password = fields.String(required=True, load_only=True, validate=validate.Length(min=8))

    class Meta:
        fields = ('id', 'email', 'password', 'role', 'active', 'created_at')


class RoleSchema(Schema):
    """Role serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=80))
    description = fields.String(allow_none=True, validate=validate.Length(max=255))

    class Meta:
        fields = ('id', 'name', 'description')


class UserRoleSchema(Schema):
    """Additional user role assignment serialization and validation."""

    id = fields.Integer(dump_only=True)
    user_id = fields.Integer(required=True)
    role_id = fields.Integer(required=True)

    class Meta:
        fields = ('id', 'user_id', 'role_id')
