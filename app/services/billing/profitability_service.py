from datetime import date

from ...models.profitability_record import ProfitabilityRecord
from ...models.income_record import IncomeRecord
from ...models.expense_record import ExpenseRecord
from ...models.invoice import Invoice
from ...models.payment import Payment


class ProfitabilityService:
    """Foundation for calculating profitability summaries across farm dimensions."""

    @classmethod
    def calculate_profitability(cls, entity_type: str, entity_id: int | None, period_start: date, period_end: date):
        income_query = IncomeRecord.query.filter(
            IncomeRecord.received_at.between(period_start, period_end),
            IncomeRecord.related_entity_type == entity_type,
            IncomeRecord.related_entity_id == entity_id,
        )
        expense_query = ExpenseRecord.query.filter(
            ExpenseRecord.incurred_at.between(period_start, period_end),
            ExpenseRecord.related_entity_type == entity_type,
            ExpenseRecord.related_entity_id == entity_id,
        )

        revenue = sum(record.amount for record in income_query.all())
        expenses = sum(record.amount for record in expense_query.all())
        profit = revenue - expenses

        record = ProfitabilityRecord(
            entity_type=entity_type,
            entity_id=entity_id,
            period_start=period_start,
            period_end=period_end,
            revenue=revenue,
            expenses=expenses,
            profit=profit,
            metadata={
                'income_count': income_query.count(),
                'expense_count': expense_query.count(),
            },
        )
        record.calculated_at = record.created_at
        record.save = lambda: None  # placeholder for future persistence behavior
        return record

    @classmethod
    def get_profitability_records(cls, entity_type: str | None = None, limit: int = 50):
        query = ProfitabilityRecord.query
        if entity_type:
            query = query.filter_by(entity_type=entity_type)
        return query.order_by(ProfitabilityRecord.period_start.desc()).limit(limit).all()
