from datetime import datetime

from ...extensions import db
from ...models.quality_gate import QualityGate
from ...models.coverage_report import CoverageReport


class QualityGateService:
    """Evaluate quality gates against test runs and coverage reports."""

    @staticmethod
    def evaluate_gate(gate_id: int, run_id: int | None = None):
        gate = QualityGate.query.get(gate_id)
        if not gate:
            raise ValueError(f'QualityGate {gate_id} not found')

        result = {
            'gate_id': gate_id,
            'passed': True,
            'reasons': [],
        }

        if gate.min_coverage is not None and run_id is not None:
            cov = CoverageReport.query.filter_by(run_id=run_id).order_by(CoverageReport.generated_at.desc()).first()
            perc = cov.coverage_percent if cov else 0.0
            if perc < gate.min_coverage:
                result['passed'] = False
                result['reasons'].append(f'Coverage {perc} < required {gate.min_coverage}')

        if gate.require_tests_passed and run_id is not None:
            from ...models.test_run import TestRun
            tr = TestRun.query.get(run_id)
            if tr and tr.failed and tr.failed > 0:
                result['passed'] = False
                result['reasons'].append(f'{tr.failed} tests failed')

        if gate.require_lint:
            # Placeholder: lint status should be part of run metadata or external system
            result['reasons'].append('Lint requirement not checked (placeholder)')

        if gate.require_static_analysis:
            result['reasons'].append('Static analysis not checked (placeholder)')

        return result

    @staticmethod
    def list_gates():
        return QualityGate.query.order_by(QualityGate.name).all()
