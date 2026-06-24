"""Marshmallow schemas for API serialization and request validation."""

from marshmallow import EXCLUDE, Schema, ValidationError, fields, validate


def _schema_instance(schema, *, many=False, partial=False, unknown=EXCLUDE):
    """Return a schema instance from a Schema class or existing instance."""
    if isinstance(schema, Schema):
        schema.many = many
        schema.partial = partial
        schema.unknown = unknown
        return schema
    return schema(many=many, partial=partial, unknown=unknown)


def validate_request(schema, payload, *, many=False, partial=False, unknown=EXCLUDE):
    """Validate and deserialize request payloads with a schema."""
    return _schema_instance(schema, many=many, partial=partial, unknown=unknown).load(payload or {})


def serialize_response(schema, data, *, many=False):
    """Serialize model instances or dictionaries for API responses."""
    return _schema_instance(schema, many=many).dump(data)


def validation_error_response(error):
    """Return a compact error payload for Marshmallow validation failures."""
    messages = error.messages if isinstance(error, ValidationError) else error
    return {'errors': messages}


__all__ = [
    'Schema',
    'ValidationError',
    'fields',
    'validate',
    'validate_request',
    'serialize_response',
    'validation_error_response',
]
