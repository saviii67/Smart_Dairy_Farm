from flask import jsonify, request
from . import bp
from ...services.reporting.report_service import ReportService
from ...services.reporting.export_service import ExportService
from ...services.reporting.scheduled_report_service import ScheduledReportService

from ...models.scheduled_report import ScheduledReport

from ...models.report import Report

@bp.route('/reports', methods=['GET'])
def list_reports():
    reports = Report.query.all()

    return jsonify([
        {
            "id": report.id,
            "name": report.name,
            "status": report.status
        }
        for report in reports
    ])


from ...models.export_job import ExportJob

@bp.route('/exports', methods=['GET'])
def list_exports():
    exports = ExportJob.query.all()

    return jsonify([
        {
            "id": export.id,
            "format": export.export_format,
            "status": export.status,
            "file_name": export.file_name
        }
        for export in exports
    ])


@bp.route('/exports', methods=['POST'])
def create_export():
    payload = request.json or {}

    export = ExportService.create_export_job(
        report_id=payload.get("report_id"),
        export_format=payload.get("export_format"),
        file_name=payload.get("file_name"),
        storage_path=payload.get("storage_path"),
        file_url=payload.get("file_url"),
        metadata=payload.get("metadata"),
    )

    return jsonify({
        "id": export.id,
        "report_id": export.report_id,
        "export_format": export.export_format,
        "file_name": export.file_name,
        "status": export.status,
    }), 201

@bp.route("/exports/<int:export_id>/run", methods=["POST"])
def run_export(export_id):
    export = ExportService.execute_export(
        export_job_id=export_id,
        output_directory="exports"
    )

    return jsonify({
        "id": export.id,
        "status": export.status,
        "storage_path": export.storage_path
    })


@bp.route("/reports", methods=["POST"])
def create_report():
    payload = request.json or {}

    report = ReportService.create_report(
        report_type=payload.get("report_type"),
        name=payload.get("name"),
        description=payload.get("description"),
        parameters=payload.get("parameters"),
        template_id=payload.get("template_id"),
        generated_by_id=payload.get("generated_by_id"),
    )

    return jsonify({
        "id": report.id,
        "name": report.name,
        "status": report.status,
    }), 201


@bp.route("/reports/<int:report_id>", methods=["GET"])
def get_report(report_id):
    report = Report.query.get_or_404(report_id)

    return jsonify({
        "id": report.id,
        "name": report.name,
        "type": report.report_type,
        "status": report.status,
        "summary_data": report.summary_data,
        "detailed_data": report.detailed_data,
    })


@bp.route("/reports/<int:report_id>/generate", methods=["POST"])
def generate_report(report_id):
    report = ReportService.generate_report(report_id)

    return jsonify({
        "id": report.id,
        "status": report.status,
        "completed_at": report.completed_at,
    })

@bp.route("/scheduled", methods=["GET"])
def list_schedules():
    schedules = ScheduledReport.query.all()

    return jsonify([
        {
            "id": s.id,
            "name": s.name,
            "frequency": s.schedule_frequency,
            "active": s.active,
            "next_run": s.next_run_at,
        }
        for s in schedules
    ])


@bp.route("/scheduled", methods=["POST"])
def create_schedule():
    payload = request.json or {}

    schedule = ScheduledReportService.create_schedule(
        name=payload.get("name"),
        template_id=payload.get("template_id"),
        frequency=payload.get("frequency", "daily"),
        recipient_emails=payload.get("recipient_emails"),
        created_by_id=payload.get("created_by_id"),
    )

    return jsonify({
        "id": schedule.id,
        "name": schedule.name,
        "frequency": schedule.schedule_frequency,
    }), 201


@bp.route("/scheduled/run", methods=["POST"])
def run_schedules():
    reports = ScheduledReportService.run_due_schedules()

    return jsonify({
        "generated_reports": len(reports)
    })