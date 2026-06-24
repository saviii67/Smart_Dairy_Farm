"""Documentation and user guide schemas."""

from marshmallow import Schema, fields, validate


HTTP_METHODS = ('GET', 'POST', 'PUT', 'PATCH', 'DELETE')
SEVERITY_VALUES = ('low', 'medium', 'high', 'critical')


class DocumentSchema(Schema):
    """Document serialization and validation."""

    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=1, max=255))
    slug = fields.String(required=True, validate=validate.Length(min=1, max=255))
    category = fields.String(required=True)
    subtype = fields.String(allow_none=True)
    content = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    version = fields.String(allow_none=True)
    published = fields.Boolean(load_default=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'title', 'slug', 'category', 'subtype', 'content', 'metadata', 'version', 'published', 'created_by_id', 'created_at', 'updated_at')


class APIReferenceSchema(Schema):
    """API reference serialization and validation."""

    id = fields.Integer(dump_only=True)
    endpoint = fields.String(required=True)
    method = fields.String(required=True, validate=validate.OneOf(HTTP_METHODS))
    summary = fields.String(allow_none=True)
    request_example = fields.String(allow_none=True)
    response_example = fields.String(allow_none=True)
    authentication = fields.String(allow_none=True)
    error_codes = fields.Dict(allow_none=True)
    version = fields.String(allow_none=True)
    tags = fields.List(fields.String(), allow_none=True)
    published = fields.Boolean(load_default=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'endpoint', 'method', 'summary', 'request_example', 'response_example', 'authentication', 'error_codes', 'version', 'tags', 'published', 'created_at', 'updated_at')


class UserGuideSchema(Schema):
    """User guide serialization and validation."""

    id = fields.Integer(dump_only=True)
    title = fields.String(required=True)
    slug = fields.String(required=True)
    role = fields.String(allow_none=True)
    summary = fields.String(allow_none=True)
    content = fields.String(allow_none=True)
    tags = fields.List(fields.String(), allow_none=True)
    published = fields.Boolean(load_default=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'title', 'slug', 'role', 'summary', 'content', 'tags', 'published', 'created_by_id', 'created_at', 'updated_at')


class OnboardingGuideSchema(Schema):
    """Onboarding guide serialization and validation."""

    id = fields.Integer(dump_only=True)
    title = fields.String(required=True)
    slug = fields.String(required=True)
    audience = fields.String(allow_none=True)
    summary = fields.String(allow_none=True)
    steps = fields.List(fields.Dict(), allow_none=True)
    related_guides = fields.List(fields.String(), allow_none=True)
    published = fields.Boolean(load_default=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'title', 'slug', 'audience', 'summary', 'steps', 'related_guides', 'published', 'created_by_id', 'created_at', 'updated_at')


class TroubleshootingGuideSchema(Schema):
    """Troubleshooting guide serialization and validation."""

    id = fields.Integer(dump_only=True)
    title = fields.String(required=True)
    slug = fields.String(required=True)
    problem = fields.String(allow_none=True)
    solution = fields.String(allow_none=True)
    steps = fields.List(fields.Dict(), allow_none=True)
    severity = fields.String(allow_none=True, validate=validate.OneOf(SEVERITY_VALUES))
    published = fields.Boolean(load_default=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'title', 'slug', 'problem', 'solution', 'steps', 'severity', 'published', 'created_at', 'updated_at')


class FAQEntrySchema(Schema):
    """FAQ entry serialization and validation."""

    id = fields.Integer(dump_only=True)
    question = fields.String(required=True)
    answer = fields.String(required=True)
    category = fields.String(allow_none=True)
    tags = fields.List(fields.String(), allow_none=True)
    published = fields.Boolean(load_default=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'question', 'answer', 'category', 'tags', 'published', 'created_at', 'updated_at')
