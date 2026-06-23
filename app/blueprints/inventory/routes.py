from flask import jsonify, request
from . import bp
from ...services.inventory.inventory_service import InventoryService
from ...services.inventory.purchase_order_service import PurchaseOrderService
from ...services.inventory.reorder_service import ReorderService


@bp.route('/inventory-items', methods=['GET'])
def list_inventory_items():
    return jsonify({'message': 'list inventory items placeholder'})


@bp.route('/inventory-items', methods=['POST'])
def create_inventory_item():
    payload = request.json or {}
    return jsonify({'message': 'create inventory item placeholder', 'payload': payload}), 201


@bp.route('/purchase-orders', methods=['GET'])
def list_purchase_orders():
    return jsonify({'message': 'list purchase orders placeholder'})


@bp.route('/purchase-orders', methods=['POST'])
def create_purchase_order():
    payload = request.json or {}
    return jsonify({'message': 'create purchase order placeholder', 'payload': payload}), 201
