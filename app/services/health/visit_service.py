from datetime import datetime

from ...extensions import db
from ...models.veterinary_visit import VeterinaryVisit
from ...models.cow import Cow
from ...models.user import User


class VisitService:
    """Service for managing veterinary visits."""

    VISIT_TYPES = ('routine', 'emergency', 'follow_up', 'inspection')

    @classmethod
    def record_visit(
        cls,
        cow_id: int,
        veterinarian_id: int | None = None,
        visit_purpose: str | None = None,
        findings: str | None = None,
        recommendations: str | None = None,
        follow_up_date: datetime | None = None,
        visit_type: str = 'routine',
        notes: str | None = None,
    ):
        cow = Cow.query.get(cow_id)
        if not cow:
            raise ValueError(f'Cow with id {cow_id} not found.')

        if veterinarian_id:
            vet = User.query.get(veterinarian_id)
            if not vet:
                raise ValueError(f'User with id {veterinarian_id} not found.')

        if visit_type not in cls.VISIT_TYPES:
            raise ValueError(f'Invalid visit type: {visit_type}')

        visit = VeterinaryVisit(
            cow_id=cow_id,
            veterinarian_id=veterinarian_id,
            visit_date=datetime.utcnow(),
            visit_purpose=visit_purpose,
            findings=findings,
            recommendations=recommendations,
            follow_up_date=follow_up_date,
            visit_type=visit_type,
            notes=notes,
        )

        db.session.add(visit)
        db.session.commit()
        return visit

    @staticmethod
    def get_visits_for_cow(cow_id: int):
        return VeterinaryVisit.query.filter_by(cow_id=cow_id).order_by(VeterinaryVisit.visit_date.desc()).all()

    @staticmethod
    def get_visits_by_veterinarian(veterinarian_id: int):
        return VeterinaryVisit.query.filter_by(veterinarian_id=veterinarian_id).order_by(VeterinaryVisit.visit_date.desc()).all()

    @staticmethod
    def update_visit(visit_id: int, **kwargs):
        visit = VeterinaryVisit.query.get(visit_id)
        if not visit:
            raise ValueError(f'VeterinaryVisit with id {visit_id} not found.')

        allowed_fields = [
            'visit_purpose',
            'findings',
            'recommendations',
            'follow_up_date',
            'visit_type',
            'notes',
        ]

        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(visit, field, value)

        db.session.commit()
        return visit
