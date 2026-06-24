"""Reporting and exporting schemas."""

from marshmallow import Schema, fields, validate


STATUS_VALUES = ('pending', 'running', 'completed', 'failed', 'cancelled')
EXPORT_FORMATS = ('csv', 'pdf', 'xlsx', 'json')
SCHEDULE_FREQUENCIES = ('daily', 'weekly', 'monthly', 'quarterly', 'yearly')


class ReportTemplateSchema(Schema):
    """Report template serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=200))
    report_type = fields.String(required=True, validate=validate.Length(min=1, max=100))
    description = fields.String(allow_none=True)
    configuration = fields.Dict(allow_none=True)
    default_format = fields.String(load_default='csv', validate=validate.OneOf(EXPORT_FORMATS))
    active = fields.Boolean(load_default=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'report_type', 'description', 'configuration', 'default_format', 'active', 'created_by_id', 'created_at', 'updated_at')


class ReportSchema(Schema):
    """Report serialization and validation."""

    id = fields.Integer(dump_only=True)
    report_type = fields.String(required=True, validate=validate.Length(min=1, max=100))
    name = fields.String(required=True, validate=validate.Length(min=1, max=200))
    description = fields.String(allow_none=True)
    status = fields.String(load_default='pending', validate=validate.OneOf(STATUS_VALUES))
    report_period = fields.String(allow_none=True)
    period_start = fields.Date(allow_none=True)
    period_end = fields.Date(allow_none=True)
    parameters = fields.Dict(allow_none=True)
    summary_data = fields.Dict(allow_none=True)
    detailed_data = fields.Dict(allow_none=True)
    template_id = fields.Integer(allow_none=True)
    generated_by_id = fields.Integer(allow_none=True)
    generated_at = fields.DateTime(allow_none=True)
    completed_at = fields.DateTime(allow_none=True)
    error_message = fields.String(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'report_type', 'name', 'description', 'status', 'report_period', 'period_start', 'period_end', 'parameters', 'summary_data', 'detailed_data', 'template_id', 'generated_by_id', 'generated_at', 'completed_at', 'error_message', 'created_at', 'updated_at')


class ExportJobSchema(Schema):
    """Export job serialization and validation."""

    id = fields.Integer(dump_only=True)
    report_id = fields.Integer(required=True)
    export_format = fields.String(required=True, validate=validate.OneOf(EXPORT_FORMATS))
    file_name = fields.String(required=True, validate=validate.Length(min=1, max=255))
    storage_path = fields.String(allow_none=True)
    file_url = fields.Url(allow_none=True)
    status = fields.String(load_default='pending', validate=validate.OneOf(STATUS_VALUES))
    metadata = fields.Dict(allow_none=True)
    error_message = fields.String(allow_none=True)
    started_at = fields.DateTime(allow_none=True)
    completed_at = fields.DateTime(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'report_id', 'export_format', 'file_name', 'storage_path', 'file_url', 'status', 'metadata', 'error_message', 'started_at', 'completed_at', 'created_at', 'updated_at')


class ScheduledReportSchema(Schema):
    """Scheduled report serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=200))
    template_id = fields.Integer(allow_none=True)
    schedule_frequency = fields.String(load_default='daily', validate=validate.OneOf(SCHEDULE_FREQUENCIES))
    schedule_settings = fields.Dict(allow_none=True)
    next_run_at = fields.DateTime(allow_none=True)
    last_run_at = fields.DateTime(allow_none=True)
    active = fields.Boolean(load_default=True)
    recipient_emails = fields.List(fields.Email(), allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    last_run_status = fields.String(allow_none=True)
    last_run_message = fields.String(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'template_id', 'schedule_frequency', 'schedule_settings', 'next_run_at', 'last_run_at', 'active', 'recipient_emails', 'created_by_id', 'last_run_status', 'last_run_message', 'created_at', 'updated_at')
