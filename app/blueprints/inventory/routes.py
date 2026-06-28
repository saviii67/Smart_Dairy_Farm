from flask import jsonify, request
from . import bp
from ...services.inventory.inventory_service import InventoryService
from ...services.inventory.purchase_order_service import PurchaseOrderService
from ...services.inventory.reorder_service import ReorderService
from datetime import datetime
from ...models.inventory_item import InventoryItem

@bp.route('/inventory-items', methods=['GET'])
def list_inventory_items():
    items = InventoryItem.query.all()

    return jsonify([
        {
            "id": item.id,
            "name": item.name,
            "quantity": item.quantity_on_hand,
            "unit": item.unit
        }
        for item in items
    ])

@bp.route('/inventory-items', methods=['POST'])
def create_inventory_item():
    payload = request.json or {}

    item = InventoryService.add_inventory_item(
        name=payload.get("name"),
        item_type=payload.get("item_type"),
        category=payload.get("category"),
        feed_id=payload.get("feed_id"),
        medicine_name=payload.get("medicine_name"),
        quantity_on_hand=payload.get("quantity_on_hand", 0.0),
        unit=payload.get("unit", "kg"),
        reorder_level=payload.get("reorder_level", 0.0),
        supplier=payload.get("supplier"),
        location=payload.get("location"),
        notes=payload.get("notes"),
    )

    return jsonify({
        "id": item.id,
        "name": item.name,
        "item_type": item.item_type,
        "quantity_on_hand": item.quantity_on_hand,
        "unit": item.unit,
    }), 201

from ...models.purchase_order import PurchaseOrder

@bp.route('/purchase-orders', methods=['GET'])
def list_purchase_orders():
    orders = PurchaseOrder.query.all()

    return jsonify([
        {
            "id": order.id,
            "order_number": order.order_number,
            "supplier": order.supplier,
            "status": order.status,
            "total_cost": order.total_cost
        }
        for order in orders
    ])


@bp.route('/purchase-orders', methods=['POST'])
def create_purchase_order():
    payload = request.json or {}

    order = PurchaseOrderService.create_purchase_order(
        order_number=payload.get("order_number"),
        supplier=payload.get("supplier"),
        order_date=datetime.strptime(
            payload.get("order_date"), "%Y-%m-%d"
        ).date() if payload.get("order_date") else None,
        expected_delivery_date=datetime.strptime(
            payload.get("expected_delivery_date"), "%Y-%m-%d"
        ).date() if payload.get("expected_delivery_date") else None,
        created_by_id=payload.get("created_by_id"),
        status=payload.get("status", "pending"),
        total_cost=payload.get("total_cost"),
        notes=payload.get("notes"),
    )

    return jsonify({
        "id": order.id,
        "order_number": order.order_number,
        "supplier": order.supplier,
        "status": order.status,
        "total_cost": order.total_cost,
    }), 201