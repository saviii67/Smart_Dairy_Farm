"""Integrations and public API schemas."""

from marshmallow import Schema, fields, validate


HTTP_METHODS = ('GET', 'POST', 'PUT', 'PATCH', 'DELETE')
JOB_STATUS_VALUES = ('pending', 'running', 'completed', 'failed', 'retrying')


class ApiClientSchema(Schema):
    """API client serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=200))
    description = fields.String(allow_none=True)
    client_type = fields.String(allow_none=True)
    contact_email = fields.Email(allow_none=True)
    active = fields.Boolean(load_default=True)
    configuration = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'description', 'client_type', 'contact_email', 'active', 'configuration', 'created_at', 'updated_at')


class ApiKeySchema(Schema):
    """API key serialization and validation."""

    id = fields.Integer(dump_only=True)
    client_id = fields.Integer(required=True)
    key = fields.String(required=True, load_only=True)
    secret = fields.String(load_only=True, allow_none=True)
    active = fields.Boolean(load_default=True)
    expires_at = fields.DateTime(allow_none=True)
    permissions = fields.List(fields.String(), allow_none=True)
    usage_count = fields.Integer(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'client_id', 'key', 'secret', 'active', 'expires_at', 'permissions', 'usage_count', 'created_at', 'updated_at')


class IntegrationSchema(Schema):
    """External integration serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=200))
    integration_type = fields.String(required=True)
    provider = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    active = fields.Boolean(load_default=True)
    config = fields.Dict(allow_none=True)
    last_synced_at = fields.DateTime(allow_none=True)
    status = fields.String(allow_none=True)
    notes = fields.String(allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'integration_type', 'provider', 'metadata', 'active', 'config', 'last_synced_at', 'status', 'notes', 'created_by_id', 'created_at', 'updated_at')


class SyncJobSchema(Schema):
    """Sync job serialization and validation."""

    id = fields.Integer(dump_only=True)
    integration_id = fields.Integer(required=True)
    external_reference = fields.String(allow_none=True)
    job_type = fields.String(required=True)
    status = fields.String(load_default='pending', validate=validate.OneOf(JOB_STATUS_VALUES))
    payload = fields.Dict(allow_none=True)
    attempt_count = fields.Integer(load_default=0)
    last_attempt_at = fields.DateTime(allow_none=True)
    next_retry_at = fields.DateTime(allow_none=True)
    error_message = fields.String(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'integration_id', 'external_reference', 'job_type', 'status', 'payload', 'attempt_count', 'last_attempt_at', 'next_retry_at', 'error_message', 'created_at', 'updated_at')


class WebhookSchema(Schema):
    """Webhook endpoint serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=200))
    target_url = fields.Url(required=True)
    event_types = fields.List(fields.String(), allow_none=True)
    secret = fields.String(load_only=True, allow_none=True)
    active = fields.Boolean(load_default=True)
    last_delivery_at = fields.DateTime(allow_none=True)
    last_delivery_status = fields.String(allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'target_url', 'event_types', 'secret', 'active', 'last_delivery_at', 'last_delivery_status', 'created_by_id', 'created_at', 'updated_at')


class IntegrationLogSchema(Schema):
    """Integration log serialization and validation."""

    id = fields.Integer(dump_only=True)
    integration_id = fields.Integer(allow_none=True)
    event_type = fields.String(required=True)
    status = fields.String(required=True)
    message = fields.String(allow_none=True)
    meta = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'integration_id', 'event_type', 'status', 'message', 'meta', 'created_at')


class IncomingWebhookSchema(Schema):
    """Incoming webhook request validation."""

    event_type = fields.String(required=True)
    payload = fields.Dict(required=True)
    source = fields.String(allow_none=True)
    occurred_at = fields.DateTime(allow_none=True)

    class Meta:
        fields = ('event_type', 'payload', 'source', 'occurred_at')
