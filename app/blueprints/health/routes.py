from flask import jsonify, request
from . import bp
from ...services.health.disease_service import DiseaseService
from ...services.health.treatment_service import TreatmentService
from ...services.health.vaccination_service import VaccinationService
from ...services.health.visit_service import VisitService


@bp.route('/health-events', methods=['GET'])
def list_health_events():
    return jsonify({'message': 'list health events placeholder'})


@bp.route('/health-events', methods=['POST'])
def create_health_event():
    payload = request.json or {}
    return jsonify({'message': 'create health event placeholder', 'payload': payload}), 201


@bp.route('/vaccinations', methods=['GET'])
def list_vaccinations():
    return jsonify({'message': 'list vaccinations placeholder'})


@bp.route('/vaccinations', methods=['POST'])
def create_vaccination():
    payload = request.json or {}
    return jsonify({'message': 'create vaccination placeholder', 'payload': payload}), 201
