"""Backups, migrations, deployment, and operations schemas."""

from marshmallow import Schema, fields, validate


STATUS_VALUES = ('pending', 'running', 'completed', 'failed', 'deployed', 'applied')
LOG_LEVELS = ('debug', 'info', 'warning', 'error', 'critical')


class MigrationRecordSchema(Schema):
    """Migration record serialization and validation."""

    id = fields.Integer(dump_only=True)
    revision = fields.String(required=True)
    description = fields.String(allow_none=True)
    applied_at = fields.DateTime(required=True)
    applied_by = fields.String(allow_none=True)
    status = fields.String(load_default='applied')
    direction = fields.String(load_default='upgrade', validate=validate.OneOf(('upgrade', 'downgrade')))
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'revision', 'description', 'applied_at', 'applied_by', 'status', 'direction', 'metadata', 'created_at')


class BackupRecordSchema(Schema):
    """Backup record serialization and validation."""

    id = fields.Integer(dump_only=True)
    backup_type = fields.String(required=True, validate=validate.OneOf(('full', 'incremental')))
    started_at = fields.DateTime(required=True)
    completed_at = fields.DateTime(allow_none=True)
    status = fields.String(load_default='pending', validate=validate.OneOf(STATUS_VALUES))
    storage_location = fields.String(allow_none=True)
    file_name = fields.String(allow_none=True)
    size_bytes = fields.Integer(allow_none=True)
    checksum = fields.String(allow_none=True)
    encrypted = fields.Boolean(load_default=False)
    retention_until = fields.DateTime(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    initiated_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'backup_type', 'started_at', 'completed_at', 'status', 'storage_location', 'file_name', 'size_bytes', 'checksum', 'encrypted', 'retention_until', 'metadata', 'initiated_by_id', 'created_at')


class RestoreRecordSchema(Schema):
    """Restore record serialization and validation."""

    id = fields.Integer(dump_only=True)
    backup_id = fields.Integer(required=True)
    started_at = fields.DateTime(required=True)
    completed_at = fields.DateTime(allow_none=True)
    status = fields.String(load_default='pending', validate=validate.OneOf(STATUS_VALUES))
    verified = fields.Boolean(load_default=False)
    verification_message = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    initiated_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'backup_id', 'started_at', 'completed_at', 'status', 'verified', 'verification_message', 'metadata', 'initiated_by_id', 'created_at')


class DeploymentRecordSchema(Schema):
    """Deployment record serialization and validation."""

    id = fields.Integer(dump_only=True)
    version = fields.String(required=True)
    deployed_at = fields.DateTime(required=True)
    deployed_by = fields.String(allow_none=True)
    status = fields.String(load_default='deployed')
    notes = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'version', 'deployed_at', 'deployed_by', 'status', 'notes', 'metadata', 'created_at')


class EnvironmentConfigSchema(Schema):
    """Environment configuration serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    description = fields.String(allow_none=True)
    variables = fields.Dict(allow_none=True)
    profile = fields.String(allow_none=True, validate=validate.OneOf(('development', 'testing', 'production')))
    active = fields.Boolean(load_default=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'description', 'variables', 'profile', 'active', 'created_by_id', 'created_at', 'updated_at')


class ScheduledJobSchema(Schema):
    """Scheduled job serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    job_type = fields.String(required=True)
    schedule = fields.String(allow_none=True)
    enabled = fields.Boolean(load_default=True)
    last_run_at = fields.DateTime(allow_none=True)
    next_run_at = fields.DateTime(allow_none=True)
    retry_policy = fields.Dict(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'job_type', 'schedule', 'enabled', 'last_run_at', 'next_run_at', 'retry_policy', 'metadata', 'created_by_id', 'created_at', 'updated_at')


class JobExecutionSchema(Schema):
    """Job execution serialization and validation."""

    id = fields.Integer(dump_only=True)
    job_id = fields.Integer(required=True)
    started_at = fields.DateTime(required=True)
    completed_at = fields.DateTime(allow_none=True)
    status = fields.String(load_default='running', validate=validate.OneOf(STATUS_VALUES))
    exit_code = fields.Integer(allow_none=True)
    runtime_seconds = fields.Float(allow_none=True)
    logs = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'job_id', 'started_at', 'completed_at', 'status', 'exit_code', 'runtime_seconds', 'logs', 'metadata', 'created_at')


class ServiceMonitorSchema(Schema):
    """Service monitor serialization and validation."""

    id = fields.Integer(dump_only=True)
    service_name = fields.String(required=True)
    status = fields.String(required=True)
    cpu_percent = fields.Float(allow_none=True)
    memory_percent = fields.Float(allow_none=True)
    disk_percent = fields.Float(allow_none=True)
    details = fields.Dict(allow_none=True)
    recorded_at = fields.DateTime(required=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'service_name', 'status', 'cpu_percent', 'memory_percent', 'disk_percent', 'details', 'recorded_at', 'created_at', 'updated_at')


class SystemHealthCheckSchema(Schema):
    """System health check serialization and validation."""

    id = fields.Integer(dump_only=True)
    component = fields.String(required=True)
    status = fields.String(required=True)
    details = fields.Dict(allow_none=True)
    checked_at = fields.DateTime(required=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'component', 'status', 'details', 'checked_at', 'created_at', 'updated_at')


class SystemLogSchema(Schema):
    """System log serialization and validation."""

    id = fields.Integer(dump_only=True)
    log_type = fields.String(required=True)
    level = fields.String(load_default='info', validate=validate.OneOf(LOG_LEVELS))
    message = fields.String(required=True)
    source = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'log_type', 'level', 'message', 'source', 'metadata', 'created_at')
