from datetime import datetime

from ...extensions import db
from ...models.purchase_order import PurchaseOrder
from ...models.purchase_order_item import PurchaseOrderItem
from ...models.inventory_item import InventoryItem
from ...models.user import User


class PurchaseOrderService:
    """Service for managing purchase orders and replenishment."""

    @classmethod
    def create_purchase_order(cls, order_number: str, supplier: str, order_date, expected_delivery_date=None, created_by_id: int | None = None, status: str = 'pending', total_cost: float | None = None, notes: str | None = None):
        if created_by_id:
            user = User.query.get(created_by_id)
            if not user:
                raise ValueError(f'User with id {created_by_id} not found.')

        order = PurchaseOrder(
            order_number=order_number,
            supplier=supplier,
            order_date=order_date,
            expected_delivery_date=expected_delivery_date,
            created_by_id=created_by_id,
            status=status,
            total_cost=total_cost,
            notes=notes,
        )
        db.session.add(order)
        db.session.commit()
        return order

    @classmethod
    def add_order_item(cls, purchase_order_id: int, inventory_item_id: int, quantity: float, unit_price: float | None = None, total_price: float | None = None, notes: str | None = None):
        order = PurchaseOrder.query.get(purchase_order_id)
        if not order:
            raise ValueError(f'PurchaseOrder with id {purchase_order_id} not found.')

        item = InventoryItem.query.get(inventory_item_id)
        if not item:
            raise ValueError(f'InventoryItem with id {inventory_item_id} not found.')

        line_total = total_price if total_price is not None else (unit_price * quantity if unit_price else None)

        order_item = PurchaseOrderItem(
            purchase_order_id=purchase_order_id,
            inventory_item_id=inventory_item_id,
            quantity=quantity,
            unit_price=unit_price,
            total_price=line_total,
            notes=notes,
        )
        db.session.add(order_item)
        db.session.commit()
        return order_item

    @staticmethod
    def update_order_status(order_id: int, status: str):
        order = PurchaseOrder.query.get(order_id)
        if not order:
            raise ValueError(f'PurchaseOrder with id {order_id} not found.')
        order.status = status
        db.session.commit()
        return order

    @staticmethod
    def get_orders(status: str | None = None):
        query = PurchaseOrder.query
        if status:
            query = query.filter_by(status=status)
        return query.order_by(PurchaseOrder.order_date.desc()).all()

    @staticmethod
    def receive_order_item(order_item_id: int):
        order_item = PurchaseOrderItem.query.get(order_item_id)
        if not order_item:
            raise ValueError(f'PurchaseOrderItem with id {order_item_id} not found.')

        inventory_item = InventoryItem.query.get(order_item.inventory_item_id)
        if not inventory_item:
            raise ValueError(f'InventoryItem with id {order_item.inventory_item_id} not found.')

        inventory_item.quantity_on_hand += order_item.quantity
        db.session.commit()
        return inventory_item
