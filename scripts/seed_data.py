"""Seed development and testing data for the Smart Dairy Farm app.

Run with:
    python -m scripts.seed_data
"""

from datetime import date, datetime, time, timedelta

from app import create_app
from app.extensions import db
from app.models.alert import Alert
from app.models.alert_rule import AlertRule
from app.models.attendance import Attendance
from app.models.breed import Breed
from app.models.cow import Cow
from app.models.device import Device
from app.models.disease import Disease
from app.models.expense_record import ExpenseRecord
from app.models.export_job import ExportJob
from app.models.feed import Feed
from app.models.feed_consumption import FeedConsumption
from app.models.feed_schedule import FeedSchedule
from app.models.health_event import HealthEvent
from app.models.income_record import IncomeRecord
from app.models.inventory_item import InventoryItem
from app.models.invoice import Invoice
from app.models.milk_quality import MilkQuality
from app.models.milking_session import MilkingSession
from app.models.notification import Notification
from app.models.payment import Payment
from app.models.processed_telemetry import ProcessedTelemetry
from app.models.purchase_order import PurchaseOrder
from app.models.purchase_order_item import PurchaseOrderItem
from app.models.ration_formulation import RationFormulation
from app.models.ration_ingredient import RationIngredient
from app.models.report import Report
from app.models.roles import Role
from app.models.sensor_data import SensorData
from app.models.task import Task
from app.models.transaction import Transaction
from app.models.user import (
    ROLE_FARM_MANAGER,
    ROLE_FARM_OWNER,
    ROLE_VETERINARIAN,
    ROLE_WORKER,
    User,
)
from app.models.user_role import UserRole
from app.models.vaccination_record import VaccinationRecord


NOW = datetime(2026, 6, 23, 8, 0, 0)
TODAY = NOW.date()


def get_or_create(model, defaults=None, **lookup):
    """Return an existing row by lookup, or create it with defaults."""
    instance = model.query.filter_by(**lookup).first()
    if instance:
        return instance, False
    values = {**lookup, **(defaults or {})}
    instance = model(**values)
    db.session.add(instance)
    return instance, True


def seed_users_and_roles():
    roles = {
        'farm_owner': 'Full farm administration access',
        'farm_manager': 'Daily operations and herd management',
        'worker': 'Field operations and task completion',
        'veterinarian': 'Health records and veterinary workflows',
    }
    role_rows = {}
    for name, description in roles.items():
        role, _created = get_or_create(Role, name=name, defaults={'description': description})
        role_rows[name] = role

    users = [
        ('owner@smartdairy.test', ROLE_FARM_OWNER),
        ('manager@smartdairy.test', ROLE_FARM_MANAGER),
        ('worker@smartdairy.test', ROLE_WORKER),
        ('vet@smartdairy.test', ROLE_VETERINARIAN),
    ]
    user_rows = {}
    for email, role_name in users:
        user, created = get_or_create(User, email=email, defaults={'role': role_name, 'active': True})
        if created:
            user.set_password('ChangeMe123!')
        user_rows[role_name] = user

        role = role_rows[role_name]
        db.session.flush()
        get_or_create(UserRole, user_id=user.id, role_id=role.id)

    return user_rows


