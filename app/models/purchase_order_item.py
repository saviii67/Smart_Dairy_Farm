from datetime import datetime

from ..extensions import db


class PurchaseOrderItem(db.Model):
    """Line items for purchase orders."""

    __tablename__ = 'purchase_order_items'

    id = db.Column(db.Integer, primary_key=True)
    purchase_order_id = db.Column(db.Integer, db.ForeignKey('purchase_orders.id'), nullable=False, index=True)
    inventory_item_id = db.Column(db.Integer, db.ForeignKey('inventory_items.id'), nullable=False, index=True)
    quantity = db.Column(db.Float, nullable=False)
    unit_price = db.Column(db.Float, nullable=True)
    total_price = db.Column(db.Float, nullable=True)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    inventory_item = db.relationship('InventoryItem', backref='purchase_order_items')

    def __repr__(self):
        return f'<PurchaseOrderItem id={self.id} inventory_item_id={self.inventory_item_id} quantity={self.quantity}>'
