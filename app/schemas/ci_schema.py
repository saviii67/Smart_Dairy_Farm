"""Tests and continuous integration schemas."""

from marshmallow import Schema, fields, validate


RUN_STATUS_VALUES = ('queued', 'running', 'passed', 'failed', 'cancelled')
OUTCOME_VALUES = ('passed', 'failed', 'skipped')


class PipelineDefinitionSchema(Schema):
    """Pipeline definition serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    description = fields.String(allow_none=True)
    repository = fields.String(allow_none=True)
    branch = fields.String(allow_none=True)
    config = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'description', 'repository', 'branch', 'config', 'created_at')


class PipelineRunSchema(Schema):
    """Pipeline run serialization and validation."""

    id = fields.Integer(dump_only=True)
    pipeline_id = fields.Integer(required=True)
    triggered_by = fields.String(allow_none=True)
    commit = fields.String(allow_none=True)
    status = fields.String(load_default='running', validate=validate.OneOf(RUN_STATUS_VALUES))
    started_at = fields.DateTime(required=True)
    completed_at = fields.DateTime(allow_none=True)
    duration_seconds = fields.Float(allow_none=True)
    metadata = fields.Dict(allow_none=True)

    class Meta:
        fields = ('id', 'pipeline_id', 'triggered_by', 'commit', 'status', 'started_at', 'completed_at', 'duration_seconds', 'metadata')


class PipelineStageSchema(Schema):
    """Pipeline stage serialization and validation."""

    id = fields.Integer(dump_only=True)
    pipeline_id = fields.Integer(required=True)
    name = fields.String(required=True)
    order = fields.Integer(load_default=0)
    jobs = fields.List(fields.Dict(), allow_none=True)
    timeout_seconds = fields.Integer(allow_none=True)

    class Meta:
        fields = ('id', 'pipeline_id', 'name', 'order', 'jobs', 'timeout_seconds')


class BuildArtifactSchema(Schema):
    """Build artifact serialization and validation."""

    id = fields.Integer(dump_only=True)
    pipeline_run_id = fields.Integer(allow_none=True)
    name = fields.String(required=True)
    artifact_type = fields.String(allow_none=True)
    location = fields.String(allow_none=True)
    size_bytes = fields.Integer(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'pipeline_run_id', 'name', 'artifact_type', 'location', 'size_bytes', 'metadata', 'created_at')


class QualityGateSchema(Schema):
    """Quality gate serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    min_coverage = fields.Float(allow_none=True, validate=validate.Range(min=0, max=100))
    require_tests_passed = fields.Boolean(load_default=True)
    require_lint = fields.Boolean(load_default=False)
    require_static_analysis = fields.Boolean(load_default=False)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'min_coverage', 'require_tests_passed', 'require_lint', 'require_static_analysis', 'created_at')


class TestSuiteSchema(Schema):
    """Test suite serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    description = fields.String(allow_none=True)
    suite_type = fields.String(load_default='unit', validate=validate.OneOf(('unit', 'integration', 'e2e')))
    tags = fields.List(fields.String(), allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'description', 'suite_type', 'tags', 'created_by_id', 'created_at', 'updated_at')


class TestCaseSchema(Schema):
    """Test case serialization and validation."""

    id = fields.Integer(dump_only=True)
    suite_id = fields.Integer(required=True)
    name = fields.String(required=True)
    description = fields.String(allow_none=True)
    case_type = fields.String(load_default='unit')
    labels = fields.List(fields.String(), allow_none=True)
    priority = fields.String(allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'suite_id', 'name', 'description', 'case_type', 'labels', 'priority', 'created_by_id', 'created_at')


class TestRunSchema(Schema):
    """Test run serialization and validation."""

    id = fields.Integer(dump_only=True)
    suite_id = fields.Integer(allow_none=True)
    initiated_by_id = fields.Integer(allow_none=True)
    started_at = fields.DateTime(required=True)
    completed_at = fields.DateTime(allow_none=True)
    status = fields.String(load_default='running', validate=validate.OneOf(RUN_STATUS_VALUES))
    total_cases = fields.Integer(allow_none=True)
    passed = fields.Integer(allow_none=True)
    failed = fields.Integer(allow_none=True)
    duration_seconds = fields.Float(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'suite_id', 'initiated_by_id', 'started_at', 'completed_at', 'status', 'total_cases', 'passed', 'failed', 'duration_seconds', 'metadata', 'created_at')


class TestResultSchema(Schema):
    """Test result serialization and validation."""

    id = fields.Integer(dump_only=True)
    run_id = fields.Integer(required=True)
    case_id = fields.Integer(required=True)
    outcome = fields.String(required=True, validate=validate.OneOf(OUTCOME_VALUES))
    error_message = fields.String(allow_none=True)
    traceback = fields.String(allow_none=True)
    started_at = fields.DateTime(allow_none=True)
    completed_at = fields.DateTime(allow_none=True)
    duration_seconds = fields.Float(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'run_id', 'case_id', 'outcome', 'error_message', 'traceback', 'started_at', 'completed_at', 'duration_seconds', 'metadata', 'created_at')


class CoverageReportSchema(Schema):
    """Coverage report serialization and validation."""

    id = fields.Integer(dump_only=True)
    run_id = fields.Integer(allow_none=True)
    total_lines = fields.Integer(allow_none=True)
    covered_lines = fields.Integer(allow_none=True)
    coverage_percent = fields.Float(allow_none=True, validate=validate.Range(min=0, max=100))
    report_json = fields.Dict(allow_none=True)
    generated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'run_id', 'total_lines', 'covered_lines', 'coverage_percent', 'report_json', 'generated_at')