def seed_farms_herds_and_cows():
    gir, _created = get_or_create(
        Breed,
        name='Gir',
        defaults={'category': 'indigenous', 'description': 'Heat-tolerant dairy breed'},
    )
    hf, _created = get_or_create(
        Breed,
        name='Holstein Friesian Cross',
        defaults={'category': 'crossbreed', 'description': 'High-yield dairy crossbreed'},
    )

    cows = {}
    cow_specs = [
        {
            'animal_id': 'SDF-COW-001',
            'rfid_number': 'RFID-SDF-001',
            'ear_tag_number': 'EAR-001',
            'electronic_collar_id': 'COLLAR-001',
            'breed': gir,
            'gender': 'female',
            'date_of_birth': date(2021, 2, 14),
            'purchase_date': date(2022, 1, 10),
            'source_farm': 'Green Valley Dairy',
            'ownership_details': 'Smart Dairy Farm - milking herd',
            'location': 'Shed A',
        },
        {
            'animal_id': 'SDF-COW-002',
            'rfid_number': 'RFID-SDF-002',
            'ear_tag_number': 'EAR-002',
            'electronic_collar_id': 'COLLAR-002',
            'breed': hf,
            'gender': 'female',
            'date_of_birth': date(2020, 9, 4),
            'purchase_date': date(2021, 11, 18),
            'source_farm': 'North Ridge Dairy',
            'ownership_details': 'Smart Dairy Farm - high yield herd',
            'location': 'Shed B',
        },
    ]

    for spec in cow_specs:
        breed = spec.pop('breed')
        cow, _created = get_or_create(
            Cow,
            animal_id=spec['animal_id'],
            defaults={**spec, 'breed_id': breed.id, 'active': True},
        )
        cows[cow.animal_id] = cow

    return cows


def seed_devices_and_sensors(cows):
    devices = {}
    for cow in cows.values():
        suffix = cow.animal_id.rsplit('-', 1)[-1]
        device, _created = get_or_create(
            Device,
            device_id=f'ACT-{suffix}',
            defaults={
                'device_type': 'activity_collar',
                'manufacturer': 'DairySense',
                'model': 'DS-Collar-2',
                'installed_at': NOW - timedelta(days=90),
                'last_seen_at': NOW,
                'herd_asset_id': cow.id,
            },
        )
        devices[cow.animal_id] = device

        get_or_create(
            SensorData,
            device_id=device.device_id,
            data_type='activity',
            recorded_at=NOW - timedelta(minutes=15),
            defaults={
                'value': '72',
                'unit': 'steps_per_hour',
                'herd_asset_id': cow.id,
            },
        )

        get_or_create(
            ProcessedTelemetry,
            device_id=device.device_id,
            data_type='activity',
            recorded_at=NOW - timedelta(minutes=15),
            defaults={
                'device_instance_id': device.id,
                'herd_asset_id': cow.id,
                'raw_value': '72',
                'raw_unit': 'steps_per_hour',
                'normalized_value': 72.0,
                'normalized_unit': 'steps_per_hour',
                'status': 'normalized',
                'notes': 'Sample normalized activity reading',
            },
        )

    return devices


def seed_milking(cows, devices):
    sessions = {}
    for cow in cows.values():
        device = devices[cow.animal_id]
        session, _created = get_or_create(
            MilkingSession,
            cow_id=cow.id,
            shift='morning',
            session_date=TODAY,
            defaults={
                'device_id': device.id,
                'session_type': 'milking',
                'started_at': NOW - timedelta(hours=2),
                'ended_at': NOW - timedelta(hours=1, minutes=45),
                'yield_liters': 12.4 if cow.animal_id.endswith('001') else 15.1,
                'duration_seconds': 900,
                'status': 'completed',
                'reconciliation_status': 'matched',
                'notes': 'Seeded morning milking session',
            },
        )
        sessions[cow.animal_id] = session

        telemetry = ProcessedTelemetry.query.filter_by(
            device_id=device.device_id,
            data_type='activity',
            recorded_at=NOW - timedelta(minutes=15),
        ).first()
        db.session.flush()
        get_or_create(
            MilkQuality,
            milking_session_id=session.id,
            defaults={
                'device_id': device.id,
                'processed_telemetry_id': telemetry.id if telemetry else None,
                'recorded_at': session.ended_at or NOW,
                'fat_percentage': 4.1,
                'protein_percentage': 3.3,
                'lactose_percentage': 4.7,
                'snf_percentage': 8.6,
                'density': 1.032,
                'quality_status': 'normal',
                'notes': 'Sample milk quality record',
            },
        )

    return sessions


