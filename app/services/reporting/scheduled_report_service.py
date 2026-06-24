from datetime import datetime, timedelta

from ...extensions import db
from ...models.scheduled_report import ScheduledReport
from ...models.report import Report
from ...models.report_template import ReportTemplate
from .report_service import ReportService


class ScheduledReportService:
    """Schedules reports for daily, weekly, and monthly automatic generation."""

    FREQUENCIES = ('daily', 'weekly', 'monthly')

    @classmethod
    def create_schedule(cls, name: str, template_id: int | None = None, frequency: str = 'daily', schedule_settings: dict | None = None, next_run_at: datetime | None = None, recipient_emails: list[str] | None = None, created_by_id: int | None = None):
        if frequency not in cls.FREQUENCIES:
            raise ValueError(f'Unsupported frequency: {frequency}')

        schedule = ScheduledReport(
            name=name,
            template_id=template_id,
            schedule_frequency=frequency,
            schedule_settings=schedule_settings or {},
            next_run_at=next_run_at or cls._default_next_run(frequency),
            recipient_emails=recipient_emails or [],
            created_by_id=created_by_id,
            active=True,
            last_run_status='pending',
        )
        db.session.add(schedule)
        db.session.commit()
        return schedule

    @classmethod
    def run_due_schedules(cls):
        now = datetime.utcnow()
        schedules = ScheduledReport.query.filter(ScheduledReport.active == True, ScheduledReport.next_run_at <= now).all()
        results = []

        for schedule in schedules:
            try:
                report = cls._run_schedule(schedule)
                schedule.last_run_status = 'completed'
                schedule.last_run_at = datetime.utcnow()
                schedule.next_run_at = cls._compute_next_run(schedule.schedule_frequency, schedule.next_run_at or now)
                schedule.last_run_message = f'Report {report.id} generated successfully.'
                db.session.commit()
                results.append(report)
            except Exception as exc:
                schedule.last_run_status = 'failed'
                schedule.last_run_at = datetime.utcnow()
                schedule.last_run_message = str(exc)
                schedule.next_run_at = cls._compute_next_run(schedule.schedule_frequency, schedule.next_run_at or now)
                db.session.commit()

        return results

    @classmethod
    def _run_schedule(cls, schedule: ScheduledReport):
        template = ReportTemplate.query.get(schedule.template_id) if schedule.template_id else None
        report_name = f'{schedule.name} - {schedule.schedule_frequency.capitalize()}'
        report = ReportService.create_report(
            report_type=template.report_type if template else 'operational',
            name=report_name,
            description=template.description if template else f'Scheduled {schedule.schedule_frequency} report.',
            parameters=template.configuration if template else {},
            template_id=template.id if template else None,
            period_start=schedule.next_run_at.date() if schedule.next_run_at else None,
            period_end=(schedule.next_run_at + timedelta(days=1)).date() if schedule.next_run_at else None,
        )
        return ReportService.generate_report(report.id)

    @classmethod
    def _default_next_run(cls, frequency: str):
        now = datetime.utcnow()
        if frequency == 'daily':
            return now + timedelta(days=1)
        if frequency == 'weekly':
            return now + timedelta(weeks=1)
        if frequency == 'monthly':
            return now + timedelta(days=30)
        return now

    @classmethod
    def _compute_next_run(cls, frequency: str, last_run: datetime):
        if frequency == 'daily':
            return last_run + timedelta(days=1)
        if frequency == 'weekly':
            return last_run + timedelta(weeks=1)
        if frequency == 'monthly':
            return last_run + timedelta(days=30)
        return last_run + timedelta(days=1)

    @classmethod
    def get_schedule_history(cls, limit: int = 50):
        return ScheduledReport.query.order_by(ScheduledReport.updated_at.desc()).limit(limit).all()
