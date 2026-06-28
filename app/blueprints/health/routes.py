from flask import jsonify, request
from . import bp
from ...services.health.disease_service import DiseaseService
from ...services.health.treatment_service import TreatmentService
from ...services.health.vaccination_service import VaccinationService
from ...services.health.visit_service import VisitService
from ...services.health.health_event_service import HealthEventService
from ...services.health.vaccination_service import VaccinationService

from ...models.health_event import HealthEvent
from ...models.vaccination_record import VaccinationRecord

from datetime import datetime

from ...models.health_event import HealthEvent

@bp.route('/health-events', methods=['GET'])
def list_health_events():
    events = HealthEvent.query.all()

    return jsonify([
        {
            "id": event.id,
            "status": event.status,
            "severity": event.severity,
            "symptoms": event.symptoms
        }
        for event in events
    ])

@bp.route('/health-events', methods=['POST'])
def create_health_event():
    payload = request.json or {}

    occurred_at = payload.get("occurred_at")
    if occurred_at:
        occurred_at = datetime.fromisoformat(occurred_at)

    event = HealthEventService.record_event(
        cow_id=payload.get("cow_id"),
        symptoms=payload.get("symptoms"),
        disease_id=payload.get("disease_id"),
        occurred_at=occurred_at,
        reported_by_id=payload.get("reported_by_id"),
        source=payload.get("source", "clinical"),
        severity=payload.get("severity"),
        notes=payload.get("notes"),
    )

    return jsonify({
        "id": event.id,
        "cow_id": event.cow_id,
        "status": event.status,
        "symptoms": event.symptoms,
    }), 201

from ...models.vaccination_record import VaccinationRecord

@bp.route('/vaccinations', methods=['GET'])
def list_vaccinations():
    vaccinations = VaccinationRecord.query.all()

    return jsonify([
        {
            "id": vaccination.id,
            "vaccine_name": vaccination.vaccine_name,
            "administered_at": str(vaccination.administered_at),
            "next_due_date": vaccination.next_due_date
        }
        for vaccination in vaccinations
    ])


@bp.route('/vaccinations', methods=['POST'])
def create_vaccination():
    payload = request.json or {}

    next_due_date = payload.get("next_due_date")
    if next_due_date:
        next_due_date = datetime.fromisoformat(next_due_date)

    record = VaccinationService.record_vaccination(
        cow_id=payload.get("cow_id"),
        vaccine_name=payload.get("vaccine_name"),
        administered_by_id=payload.get("administered_by_id"),
        disease_id=payload.get("disease_id"),
        batch_number=payload.get("batch_number"),
        dose_ml=payload.get("dose_ml"),
        route=payload.get("route"),
        site=payload.get("site"),
        next_due_date=next_due_date,
        withdrawal_period_days=payload.get("withdrawal_period_days"),
        notes=payload.get("notes"),
    )

    return jsonify({
        "id": record.id,
        "cow_id": record.cow_id,
        "vaccine_name": record.vaccine_name,
        "status": record.status,
    }), 201