def seed_feeding(cows, devices):
    silage, _created = get_or_create(
        Feed,
        name='Maize Silage',
        defaults={
            'category': 'roughage',
            'subcategory': 'silage',
            'description': 'Fermented maize forage',
            'dry_matter_percentage': 35.0,
            'tdn_percentage': 68.0,
            'crude_protein_percentage': 8.5,
            'cost_per_kg': 3.2,
            'availability': 'year_round',
        },
    )
    concentrate, _created = get_or_create(
        Feed,
        name='Lactation Concentrate',
        defaults={
            'category': 'concentrate',
            'subcategory': 'lactation',
            'description': 'Balanced concentrate for lactating cows',
            'dry_matter_percentage': 90.0,
            'tdn_percentage': 72.0,
            'crude_protein_percentage': 18.0,
            'cost_per_kg': 24.0,
            'availability': 'year_round',
        },
    )

    ration = None
    for cow in cows.values():
        ration, _created = get_or_create(
            RationFormulation,
            cow_id=cow.id,
            formulation_date=TODAY,
            defaults={
                'effective_from': TODAY,
                'body_weight_kg': 430.0,
                'estimated_milk_yield_liters': 14.0,
                'lactation_stage': 'mid',
                'pregnancy_status': 'not_pregnant',
                'total_dry_matter_kg': 12.5,
                'total_tdn_kg': 7.6,
                'total_crude_protein_kg': 1.5,
                'status': 'active',
                'notes': 'Sample lactation ration',
            },
        )
        db.session.flush()
        get_or_create(
            RationIngredient,
            ration_formulation_id=ration.id,
            feed_id=silage.id,
            defaults={'quantity_kg': 18.0, 'percentage_of_ration': 75.0},
        )
        get_or_create(
            RationIngredient,
            ration_formulation_id=ration.id,
            feed_id=concentrate.id,
            defaults={'quantity_kg': 6.0, 'percentage_of_ration': 25.0},
        )
        schedule, _created = get_or_create(
            FeedSchedule,
            cow_id=cow.id,
            feed_id=silage.id,
            scheduled_date=TODAY,
            defaults={
                'ration_formulation_id': ration.id,
                'scheduled_time': time(9, 30),
                'quantity_kg': 18.0,
                'served_quantity_kg': 18.0,
                'status': 'served',
            },
        )
        db.session.flush()
        get_or_create(
            FeedConsumption,
            cow_id=cow.id,
            feed_id=silage.id,
            consumption_date=TODAY,
            defaults={
                'feed_schedule_id': schedule.id,
                'device_id': devices[cow.animal_id].id,
                'consumption_time': NOW + timedelta(hours=2),
                'quantity_offered_kg': 18.0,
                'quantity_consumed_kg': 16.7,
                'quantity_refused_kg': 1.3,
                'consumption_percentage': 92.8,
                'source': 'manual',
                'status': 'recorded',
            },
        )

    return {'silage': silage, 'concentrate': concentrate, 'ration': ration}


def seed_health(cows, users):
    disease, _created = get_or_create(
        Disease,
        name='Foot and Mouth Disease',
        defaults={
            'code': 'FMD',
            'description': 'Viral disease monitored through routine vaccination',
            'category': 'viral',
            'infectious': True,
            'active': True,
        },
    )
    vet = users[ROLE_VETERINARIAN]
    cow = cows['SDF-COW-001']
    event, _created = get_or_create(
        HealthEvent,
        cow_id=cow.id,
        reported_at=NOW - timedelta(days=1),
        defaults={
            'disease_id': disease.id,
            'occurred_at': NOW - timedelta(days=1, hours=2),
            'symptoms': 'Mild lameness observed during morning inspection',
            'diagnosis': 'Observation recommended; no acute infection signs',
            'diagnosed_by_id': vet.id,
            'diagnosis_confirmed': False,
            'status': 'open',
            'severity': 'low',
            'source': 'clinical',
        },
    )
    get_or_create(
        VaccinationRecord,
        cow_id=cow.id,
        vaccine_name='FMD Vaccine',
        administered_at=NOW - timedelta(days=30),
        defaults={
            'disease_id': disease.id,
            'administered_by_id': vet.id,
            'batch_number': 'FMD-BATCH-2026-01',
            'dose_ml': 2.0,
            'route': 'subcutaneous',
            'site': 'neck',
            'next_due_date': TODAY + timedelta(days=150),
            'withdrawal_period_days': 0,
            'status': 'completed',
        },
    )
    return event


