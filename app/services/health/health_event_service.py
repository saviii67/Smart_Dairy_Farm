from datetime import datetime

from ...extensions import db
from ...models.health_event import HealthEvent
from ...models.cow import Cow
from ...models.disease import Disease
from ...models.user import User


class HealthEventService:
    """Service for capturing health events and diagnoses."""

    EVENT_STATUSES = ('open', 'closed', 'monitoring')

    @classmethod
    def record_event(
        cls,
        cow_id: int,
        symptoms: str,
        disease_id: int | None = None,
        occurred_at: datetime | None = None,
        reported_by_id: int | None = None,
        source: str = 'clinical',
        severity: str | None = None,
        notes: str | None = None,
    ):
        cow = Cow.query.get(cow_id)
        if not cow:
            raise ValueError(f'Cow with id {cow_id} not found.')

        if disease_id:
            disease = Disease.query.get(disease_id)
            if not disease:
                raise ValueError(f'Disease with id {disease_id} not found.')

        if reported_by_id:
            user = User.query.get(reported_by_id)
            if not user:
                raise ValueError(f'User with id {reported_by_id} not found.')

        event = HealthEvent(
            cow_id=cow_id,
            disease_id=disease_id,
            reported_at=datetime.utcnow(),
            occurred_at=occurred_at,
            symptoms=symptoms,
            status='open',
            severity=severity,
            source=source,
            notes=notes,
        )
        db.session.add(event)
        db.session.commit()
        return event

    @classmethod
    def update_diagnosis(
        cls,
        event_id: int,
        diagnosis: str,
        diagnosed_by_id: int,
        diagnosis_confirmed: bool = False,
        status: str = 'monitoring',
        notes: str | None = None,
    ):
        event = HealthEvent.query.get(event_id)
        if not event:
            raise ValueError(f'HealthEvent with id {event_id} not found.')

        user = User.query.get(diagnosed_by_id)
        if not user:
            raise ValueError(f'User with id {diagnosed_by_id} not found.')

        event.diagnosis = diagnosis
        event.diagnosed_by_id = diagnosed_by_id
        event.diagnosis_confirmed = diagnosis_confirmed
        event.status = status
        if notes:
            event.notes = notes

        db.session.commit()
        return event

    @staticmethod
    def get_events_for_cow(cow_id: int):
        return HealthEvent.query.filter_by(cow_id=cow_id).order_by(HealthEvent.reported_at.desc()).all()

    @staticmethod
    def get_open_events():
        return HealthEvent.query.filter_by(status='open').order_by(HealthEvent.reported_at.desc()).all()

    @staticmethod
    def close_event(event_id: int, notes: str | None = None):
        event = HealthEvent.query.get(event_id)
        if not event:
            raise ValueError(f'HealthEvent with id {event_id} not found.')

        event.status = 'closed'
        if notes:
            event.notes = notes
        db.session.commit()
        return event
