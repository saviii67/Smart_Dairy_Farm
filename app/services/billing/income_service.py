from datetime import datetime

from ...extensions import db
from ...models.income_record import IncomeRecord
from ...models.user import User


class IncomeService:
    """Service for recording and querying farm income records."""

    @classmethod
    def record_income(cls, source: str, category: str, amount: float, currency: str = 'USD', received_at: datetime | None = None, description: str | None = None, related_entity_type: str | None = None, related_entity_id: int | None = None, metadata: dict | None = None, created_by_id: int | None = None):
        if created_by_id:
            user = User.query.get(created_by_id)
            if not user:
                raise ValueError(f'User with id {created_by_id} not found.')

        income = IncomeRecord(
            source=source,
            category=category,
            amount=amount,
            currency=currency,
            received_at=received_at or datetime.utcnow(),
            description=description,
            related_entity_type=related_entity_type,
            related_entity_id=related_entity_id,
            metadata=metadata or {},
            created_by_id=created_by_id,
        )
        db.session.add(income)
        db.session.commit()
        return income

    @staticmethod
    def get_income_records(category: str | None = None, source: str | None = None):
        query = IncomeRecord.query
        if category:
            query = query.filter_by(category=category)
        if source:
            query = query.filter_by(source=source)
        return query.order_by(IncomeRecord.received_at.desc()).all()
