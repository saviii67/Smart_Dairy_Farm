from datetime import datetime

from ...extensions import db
from ...models.coverage_report import CoverageReport


class CoverageService:
    """Stores and evaluates coverage reports."""

    @staticmethod
    def record_coverage(run_id: int | None, total_lines: int, covered_lines: int, report_json: dict | None = None):
        percent = (covered_lines / total_lines * 100.0) if total_lines and total_lines > 0 else 0.0
        rec = CoverageReport(run_id=run_id, total_lines=total_lines, covered_lines=covered_lines, coverage_percent=percent, report_json=report_json or {}, generated_at=datetime.utcnow())
        db.session.add(rec)
        db.session.commit()
        return rec

    @staticmethod
    def latest_for_run(run_id: int):
        return CoverageReport.query.filter_by(run_id=run_id).order_by(CoverageReport.generated_at.desc()).first()

    @staticmethod
    def history(limit: int = 50):
        return CoverageReport.query.order_by(CoverageReport.generated_at.desc()).limit(limit).all()
