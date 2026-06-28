from flask import jsonify, request
from . import bp
from ...services.integrations.api_auth_service import ApiAuthService
from ...services.integrations.api_service import ApiService
from ...services.integrations.integration_service import IntegrationService
from ...services.integrations.sync_service import SyncService
from ...services.integrations.webhook.webhook_service import WebhookService
from ...models.sync_job import SyncJob

def authenticate_request():
    api_key = request.headers.get('X-API-KEY')
    if not api_key:
        return None
    return ApiAuthService.validate_api_key(api_key)


@bp.route('/status', methods=['GET'])
def status():
    return jsonify({'status': 'ok', 'version': '1.0', 'message': 'API foundation active'})


@bp.route('/animals', methods=['GET'])
def list_animals():
    api_key = authenticate_request()
    if not api_key:
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify(ApiService.list_resources('animals'))


@bp.route('/sensors', methods=['GET'])
def list_sensors():
    api_key = authenticate_request()
    if not api_key:
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify(ApiService.list_resources('sensors'))


@bp.route('/production', methods=['GET'])
def list_production():
    api_key = authenticate_request()
    if not api_key:
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify(ApiService.list_resources('production'))


@bp.route('/health', methods=['GET'])
def list_health_records():
    api_key = authenticate_request()
    if not api_key:
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify(ApiService.list_resources('health'))


@bp.route('/inventory', methods=['GET'])
def list_inventory():
    api_key = authenticate_request()
    if not api_key:
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify(ApiService.list_resources('inventory'))


@bp.route('/docs', methods=['GET'])
def docs():
    return jsonify({'message': 'API documentation placeholder for Swagger/OpenAPI'})


@bp.route('/webhooks/incoming', methods=['POST'])
def incoming_webhook():
    payload = request.json or {}
    WebhookService.record_delivery(0, 'received', 'Incoming webhook payload received')
    return jsonify({'message': 'Webhook received', 'payload': payload})


@bp.route('/integrations', methods=['POST'])
def register_integration():
    api_key = authenticate_request()
    if not api_key:
        return jsonify({'error': 'Unauthorized'}), 401
    body = request.json or {}
    integration = IntegrationService.register_integration(
        name=body.get('name', 'Unnamed Integration'),
        integration_type=body.get('integration_type', 'external'),
        provider=body.get('provider'),
        metadata=body.get('metadata'),
        config=body.get('config'),
        created_by_id=api_key.client_id,
    )
    return jsonify({'integration_id': integration.id, 'status': integration.status})


@bp.route('/sync/jobs', methods=['GET'])
def sync_jobs():
    api_key = authenticate_request()
    if not api_key:
        return jsonify({'error': 'Unauthorized'}), 401

    jobs = SyncJob.query.all()

    return jsonify([
        {
            "id": job.id,
            "job_type": job.job_type,
            "status": job.status,
            "attempt_count": job.attempt_count
        }
        for job in jobs
    ])
