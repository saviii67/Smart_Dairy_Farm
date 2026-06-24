from flask import jsonify, request
from . import bp
from ...services.telemetry.processing_service import TelemetryProcessingService


@bp.route('/telemetry', methods=['GET'])
def list_telemetry():
    return jsonify({'message': 'list telemetry placeholder'})


@bp.route('/telemetry', methods=['POST'])
def ingest_telemetry():
    payload = request.json or {}
    return jsonify({'message': 'ingest telemetry placeholder', 'payload': payload}), 201


@bp.route('/telemetry/process', methods=['POST'])
def process_telemetry():
    payload = request.json or {}
    return jsonify({'message': 'process telemetry placeholder', 'payload': payload}), 202
