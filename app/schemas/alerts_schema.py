"""Alerts & Notification Engine schemas."""

from marshmallow import Schema, fields, validate


class AlertRuleSchema(Schema):
    """Alert rule serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=200))
    trigger_condition = fields.String(required=True)
    threshold_value = fields.Float(allow_none=True)
    enabled = fields.Boolean(default=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'trigger_condition', 'threshold_value', 'enabled', 'metadata', 'created_at', 'updated_at')


class AlertSchema(Schema):
    """Alert serialization and validation."""

    id = fields.Integer(dump_only=True)
    rule_id = fields.Integer(allow_none=True)
    alert_type = fields.String(required=True)
    title = fields.String(required=True)
    message = fields.String(allow_none=True)
    severity = fields.String(default='medium', validate=validate.OneOf(['low', 'medium', 'high', 'critical']))
    status = fields.String(default='active', validate=validate.OneOf(['active', 'acknowledged', 'resolved']))
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'rule_id', 'alert_type', 'title', 'message', 'severity', 'status', 'created_at', 'updated_at')


class NotificationSchema(Schema):
    """Notification delivery serialization and validation."""

    id = fields.Integer(dump_only=True)
    alert_id = fields.Integer(required=True)
    recipient = fields.String(required=True)
    channel = fields.String(required=True, validate=validate.OneOf(['email', 'sms', 'push', 'in-app']))
    message = fields.String(allow_none=True)
    status = fields.String(default='pending', validate=validate.OneOf(['pending', 'sent', 'failed']))
    sent_at = fields.DateTime(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'alert_id', 'recipient', 'channel', 'message', 'status', 'sent_at', 'created_at')


class EscalationPolicySchema(Schema):
    """Escalation policy serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    trigger_severity = fields.String(allow_none=True)
    escalation_steps = fields.List(fields.Dict(), allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'trigger_severity', 'escalation_steps', 'metadata', 'created_at')


class AlertHistorySchema(Schema):
    """Alert history tracking serialization and validation."""

    id = fields.Integer(dump_only=True)
    alert_id = fields.Integer(required=True)
    event = fields.String(required=True)
    changed_at = fields.DateTime(required=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'alert_id', 'event', 'changed_at', 'metadata', 'created_at')
