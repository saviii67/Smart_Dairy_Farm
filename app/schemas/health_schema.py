"""Health & Veterinary Module schemas."""

from marshmallow import Schema, fields, validate


class HealthEventSchema(Schema):
    """Health event serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    event_type = fields.String(required=True)
    description = fields.String(allow_none=True)
    severity = fields.String(allow_none=True, validate=validate.OneOf(['low', 'medium', 'high', 'critical']))
    recorded_at = fields.DateTime(required=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'event_type', 'description', 'severity', 'recorded_at', 'metadata', 'created_at')


class VaccinationRecordSchema(Schema):
    """Vaccination record serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    vaccine_name = fields.String(required=True)
    vaccination_date = fields.Date(required=True)
    next_due_date = fields.Date(allow_none=True)
    administered_by = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'vaccine_name', 'vaccination_date', 'next_due_date', 'administered_by', 'metadata', 'created_at')


class TreatmentRecordSchema(Schema):
    """Treatment record serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    disease_id = fields.Integer(allow_none=True)
    treatment_type = fields.String(required=True)
    start_date = fields.Date(required=True)
    end_date = fields.Date(allow_none=True)
    outcome = fields.String(allow_none=True, validate=validate.OneOf(['cured', 'ongoing', 'failed']))
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'disease_id', 'treatment_type', 'start_date', 'end_date', 'outcome', 'metadata', 'created_at')


class VeterinaryVisitSchema(Schema):
    """Veterinary visit serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    visit_date = fields.Date(required=True)
    veterinarian_name = fields.String(allow_none=True)
    purpose = fields.String(allow_none=True)
    findings = fields.String(allow_none=True)
    recommendations = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'visit_date', 'veterinarian_name', 'purpose', 'findings', 'recommendations', 'metadata', 'created_at')


class DiseaseSchema(Schema):
    """Disease reference serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    description = fields.String(allow_none=True)
    symptoms = fields.List(fields.String(), allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'description', 'symptoms', 'metadata', 'created_at')
