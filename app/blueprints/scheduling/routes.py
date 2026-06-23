from flask import jsonify, request
from . import bp
from ...services.scheduling import *


@bp.route('/schedules', methods=['GET'])
def list_schedules():
    return jsonify({'message': 'list schedules placeholder'})


@bp.route('/schedules', methods=['POST'])
def create_schedule():
    payload = request.json or {}
    return jsonify({'message': 'create schedule placeholder', 'payload': payload}), 201


@bp.route('/tasks', methods=['GET'])
def list_tasks():
    return jsonify({'message': 'list tasks placeholder'})


@bp.route('/tasks', methods=['POST'])
def create_task():
    payload = request.json or {}
    return jsonify({'message': 'create task placeholder', 'payload': payload}), 201
