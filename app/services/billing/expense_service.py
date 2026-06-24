from datetime import datetime

from ...extensions import db
from ...models.expense_record import ExpenseRecord
from ...models.user import User


class ExpenseService:
    """Service for capturing farm expenses and producing expense history."""

    @classmethod
    def record_expense(cls, category: str, amount: float, currency: str = 'USD', incurred_at: datetime | None = None, vendor: str | None = None, description: str | None = None, related_entity_type: str | None = None, related_entity_id: int | None = None, metadata: dict | None = None, created_by_id: int | None = None, status: str = 'recorded'):
        if created_by_id:
            user = User.query.get(created_by_id)
            if not user:
                raise ValueError(f'User with id {created_by_id} not found.')

        expense = ExpenseRecord(
            category=category,
            amount=amount,
            currency=currency,
            incurred_at=incurred_at or datetime.utcnow(),
            vendor=vendor,
            description=description,
            related_entity_type=related_entity_type,
            related_entity_id=related_entity_id,
            metadata=metadata or {},
            created_by_id=created_by_id,
            status=status,
        )
        db.session.add(expense)
        db.session.commit()
        return expense

    @staticmethod
    def get_expense_records(category: str | None = None, vendor: str | None = None):
        query = ExpenseRecord.query
        if category:
            query = query.filter_by(category=category)
        if vendor:
            query = query.filter_by(vendor=vendor)
        return query.order_by(ExpenseRecord.incurred_at.desc()).all()
