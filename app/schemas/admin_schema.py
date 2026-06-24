"""Admin, configuration, and audit schemas."""

from marshmallow import Schema, fields, validate


AUDIT_STATUS_VALUES = ('success', 'failure', 'warning')
SESSION_STATUS_VALUES = ('success', 'failure', 'expired', 'revoked')


class SystemSettingSchema(Schema):
    """System setting serialization and validation."""

    id = fields.Integer(dump_only=True)
    key = fields.String(required=True, validate=validate.Length(min=1, max=200))
    value = fields.String(allow_none=True)
    description = fields.String(allow_none=True)
    category = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    active = fields.Boolean(load_default=True)
    updated_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'key', 'value', 'description', 'category', 'metadata', 'active', 'updated_by_id', 'created_at', 'updated_at')


class ConfigurationChangeSchema(Schema):
    """Configuration change serialization and validation."""

    id = fields.Integer(dump_only=True)
    setting_key = fields.String(required=True)
    old_value = fields.String(allow_none=True)
    new_value = fields.String(allow_none=True)
    changed_by_id = fields.Integer(allow_none=True)
    change_reason = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'setting_key', 'old_value', 'new_value', 'changed_by_id', 'change_reason', 'metadata', 'created_at')


class AuditLogSchema(Schema):
    """Audit log serialization and validation."""

    id = fields.Integer(dump_only=True)
    event_type = fields.String(required=True)
    user_id = fields.Integer(allow_none=True)
    actor = fields.String(allow_none=True)
    target_type = fields.String(allow_none=True)
    target_id = fields.Integer(allow_none=True)
    action = fields.String(required=True)
    status = fields.String(required=True, validate=validate.OneOf(AUDIT_STATUS_VALUES))
    message = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    source_ip = fields.String(allow_none=True)
    user_agent = fields.String(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'event_type', 'user_id', 'actor', 'target_type', 'target_id', 'action', 'status', 'message', 'metadata', 'source_ip', 'user_agent', 'created_at')


class SessionEventSchema(Schema):
    """Session event serialization and validation."""

    id = fields.Integer(dump_only=True)
    user_id = fields.Integer(allow_none=True)
    session_id = fields.String(allow_none=True)
    event = fields.String(required=True)
    status = fields.String(allow_none=True, validate=validate.OneOf(SESSION_STATUS_VALUES))
    source_ip = fields.String(allow_none=True)
    user_agent = fields.String(allow_none=True)
    message = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'user_id', 'session_id', 'event', 'status', 'source_ip', 'user_agent', 'message', 'metadata', 'created_at')
