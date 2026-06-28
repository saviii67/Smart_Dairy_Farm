from flask import jsonify, request
from . import bp
from ...services.milking.session_service import MilkingSessionService
from ...services.milking.quality_service import MilkQualityService
from ...services.milking.analytics_service import ProductionAnalyticsService


from ...models.milking_session import MilkingSession

@bp.route('/milking-sessions', methods=['GET'])
def list_milking_sessions():
    sessions = MilkingSession.query.all()

    return jsonify([
        {
            "id": session.id,
            "cow_id": session.cow_id,
            "yield_liters": session.yield_liters,
            "status": session.status,
            "shift": session.shift
        }
        for session in sessions
    ])

@bp.route('/milking-sessions', methods=['POST'])
def create_milking_session():
    payload = request.json or {}

    session = MilkingSessionService.start_session(
        cow_id=payload.get("cow_id"),
        shift=payload.get("shift"),
        device_id=payload.get("device_id"),
    )

    return jsonify({
        "id": session.id,
        "cow_id": session.cow_id,
        "shift": session.shift,
        "status": session.status,
        "started_at": session.started_at,
    }), 201


from ...models.milk_quality import MilkQuality

@bp.route('/milk-quality', methods=['GET'])
def list_milk_quality():
    records = MilkQuality.query.all()

    return jsonify([
        {
            "id": record.id,
            "fat_percentage": record.fat_percentage,
            "protein_percentage": record.protein_percentage,
            "quality_status": record.quality_status
        }
        for record in records
    ])
@bp.route('/milk-quality', methods=['POST'])
def create_milk_quality():
    payload = request.json or {}

    quality, errors = MilkQualityService.record_quality(
        milking_session_id=payload.get("milking_session_id"),
        device_id=payload.get("device_id"),
        parameters=payload.get("parameters"),
        processed_telemetry_id=payload.get("processed_telemetry_id"),
        notes=payload.get("notes"),
    )

    return jsonify({
        "id": quality.id,
        "milking_session_id": quality.milking_session_id,
        "quality_status": quality.quality_status,
        "validation_errors": errors,
    }), 201