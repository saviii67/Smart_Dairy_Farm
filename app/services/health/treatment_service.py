from datetime import date

from ...extensions import db
from ...models.treatment_record import TreatmentRecord
from ...models.cow import Cow
from ...models.health_event import HealthEvent
from ...models.user import User


class TreatmentService:
    """Service for managing veterinary treatment records."""

    TREATMENT_STATUSES = ('ongoing', 'completed', 'discontinued')

    @classmethod
    def prescribe_treatment(
        cls,
        cow_id: int,
        medicine_name: str,
        dosage: str,
        start_date: date,
        duration_days: int | None = None,
        withdrawal_period_days: int | None = None,
        frequency: str | None = None,
        administration_route: str | None = None,
        health_event_id: int | None = None,
        prescribed_by_id: int | None = None,
        notes: str | None = None,
    ):
        cow = Cow.query.get(cow_id)
        if not cow:
            raise ValueError(f'Cow with id {cow_id} not found.')

        if health_event_id:
            event = HealthEvent.query.get(health_event_id)
            if not event:
                raise ValueError(f'HealthEvent with id {health_event_id} not found.')

        if prescribed_by_id:
            user = User.query.get(prescribed_by_id)
            if not user:
                raise ValueError(f'User with id {prescribed_by_id} not found.')

        end_date = None
        if duration_days is not None:
            end_date = start_date + timedelta(days=duration_days)

        treatment = TreatmentRecord(
            cow_id=cow_id,
            health_event_id=health_event_id,
            prescribed_by_id=prescribed_by_id,
            medicine_name=medicine_name,
            dosage=dosage,
            frequency=frequency,
            administration_route=administration_route,
            duration_days=duration_days,
            withdrawal_period_days=withdrawal_period_days,
            start_date=start_date,
            end_date=end_date,
            status='ongoing',
            notes=notes,
        )
        db.session.add(treatment)
        db.session.commit()
        return treatment

    @classmethod
    def update_treatment_status(cls, treatment_id: int, status: str, notes: str | None = None):
        treatment = TreatmentRecord.query.get(treatment_id)
        if not treatment:
            raise ValueError(f'TreatmentRecord with id {treatment_id} not found.')

        if status not in cls.TREATMENT_STATUSES:
            raise ValueError(f'Invalid status: {status}')

        treatment.status = status
        if notes:
            treatment.notes = notes
        db.session.commit()
        return treatment

    @staticmethod
    def get_treatments_for_cow(cow_id: int):
        return TreatmentRecord.query.filter_by(cow_id=cow_id).order_by(TreatmentRecord.start_date.desc()).all()

    @staticmethod
    def get_current_treatments():
        return TreatmentRecord.query.filter_by(status='ongoing').order_by(TreatmentRecord.start_date.desc()).all()
