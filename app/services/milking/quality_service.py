from datetime import datetime

from ...extensions import db
from ...models.milk_quality import MilkQuality
from ...models.milking_session import MilkingSession
from ...models.device import Device


class MilkQualityService:
    """Service for managing milk quality parameters."""

    QUALITY_PARAMETERS = ('fat_percentage', 'protein_percentage', 'lactose_percentage', 'snf_percentage', 'density')
    QUALITY_STATUSES = ('normal', 'flag', 'error')

    VALID_PARAMETER_RANGES = {
        'fat_percentage': (2.0, 6.0),
        'protein_percentage': (2.8, 4.0),
        'lactose_percentage': (4.0, 5.5),
        'snf_percentage': (8.0, 10.0),
        'density': (1.025, 1.035),
    }

    @staticmethod
    def validate_parameters(parameters: dict):
        """Validate milk quality parameter values against expected ranges."""

        validated = {}
        errors = []

        for param, value in parameters.items():
            if param not in MilkQualityService.QUALITY_PARAMETERS:
                continue

            if value is None:
                continue

            try:
                numeric_value = float(value)
                validated[param] = numeric_value

                if param in MilkQualityService.VALID_PARAMETER_RANGES:
                    min_val, max_val = MilkQualityService.VALID_PARAMETER_RANGES[param]
                    if not (min_val <= numeric_value <= max_val):
                        errors.append(
                            f'{param} value {numeric_value} is outside expected range {min_val}-{max_val}. '
                            'Quality may be flagged.',
                        )
            except (ValueError, TypeError) as exc:
                errors.append(f'{param} must be numeric. Received: {value}')

        return validated, errors

    @classmethod
    def record_quality(
        cls,
        milking_session_id: int,
        device_id: int | None = None,
        parameters: dict | None = None,
        processed_telemetry_id: int | None = None,
        notes: str | None = None,
    ):
        """Record milk quality parameters for a milking session."""

        session = MilkingSession.query.get(milking_session_id)
        if not session:
            raise ValueError(f'MilkingSession with id {milking_session_id} not found.')

        if device_id:
            device = Device.query.get(device_id)
            if not device:
                raise ValueError(f'Device with id {device_id} not found.')

        parameters = parameters or {}
        validated_params, validation_errors = cls.validate_parameters(parameters)

        quality_status = 'normal'
        if validation_errors:
            quality_status = 'flag'

        quality = MilkQuality(
            milking_session_id=milking_session_id,
            device_id=device_id,
            processed_telemetry_id=processed_telemetry_id,
            recorded_at=datetime.utcnow(),
            fat_percentage=validated_params.get('fat_percentage'),
            protein_percentage=validated_params.get('protein_percentage'),
            lactose_percentage=validated_params.get('lactose_percentage'),
            snf_percentage=validated_params.get('snf_percentage'),
            density=validated_params.get('density'),
            quality_status=quality_status,
            notes=notes,
        )

        db.session.add(quality)
        db.session.commit()
        return quality, validation_errors

    @classmethod
    def get_quality_for_session(cls, milking_session_id: int):
        """Retrieve quality records for a milking session."""
        return MilkQuality.query.filter_by(milking_session_id=milking_session_id).all()

    @classmethod
    def get_flagged_quality(cls, from_date: datetime | None = None, to_date: datetime | None = None):
        """Retrieve quality records that have been flagged as out-of-range."""

        query = MilkQuality.query.filter(MilkQuality.quality_status.in_(['flag', 'error']))

        if from_date:
            query = query.filter(MilkQuality.recorded_at >= from_date)

        if to_date:
            query = query.filter(MilkQuality.recorded_at <= to_date)

        return query.order_by(MilkQuality.recorded_at.desc()).all()

    @classmethod
    def update_quality(cls, quality_id: int, **kwargs):
        """Update quality record with new values or status."""

        quality = MilkQuality.query.get(quality_id)
        if not quality:
            raise ValueError(f'MilkQuality with id {quality_id} not found.')

        allowed_fields = ['fat_percentage', 'protein_percentage', 'lactose_percentage', 'snf_percentage', 'density',
                         'quality_status', 'notes']

        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(quality, field, value)

        db.session.commit()
        return quality
