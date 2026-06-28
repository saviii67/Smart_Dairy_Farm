from flask import jsonify, request
from . import bp
from ...services.admin.admin_service import AdminService
from ...services.admin.audit_service import AuditService
from ...services.admin.configuration_service import ConfigurationService
from ...services.admin.session_service import SessionService
from ...models.audit_log import AuditLog


from ...models.system_setting import SystemSetting

@bp.route('/settings', methods=['GET'])
def list_settings():
    settings = SystemSetting.query.all()

    return jsonify([
        {
            "id": setting.id,
            "key": setting.key,
            "value": setting.value
        }
        for setting in settings
    ])


@bp.route('/settings', methods=['POST'])
def create_setting():
    payload = request.json or {}

    setting = ConfigurationService.set_setting(
        key=payload.get("key"),
        value=payload.get("value")
    )

    return jsonify({
        "id": setting.id,
        "key": setting.key,
        "value": setting.value
    }), 201



@bp.route('/audit-logs', methods=['GET'])
def list_audit_logs():
    logs = AuditLog.query.all()

    return jsonify([
        {
            "id": log.id,
            "event_type": log.event_type,
            "action": log.action,
            "status": log.status,
            "created_at": log.created_at
        }
        for log in logs
    ])


@bp.route('/audit-logs', methods=['POST'])
def create_audit_log():
    payload = request.json or {}

    log = AuditService.log_event(
        event_type=payload.get("event_type"),
        action=payload.get("action"),
        status=payload.get("status", "success")
    )

    return jsonify({
        "id": log.id,
        "event_type": log.event_type,
        "action": log.action,
        "status": log.status
    }), 201