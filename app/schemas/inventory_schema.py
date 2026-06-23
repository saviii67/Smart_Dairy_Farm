"""Inventory & Supplies schemas."""

from marshmallow import Schema, fields, validate


class InventoryItemSchema(Schema):
    """Inventory item serialization and validation."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=1, max=255))
    item_type = fields.String(required=True)
    quantity_on_hand = fields.Float(required=True)
    unit = fields.String(allow_none=True)
    reorder_level = fields.Float(allow_none=True)
    cost_per_unit = fields.Float(allow_none=True)
    supplier_id = fields.Integer(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'name', 'item_type', 'quantity_on_hand', 'unit', 'reorder_level', 'cost_per_unit', 'supplier_id', 'metadata', 'created_at', 'updated_at')


class PurchaseOrderSchema(Schema):
    """Purchase order serialization and validation."""

    id = fields.Integer(dump_only=True)
    supplier_id = fields.Integer(required=True)
    order_date = fields.Date(required=True)
    expected_delivery_date = fields.Date(allow_none=True)
    status = fields.String(default='pending', validate=validate.OneOf(['pending', 'approved', 'shipped', 'delivered', 'cancelled']))
    total_cost = fields.Float(allow_none=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'supplier_id', 'order_date', 'expected_delivery_date', 'status', 'total_cost', 'metadata', 'created_at', 'updated_at')


class PurchaseOrderItemSchema(Schema):
    """Purchase order line item serialization and validation."""

    id = fields.Integer(dump_only=True)
    order_id = fields.Integer(required=True)
    item_id = fields.Integer(required=True)
    quantity = fields.Float(required=True)
    unit_price = fields.Float(required=True)
    received_quantity = fields.Float(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'order_id', 'item_id', 'quantity', 'unit_price', 'received_quantity', 'created_at')
