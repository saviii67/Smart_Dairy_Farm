from datetime import datetime

from ...extensions import db
from ...models.payment import Payment
from ...models.invoice import Invoice
from ...models.user import User


class PaymentService:
    """Handles payment recording and invoice reconciliation."""

    @classmethod
    def record_payment(cls, invoice_id: int, amount: float, payment_method: str | None = None, payment_reference: str | None = None, payment_date: datetime.date | None = None, currency: str = 'USD', status: str = 'completed', metadata: dict | None = None, created_by_id: int | None = None):
        invoice = Invoice.query.get(invoice_id)
        if not invoice:
            raise ValueError(f'Invoice with id {invoice_id} not found.')

        if created_by_id:
            user = User.query.get(created_by_id)
            if not user:
                raise ValueError(f'User with id {created_by_id} not found.')

        payment = Payment(
            invoice_id=invoice_id,
            payment_date=payment_date or datetime.utcnow().date(),
            amount=amount,
            currency=currency,
            payment_method=payment_method,
            payment_reference=payment_reference,
            status=status,
            metadata=metadata or {},
            created_by_id=created_by_id,
        )
        db.session.add(payment)

        invoice.balance_due = max(invoice.balance_due - amount, 0.0)
        if invoice.balance_due <= 0.0:
            invoice.status = 'paid'

        db.session.commit()
        return payment

    @staticmethod
    def get_payments(invoice_id: int | None = None):
        query = Payment.query
        if invoice_id:
            query = query.filter_by(invoice_id=invoice_id)
        return query.order_by(Payment.payment_date.desc()).all()
