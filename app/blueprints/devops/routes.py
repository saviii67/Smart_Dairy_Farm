from flask import jsonify, request
from . import bp
from ...services.devops.migration_service import MigrationService
from ...services.devops.backup_service import BackupService
from ...services.devops.restore_service import RestoreService
from ...services.devops.scheduler_service import SchedulerService
from ...services.devops.monitoring_service import MonitoringService
from ...services.devops.deployment_service import DeploymentService
from ...models.migration_record import MigrationRecord
from ...models.backup_record import BackupRecord
from ...models.restore_record import RestoreRecord

@bp.route('/migrations', methods=['GET'])
def list_migrations():
    migrations = MigrationRecord.query.all()

    return jsonify([
        {
            "id": migration.id,
            "revision": migration.revision,
            "status": migration.status,
            "direction": migration.direction
        }
        for migration in migrations
    ])


@bp.route('/migrations', methods=['POST'])
def create_migration():
    payload = request.json or {}

    migration = MigrationService.record_migration(
        revision=payload.get("revision"),
        description=payload.get("description"),
        applied_by=payload.get("applied_by"),
    )

    return jsonify({
        "id": migration.id,
        "revision": migration.revision,
        "status": migration.status,
        "direction": migration.direction,
    }), 201


@bp.route('/backups', methods=['GET'])
def list_backups():
    backups = BackupRecord.query.all()

    return jsonify([
        {
            "id": backup.id,
            "backup_type": backup.backup_type,
            "status": backup.status,
            "file_name": backup.file_name
        }
        for backup in backups
    ])


@bp.route('/backups', methods=['POST'])
def create_backup():
    payload = request.json or {}

    backup = BackupService.create_backup_record(
        backup_type=payload.get("backup_type", "full"),
        storage_location=payload.get("storage_location"),
        file_name=payload.get("file_name"),
    )

    return jsonify({
        "id": backup.id,
        "backup_type": backup.backup_type,
        "status": backup.status,
        "file_name": backup.file_name,
    }), 201

@bp.route('/restores', methods=['GET'])
def list_restores():
    restores = RestoreRecord.query.all()

    return jsonify([
        {
            "id": restore.id,
            "backup_id": restore.backup_id,
            "status": restore.status,
            "verified": restore.verified
        }
        for restore in restores
    ])


@bp.route('/restores', methods=['POST'])
def create_restore():
    payload = request.json or {}

    restore = RestoreService.start_restore(
        backup_id=payload.get("backup_id"),
    )

    return jsonify({
        "id": restore.id,
        "backup_id": restore.backup_id,
        "status": restore.status,
        "verified": restore.verified,
    }), 201
