"""Authentication and authorization schemas."""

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


class LoginRequestSchema(Schema):
    """Login request validation."""

    email = fields.Email(required=True)
    password = fields.String(required=True, load_only=True, validate=validate.Length(min=1))
    remember = fields.Boolean(load_default=False)

    class Meta:
        fields = ('email', 'password', 'remember')


class RegistrationRequestSchema(Schema):
    """Registration request validation."""

    email = fields.Email(required=True)
    password = fields.String(required=True, load_only=True, validate=validate.Length(min=8))
    role = fields.String(required=True, validate=validate.OneOf(ROLE_VALUES))

    class Meta:
        fields = ('email', 'password', 'role')


class PasswordChangeRequestSchema(Schema):
    """Password change request validation."""

    current_password = fields.String(required=True, load_only=True)
    new_password = fields.String(required=True, load_only=True, validate=validate.Length(min=8))

    class Meta:
        fields = ('current_password', 'new_password')


class AuthUserSchema(Schema):
    """Authenticated user serialization."""

    id = fields.Integer(dump_only=True)
    email = fields.Email(required=True)
    role = fields.String(required=True, validate=validate.OneOf(ROLE_VALUES))
    active = fields.Boolean(load_default=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'email', 'role', 'active', 'created_at')
