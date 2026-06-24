"""Billing and farm accounting schemas."""

from marshmallow import Schema, fields, validate


INVOICE_TYPES = ('customer_invoice', 'supplier_bill', 'credit_note')
INVOICE_STATUS_VALUES = ('pending', 'issued', 'paid', 'overdue', 'cancelled')
PAYMENT_STATUS_VALUES = ('pending', 'completed', 'failed', 'refunded')
DEBIT_CREDIT_VALUES = ('debit', 'credit')


class InvoiceSchema(Schema):
    """Invoice serialization and validation."""

    id = fields.Integer(dump_only=True)
    invoice_number = fields.String(required=True, validate=validate.Length(min=1, max=100))
    invoice_type = fields.String(required=True, validate=validate.OneOf(INVOICE_TYPES))
    party_name = fields.String(allow_none=True)
    party_contact = fields.String(allow_none=True)
    invoice_date = fields.Date(required=True)
    due_date = fields.Date(allow_none=True)
    total_amount = fields.Float(required=True)
    balance_due = fields.Float(required=True)
    currency = fields.String(load_default='USD', validate=validate.Length(min=3, max=10))
    status = fields.String(load_default='pending', validate=validate.OneOf(INVOICE_STATUS_VALUES))
    notes = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'invoice_number', 'invoice_type', 'party_name', 'party_contact', 'invoice_date', 'due_date', 'total_amount', 'balance_due', 'currency', 'status', 'notes', 'metadata', 'created_by_id', 'created_at', 'updated_at')


class PaymentSchema(Schema):
    """Payment serialization and validation."""

    id = fields.Integer(dump_only=True)
    invoice_id = fields.Integer(required=True)
    payment_date = fields.Date(required=True)
    amount = fields.Float(required=True)
    currency = fields.String(load_default='USD', validate=validate.Length(min=3, max=10))
    payment_method = fields.String(allow_none=True)
    payment_reference = fields.String(allow_none=True)
    status = fields.String(load_default='completed', validate=validate.OneOf(PAYMENT_STATUS_VALUES))
    metadata = fields.Dict(allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'invoice_id', 'payment_date', 'amount', 'currency', 'payment_method', 'payment_reference', 'status', 'metadata', 'created_by_id', 'created_at', 'updated_at')


class TransactionSchema(Schema):
    """Ledger transaction serialization and validation."""

    id = fields.Integer(dump_only=True)
    transaction_type = fields.String(required=True)
    related_model = fields.String(allow_none=True)
    related_id = fields.Integer(allow_none=True)
    amount = fields.Float(required=True)
    currency = fields.String(load_default='USD', validate=validate.Length(min=3, max=10))
    transaction_date = fields.Date(required=True)
    debit_credit = fields.String(required=True, validate=validate.OneOf(DEBIT_CREDIT_VALUES))
    description = fields.String(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'transaction_type', 'related_model', 'related_id', 'amount', 'currency', 'transaction_date', 'debit_credit', 'description', 'metadata', 'created_by_id', 'created_at', 'updated_at')


class IncomeRecordSchema(Schema):
    """Income record serialization and validation."""

    id = fields.Integer(dump_only=True)
    source = fields.String(required=True)
    category = fields.String(required=True)
    amount = fields.Float(required=True)
    currency = fields.String(load_default='USD')
    received_at = fields.DateTime(required=True)
    description = fields.String(allow_none=True)
    related_entity_type = fields.String(allow_none=True)
    related_entity_id = fields.Integer(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'source', 'category', 'amount', 'currency', 'received_at', 'description', 'related_entity_type', 'related_entity_id', 'metadata', 'created_by_id', 'created_at', 'updated_at')


class ExpenseRecordSchema(Schema):
    """Expense record serialization and validation."""

    id = fields.Integer(dump_only=True)
    category = fields.String(required=True)
    amount = fields.Float(required=True)
    currency = fields.String(load_default='USD')
    incurred_at = fields.DateTime(required=True)
    vendor = fields.String(allow_none=True)
    description = fields.String(allow_none=True)
    related_entity_type = fields.String(allow_none=True)
    related_entity_id = fields.Integer(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_by_id = fields.Integer(allow_none=True)
    status = fields.String(load_default='recorded')
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'category', 'amount', 'currency', 'incurred_at', 'vendor', 'description', 'related_entity_type', 'related_entity_id', 'metadata', 'created_by_id', 'status', 'created_at', 'updated_at')


class ProfitabilityRecordSchema(Schema):
    """Profitability record serialization and validation."""

    id = fields.Integer(dump_only=True)
    entity_type = fields.String(required=True)
    entity_id = fields.Integer(allow_none=True)
    period_start = fields.Date(required=True)
    period_end = fields.Date(required=True)
    revenue = fields.Float(load_default=0.0)
    expenses = fields.Float(load_default=0.0)
    profit = fields.Float(load_default=0.0)
    metadata = fields.Dict(allow_none=True)
    calculated_at = fields.DateTime(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'entity_type', 'entity_id', 'period_start', 'period_end', 'revenue', 'expenses', 'profit', 'metadata', 'calculated_at', 'created_at', 'updated_at')