def seed_inventory_and_purchase_orders(users, feeds):
    manager = users[ROLE_FARM_MANAGER]
    silage_item, _created = get_or_create(
        InventoryItem,
        name='Maize Silage Stock',
        defaults={
            'item_type': 'feed',
            'category': 'roughage',
            'feed_id': feeds['silage'].id,
            'quantity_on_hand': 1250.0,
            'unit': 'kg',
            'reorder_level': 300.0,
            'supplier': 'Green Fodder Cooperative',
            'location': 'Feed Store 1',
        },
    )
    vaccine_item, _created = get_or_create(
        InventoryItem,
        name='FMD Vaccine Vials',
        defaults={
            'item_type': 'medicine',
            'category': 'vaccine',
            'medicine_name': 'FMD Vaccine',
            'quantity_on_hand': 24.0,
            'unit': 'vial',
            'reorder_level': 10.0,
            'supplier': 'VetCare Supplies',
            'location': 'Cold Storage',
        },
    )
    order, _created = get_or_create(
        PurchaseOrder,
        order_number='PO-SDF-2026-001',
        defaults={
            'created_by_id': manager.id,
            'supplier': 'Green Fodder Cooperative',
            'order_date': TODAY,
            'expected_delivery_date': TODAY + timedelta(days=3),
            'status': 'pending',
            'total_cost': 9600.0,
            'notes': 'Seed purchase order for feed replenishment',
        },
    )
    db.session.flush()
    get_or_create(
        PurchaseOrderItem,
        purchase_order_id=order.id,
        inventory_item_id=silage_item.id,
        defaults={'quantity': 3000.0, 'unit_price': 3.2, 'total_price': 9600.0},
    )
    get_or_create(
        PurchaseOrderItem,
        purchase_order_id=order.id,
        inventory_item_id=vaccine_item.id,
        defaults={'quantity': 12.0, 'unit_price': 180.0, 'total_price': 2160.0},
    )
    return order


def seed_alerts_and_notifications(users, health_event):
    rule, _created = get_or_create(
        AlertRule,
        name='Low Feed Inventory',
        defaults={
            'description': 'Warn when feed inventory falls below reorder level',
            'source_type': 'inventory',
            'metric': 'quantity_on_hand',
            'threshold_operator': '<',
            'threshold_value': 300.0,
            'severity': 'warning',
            'enabled': True,
        },
    )
    alert, _created = get_or_create(
        Alert,
        rule_id=rule.id,
        source_type='health_event',
        source_id=health_event.id,
        defaults={
            'description': 'Follow up on mild lameness observation',
            'severity': 'warning',
            'status': 'active',
            'escalation_level': 0,
        },
    )
    manager = users[ROLE_FARM_MANAGER]
    db.session.flush()
    get_or_create(
        Notification,
        alert_id=alert.id,
        channel='email',
        recipient=manager.email,
        defaults={
            'sent_at': NOW,
            'status': 'sent',
            'delivered_at': NOW + timedelta(minutes=1),
        },
    )


def seed_scheduling(users, cows):
    manager = users[ROLE_FARM_MANAGER]
    worker = users[ROLE_WORKER]
    cow = cows['SDF-COW-001']
    get_or_create(
        Task,
        title='Inspect Shed A water troughs',
        due_date=TODAY,
        defaults={
            'description': 'Check water level, clean trough, and log observations',
            'created_by_id': manager.id,
            'assigned_to_id': worker.id,
            'priority': 'medium',
            'status': 'open',
            'start_at': NOW + timedelta(hours=1),
            'task_type': 'maintenance',
            'related_entity_type': 'cow',
            'related_entity_id': cow.id,
            'notes': 'Seeded task assignment',
        },
    )
    get_or_create(
        Attendance,
        user_id=worker.id,
        attendance_date=TODAY,
        defaults={
            'check_in_at': datetime.combine(TODAY, time(7, 45)),
            'check_out_at': None,
            'status': 'present',
            'notes': 'Seed attendance record',
        },
    )


