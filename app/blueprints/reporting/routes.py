from flask import jsonify, request
from . import bp
from ...services.reporting.report_service import ReportService
from ...services.reporting.export_service import ExportService
from ...services.reporting.scheduled_report_service import ScheduledReportService


@bp.route('/reports', methods=['GET'])
def list_reports():
    return jsonify({'message': 'list reports placeholder'})


@bp.route('/reports', methods=['POST'])
def create_report():
    payload = request.json or {}
    return jsonify({'message': 'create report placeholder', 'payload': payload}), 201


@bp.route('/exports', methods=['GET'])
def list_exports():
    return jsonify({'message': 'list export jobs placeholder'})


@bp.route('/exports', methods=['POST'])
def create_export():
    payload = request.json or {}
    return jsonify({'message': 'create export placeholder', 'payload': payload}), 201
