from ...extensions import db
from ...models.inventory_item import InventoryItem


class InventoryService:
    """Service for inventory item management and low stock checks."""

    @staticmethod
    def add_inventory_item(name: str, item_type: str, category: str | None = None, feed_id: int | None = None, medicine_name: str | None = None, quantity_on_hand: float = 0.0, unit: str = 'kg', reorder_level: float = 0.0, supplier: str | None = None, location: str | None = None, notes: str | None = None):
        item = InventoryItem(
            name=name,
            item_type=item_type,
            category=category,
            feed_id=feed_id,
            medicine_name=medicine_name,
            quantity_on_hand=quantity_on_hand,
            unit=unit,
            reorder_level=reorder_level,
            supplier=supplier,
            location=location,
            notes=notes,
            active=True,
        )
        db.session.add(item)
        db.session.commit()
        return item

    @staticmethod
    def update_quantity(item_id: int, quantity: float):
        item = InventoryItem.query.get(item_id)
        if not item:
            raise ValueError(f'InventoryItem with id {item_id} not found.')
        item.quantity_on_hand = quantity
        db.session.commit()
        return item

    @staticmethod
    def adjust_quantity(item_id: int, quantity_delta: float):
        item = InventoryItem.query.get(item_id)
        if not item:
            raise ValueError(f'InventoryItem with id {item_id} not found.')
        item.quantity_on_hand += quantity_delta
        db.session.commit()
        return item

    @staticmethod
    def get_low_stock_items():
        return InventoryItem.query.filter(InventoryItem.quantity_on_hand <= InventoryItem.reorder_level, InventoryItem.active == True).all()

    @staticmethod
    def get_feed_inventory():
        return InventoryItem.query.filter_by(item_type='feed', active=True).order_by(InventoryItem.name).all()

    @staticmethod
    def get_medicine_inventory():
        return InventoryItem.query.filter_by(item_type='medicine', active=True).order_by(InventoryItem.name).all()

    @staticmethod
    def get_consumables_inventory():
        return InventoryItem.query.filter_by(item_type='consumable', active=True).order_by(InventoryItem.name).all()

    @staticmethod
    def get_item(item_id: int):
        return InventoryItem.query.get(item_id)

    @staticmethod
    def get_item_by_name(name: str):
        return InventoryItem.query.filter(InventoryItem.name.ilike(f'%{name}%'), InventoryItem.active == True).all()
