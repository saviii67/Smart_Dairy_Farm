from datetime import datetime, date

from ...extensions import db
from ...models.report import Report
from ...models.report_template import ReportTemplate
from ...models.scheduled_report import ScheduledReport
from ...models.production_record import ProductionRecord
from ...models.health_event import HealthEvent
from ...models.inventory_item import InventoryItem
from ...models.purchase_order import PurchaseOrder
from ...models.task import Task
from ...models.vaccination_record import VaccinationRecord


class ReportService:
    """Core report generation logic for supported reporting domains."""

    REPORT_TYPES = {
        'operational': 'Operational report',
        'compliance': 'Compliance report',
        'financial': 'Financial report',
        'production': 'Production report',
        'health': 'Health report',
        'inventory': 'Inventory report',
    }

    @classmethod
    def create_report(cls, report_type: str, name: str, description: str | None = None, parameters: dict | None = None, template_id: int | None = None, generated_by_id: int | None = None, period_start: date | None = None, period_end: date | None = None):
        report = Report(
            report_type=report_type,
            name=name,
            description=description,
            status='pending',
            report_period=f'{period_start} to {period_end}' if period_start and period_end else None,
            period_start=period_start,
            period_end=period_end,
            parameters=parameters or {},
            template_id=template_id,
            generated_by_id=generated_by_id,
        )
        db.session.add(report)
        db.session.commit()
        return report

    @classmethod
    def generate_report(cls, report_id: int):
        report = Report.query.get(report_id)
        if not report:
            raise ValueError(f'Report with id {report_id} not found.')

        report.status = 'running'
        report.generated_at = datetime.utcnow()
        db.session.commit()

        try:
            payload = cls._gather_report_data(report)
            report.summary_data = payload.get('summary_data')
            report.detailed_data = payload.get('detailed_data')
            report.status = 'completed'
            report.completed_at = datetime.utcnow()
            report.error_message = None
            db.session.commit()
        except Exception as exc:
            report.status = 'failed'
            report.error_message = str(exc)
            report.completed_at = datetime.utcnow()
            db.session.commit()
            raise

        return report

    @classmethod
    def _gather_report_data(cls, report: Report) -> dict:
        if report.report_type == 'operational':
            return cls._build_operational_report(report)
        if report.report_type == 'compliance':
            return cls._build_compliance_report(report)
        if report.report_type == 'financial':
            return cls._build_financial_report(report)
        if report.report_type == 'production':
            return cls._build_production_report(report)
        if report.report_type == 'health':
            return cls._build_health_report(report)
        if report.report_type == 'inventory':
            return cls._build_inventory_report(report)

        return {
            'summary_data': {'message': 'Unsupported report type.'},
            'detailed_data': {},
        }

    @classmethod
    def _build_operational_report(cls, report: Report) -> dict:
        task_count = Task.query.count()
        open_tasks = Task.query.filter(Task.status != 'completed').count()

        return {
            'summary_data': {
                'report_type': 'operational',
                'task_count': task_count,
                'open_tasks': open_tasks,
            },
            'detailed_data': {
                'note': 'Operational report foundation with task and operations summaries.',
            },
        }

    @classmethod
    def _build_compliance_report(cls, report: Report) -> dict:
        query = VaccinationRecord.query
        if report.period_end:
            query = query.filter(VaccinationRecord.next_due_date <= report.period_end)
        upcoming_vaccines = query.count()

        return {
            'summary_data': {
                'report_type': 'compliance',
                'upcoming_vaccinations': upcoming_vaccines,
                'active_schedules': ScheduledReport.query.filter_by(active=True).count(),
            },
            'detailed_data': {
                'note': 'Compliance reporting foundation. Future versions will include certificates and inspections.',
            },
        }

    @classmethod
    def _build_financial_report(cls, report: Report) -> dict:
        total_purchase_orders = PurchaseOrder.query.count()
        total_spend = db.session.query(db.func.sum(PurchaseOrder.total_cost)).scalar() or 0.0

        return {
            'summary_data': {
                'report_type': 'financial',
                'total_purchase_orders': total_purchase_orders,
                'total_spend': total_spend,
            },
            'detailed_data': {
                'note': 'Financial report foundation powered by purchase order data.',
            },
        }

    @classmethod
    def _build_production_report(cls, report: Report) -> dict:
        query = ProductionRecord.query
        if report.period_start and report.period_end:
            query = query.filter(ProductionRecord.record_date.between(report.period_start, report.period_end))

        records = query.all()
        total_yield = sum(r.total_daily_yield_liters or 0.0 for r in records)

        return {
            'summary_data': {
                'report_type': 'production',
                'record_count': len(records),
                'total_yield_liters': total_yield,
            },
            'detailed_data': {
                'records': [
                    {
                        'cow_id': r.cow_id,
                        'record_date': str(r.record_date),
                        'total_yield_liters': r.total_daily_yield_liters,
                    }
                    for r in records
                ],
            },
        }

    @classmethod
    def _build_health_report(cls, report: Report) -> dict:
        query = HealthEvent.query
        if report.period_start and report.period_end:
            query = query.filter(HealthEvent.reported_at.between(report.period_start, report.period_end))

        events = query.all()
        open_events = sum(1 for event in events if event.status != 'closed')

        return {
            'summary_data': {
                'report_type': 'health',
                'event_count': len(events),
                'open_event_count': open_events,
            },
            'detailed_data': {
                'events': [
                    {
                        'cow_id': event.cow_id,
                        'status': event.status,
                        'reported_at': str(event.reported_at),
                    }
                    for event in events
                ],
            },
        }

    @classmethod
    def _build_inventory_report(cls, report: Report) -> dict:
        items = InventoryItem.query.all()
        total_items = len(items)
        low_stock = [item.name for item in items if item.quantity_on_hand is not None and item.reorder_level is not None and item.quantity_on_hand <= item.reorder_level]

        return {
            'summary_data': {
                'report_type': 'inventory',
                'total_items': total_items,
                'low_stock_count': len(low_stock),
            },
            'detailed_data': {
                'low_stock_items': low_stock,
            },
        }

    @classmethod
    def get_report_history(cls, report_type: str | None = None, limit: int = 50):
        query = Report.query.order_by(Report.created_at.desc())
        if report_type:
            query = query.filter_by(report_type=report_type)
        return query.limit(limit).all()
