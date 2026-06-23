from datetime import datetime

from ...extensions import db
from ...models.vaccination_record import VaccinationRecord
from ...models.cow import Cow
from ...models.disease import Disease
from ...models.user import User


class VaccinationService:
    """Service for managing vaccination records and schedules."""

    @classmethod
    def record_vaccination(
        cls,
        cow_id: int,
        vaccine_name: str,
        administered_by_id: int | None = None,
        disease_id: int | None = None,
        batch_number: str | None = None,
        dose_ml: float | None = None,
        route: str | None = None,
        site: str | None = None,
        next_due_date: datetime | None = None,
        withdrawal_period_days: int | None = None,
        notes: str | None = None,
    ):
        cow = Cow.query.get(cow_id)
        if not cow:
            raise ValueError(f'Cow with id {cow_id} not found.')

        if administered_by_id:
            user = User.query.get(administered_by_id)
            if not user:
                raise ValueError(f'User with id {administered_by_id} not found.')

        if disease_id:
            disease = Disease.query.get(disease_id)
            if not disease:
                raise ValueError(f'Disease with id {disease_id} not found.')

        record = VaccinationRecord(
            cow_id=cow_id,
            vaccine_name=vaccine_name,
            administered_by_id=administered_by_id,
            disease_id=disease_id,
            batch_number=batch_number,
            dose_ml=dose_ml,
            route=route,
            site=site,
            administered_at=datetime.utcnow(),
            next_due_date=next_due_date,
            withdrawal_period_days=withdrawal_period_days,
            status='completed',
            notes=notes,
        )
        db.session.add(record)
        db.session.commit()
        return record

    @staticmethod
    def get_vaccinations_for_cow(cow_id: int):
        return VaccinationRecord.query.filter_by(cow_id=cow_id).order_by(VaccinationRecord.administered_at.desc()).all()

    @staticmethod
    def get_pending_vaccinations(next_due_date=None):
        query = VaccinationRecord.query
        if next_due_date is not None:
            query = query.filter(VaccinationRecord.next_due_date == next_due_date)
        return query.order_by(VaccinationRecord.next_due_date).all()

    @staticmethod
    def update_vaccination_record(vaccination_id: int, **kwargs):
        record = VaccinationRecord.query.get(vaccination_id)
        if not record:
            raise ValueError(f'VaccinationRecord with id {vaccination_id} not found.')

        allowed_fields = [
            'vaccine_name',
            'batch_number',
            'dose_ml',
            'route',
            'site',
            'next_due_date',
            'withdrawal_period_days',
            'status',
            'notes',
        ]

        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(record, field, value)

        db.session.commit()
        return record
