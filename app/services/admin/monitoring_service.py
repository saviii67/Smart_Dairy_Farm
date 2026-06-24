from ...models.system_health_check import SystemHealthCheck
from ...models.audit_log import AuditLog


class MonitoringService:
    """Supports system monitoring data and health check summaries."""

    @staticmethod
    def record_health_check(component: str, status: str, details: dict | None = None):
        check = SystemHealthCheck(
            component=component,
            status=status,
            details=details or {},
        )
        check.save = lambda: None
        return check

    @staticmethod
    def get_health_checks(component: str | None = None, limit: int = 50):
        query = SystemHealthCheck.query.order_by(SystemHealthCheck.checked_at.desc())
        if component:
            query = query.filter_by(component=component)
        return query.limit(limit).all()

    @staticmethod
    def get_recent_errors(limit: int = 50):
        return AuditLog.query.filter(AuditLog.status == 'error').order_by(AuditLog.created_at.desc()).limit(limit).all()
