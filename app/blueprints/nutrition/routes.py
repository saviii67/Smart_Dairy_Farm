from flask import jsonify, request
from . import bp
from ...services.nutrition.feed_library_service import FeedLibraryService
from ...services.nutrition.ration_service import RationFormulationService
from ...services.nutrition.schedule_service import FeedScheduleService
from ...services.nutrition.consumption_service import FeedConsumptionService


@bp.route('/feeds', methods=['GET'])
def list_feeds():
    return jsonify({'message': 'list feeds placeholder'})


@bp.route('/feeds', methods=['POST'])
def create_feed():
    payload = request.json or {}
    return jsonify({'message': 'create feed placeholder', 'payload': payload}), 201


@bp.route('/rations', methods=['GET'])
def list_rations():
    return jsonify({'message': 'list rations placeholder'})


@bp.route('/rations', methods=['POST'])
def create_ration():
    payload = request.json or {}
    return jsonify({'message': 'create ration placeholder', 'payload': payload}), 201
