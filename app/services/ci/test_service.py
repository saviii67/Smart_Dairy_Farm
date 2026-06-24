from datetime import datetime

from ...extensions import db
from ...models.test_suite import TestSuite
from ...models.test_case import TestCase
from ...models.test_run import TestRun
from ...models.test_result import TestResult


class TestService:
    """Manages test suites, cases and recording test runs/results."""

    @staticmethod
    def create_suite(name: str, description: str | None = None, suite_type: str = 'unit', tags: dict | None = None):
        s = TestSuite(name=name, description=description, suite_type=suite_type, tags=tags or {})
        db.session.add(s)
        db.session.commit()
        return s

    @staticmethod
    def add_case(suite_id: int, name: str, description: str | None = None, case_type: str = 'unit', labels: dict | None = None):
        c = TestCase(suite_id=suite_id, name=name, description=description, case_type=case_type, labels=labels or {})
        db.session.add(c)
        db.session.commit()
        return c

    @staticmethod
    def start_run(suite_id: int | None = None, initiated_by_id: int | None = None, metadata: dict | None = None):
        run = TestRun(suite_id=suite_id, initiated_by_id=initiated_by_id, started_at=datetime.utcnow(), status='running', metadata=metadata or {})
        db.session.add(run)
        db.session.commit()
        return run

    @staticmethod
    def record_result(run_id: int, case_id: int, outcome: str, started_at: datetime | None = None, completed_at: datetime | None = None, error_message: str | None = None, traceback: str | None = None, metadata: dict | None = None):
        res = TestResult(
            run_id=run_id,
            case_id=case_id,
            outcome=outcome,
            error_message=error_message,
            traceback=traceback,
            started_at=started_at,
            completed_at=completed_at,
            duration_seconds=(completed_at - started_at).total_seconds() if started_at and completed_at else None,
            metadata=metadata or {},
        )
        db.session.add(res)
        db.session.commit()
        return res

    @staticmethod
    def complete_run(run_id: int):
        run = TestRun.query.get(run_id)
        if not run:
            raise ValueError(f'TestRun {run_id} not found')
        results = TestResult.query.filter_by(run_id=run_id).all()
        run.total_cases = len(results)
        run.passed = sum(1 for r in results if r.outcome == 'passed')
        run.failed = sum(1 for r in results if r.outcome == 'failed')
        run.completed_at = datetime.utcnow()
        run.duration_seconds = (run.completed_at - run.started_at).total_seconds() if run.started_at else None
        run.status = 'completed' if run.failed == 0 else 'failed'
        db.session.commit()
        return run