def seed_billing(users, sessions):
    manager = users[ROLE_FARM_MANAGER]
    invoice, _created = get_or_create(
        Invoice,
        invoice_number='INV-SDF-2026-001',
        defaults={
            'invoice_type': 'customer_invoice',
            'party_name': 'City Milk Collection Center',
            'party_contact': 'accounts@citymilk.test',
            'invoice_date': TODAY,
            'due_date': TODAY + timedelta(days=7),
            'total_amount': 8425.0,
            'balance_due': 0.0,
            'currency': 'INR',
            'status': 'paid',
            'notes': 'Seed invoice for morning milk delivery',
            'created_by_id': manager.id,
        },
    )
    db.session.flush()
    get_or_create(
        Payment,
        invoice_id=invoice.id,
        payment_reference='PAY-SDF-2026-001',
        defaults={
            'payment_date': TODAY,
            'amount': 8425.0,
            'currency': 'INR',
            'payment_method': 'bank_transfer',
            'status': 'completed',
            'created_by_id': manager.id,
        },
    )
    get_or_create(
        Transaction,
        transaction_type='milk_sale',
        related_model='Invoice',
        related_id=invoice.id,
        defaults={
            'amount': 8425.0,
            'currency': 'INR',
            'transaction_date': TODAY,
            'debit_credit': 'credit',
            'description': 'Milk sale invoice payment',
            'created_by_id': manager.id,
        },
    )
    first_session = next(iter(sessions.values()))
    get_or_create(
        IncomeRecord,
        source='milk_sales',
        category='daily_collection',
        received_at=NOW,
        defaults={
            'amount': 8425.0,
            'currency': 'INR',
            'description': 'Daily milk collection income',
            'related_entity_type': 'milking_session',
            'related_entity_id': first_session.id,
            'created_by_id': manager.id,
        },
    )
    get_or_create(
        ExpenseRecord,
        category='feed_purchase',
        incurred_at=NOW,
        defaults={
            'amount': 9600.0,
            'currency': 'INR',
            'vendor': 'Green Fodder Cooperative',
            'description': 'Feed replenishment purchase order',
            'related_entity_type': 'purchase_order',
            'related_entity_id': None,
            'created_by_id': manager.id,
            'status': 'recorded',
        },
    )
    report, _created = get_or_create(
    Report,
    name='Daily Milk Production',
    report_type='milk',
    defaults={
        'status': 'completed'
    },
)

    get_or_create(
    ExportJob,
    report_id=report.id,
    file_name='daily_milk_report.pdf',
    defaults={
        'export_format': 'pdf',
        'status': 'completed'
    },
)


def seed_all():
    """Seed all development data and commit once relationships are valid."""
    users = seed_users_and_roles()
    db.session.flush()
    cows = seed_farms_herds_and_cows()
    db.session.flush()
    devices = seed_devices_and_sensors(cows)
    db.session.flush()
    sessions = seed_milking(cows, devices)
    db.session.flush()
    feeds = seed_feeding(cows, devices)
    db.session.flush()
    health_event = seed_health(cows, users)
    db.session.flush()
    purchase_order = seed_inventory_and_purchase_orders(users, feeds)
    db.session.flush()
    seed_alerts_and_notifications(users, health_event)
    seed_scheduling(users, cows)
    seed_billing(users, sessions)
    db.session.flush()

    expense = ExpenseRecord.query.filter_by(
        category='feed_purchase',
        vendor='Green Fodder Cooperative',
        incurred_at=NOW,
    ).first()
    if expense and purchase_order:
        expense.related_id = purchase_order.id

    db.session.commit()


def main():
    app = create_app()
    with app.app_context():
        seed_all()
    print('Seed data loaded.')


if __name__ == '__main__':
    main()
