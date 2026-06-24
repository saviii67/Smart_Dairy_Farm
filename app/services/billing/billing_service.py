from datetime import datetime

from ...extensions import db
from ...models.invoice import Invoice
from ...models.payment import Payment
from ...models.user import User


class BillingService:
    """Handles invoice and billing workflows for customer and supplier balances."""

    @classmethod
    def create_invoice(cls, invoice_number: str, invoice_type: str, party_name: str | None = None, party_contact: str | None = None, invoice_date: datetime.date | None = None, due_date: datetime.date | None = None, total_amount: float = 0.0, currency: str = 'USD', status: str = 'pending', notes: str | None = None, metadata: dict | None = None, created_by_id: int | None = None):
        if created_by_id:
            user = User.query.get(created_by_id)
            if not user:
                raise ValueError(f'User with id {created_by_id} not found.')

        invoice = Invoice(
            invoice_number=invoice_number,
            invoice_type=invoice_type,
            party_name=party_name,
            party_contact=party_contact,
            invoice_date=invoice_date or datetime.utcnow().date(),
            due_date=due_date,
            total_amount=total_amount,
            balance_due=total_amount,
            currency=currency,
            status=status,
            notes=notes,
            metadata=metadata or {},
            created_by_id=created_by_id,
        )
        db.session.add(invoice)
        db.session.commit()
        return invoice

    @classmethod
    def update_invoice_status(cls, invoice_id: int, status: str):
        invoice = Invoice.query.get(invoice_id)
        if not invoice:
            raise ValueError(f'Invoice with id {invoice_id} not found.')
        invoice.status = status
        db.session.commit()
        return invoice

    @classmethod
    def get_outstanding_invoices(cls):
        return Invoice.query.filter(Invoice.balance_due > 0.0).order_by(Invoice.due_date.asc().nullslast()).all()

    @classmethod
    def get_invoice_history(cls, party_name: str | None = None, invoice_type: str | None = None):
        query = Invoice.query
        if party_name:
            query = query.filter_by(party_name=party_name)
        if invoice_type:
            query = query.filter_by(invoice_type=invoice_type)
        return query.order_by(Invoice.invoice_date.desc()).all()
