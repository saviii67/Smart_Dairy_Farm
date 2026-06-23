from flask import jsonify, request
from . import bp


@bp.route('/cows', methods=['GET'])
def list_cows():
    return jsonify({'message': 'list cows placeholder'})


@bp.route('/cows', methods=['POST'])
def create_cow():
    payload = request.json or {}
    return jsonify({'message': 'create cow placeholder', 'payload': payload}), 201


@bp.route('/herds', methods=['GET'])
def list_herds():
    return jsonify({'message': 'list herds placeholder'})


@bp.route('/herds', methods=['POST'])
def create_herd():
    payload = request.json or {}
    return jsonify({'message': 'create herd placeholder', 'payload': payload}), 201
