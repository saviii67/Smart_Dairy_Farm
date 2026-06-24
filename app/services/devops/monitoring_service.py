from datetime import datetime
import psutil

from ...extensions import db
from ...models.service_monitor import ServiceMonitor


class MonitoringService:
    """Provides simple process/service monitoring snapshots using psutil."""

    @staticmethod
    def capture_snapshot(service_name: str, details: dict | None = None):
        cpu = psutil.cpu_percent(interval=0.1)
        mem = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent

        rec = ServiceMonitor(
            service_name=service_name,
            status='ok',
            cpu_percent=cpu,
            memory_percent=mem,
            disk_percent=disk,
            details=details or {},
            recorded_at=datetime.utcnow(),
        )
        db.session.add(rec)
        db.session.commit()
        return rec

    @staticmethod
    def recent(service_name: str | None = None, limit: int = 50):
        q = ServiceMonitor.query
        if service_name:
            q = q.filter_by(service_name=service_name)
        return q.order_by(ServiceMonitor.recorded_at.desc()).limit(limit).all()
