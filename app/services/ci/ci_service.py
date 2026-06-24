from datetime import datetime

from ...extensions import db
from .test_service import TestService
from .coverage_service import CoverageService
from .quality_gate_service import QualityGateService
from .pipeline_service import PipelineService
from .build_service import BuildService


class CIService:
    """High-level orchestration for running tests, recording coverage, evaluating gates, and triggering pipelines."""

    @staticmethod
    def run_suite_and_evaluate(suite_id: int, initiated_by_id: int | None = None, gate_id: int | None = None):
        # Start test run
        run = TestService.start_run(suite_id=suite_id, initiated_by_id=initiated_by_id)

        # Placeholder: execute test cases via external runner and record results
        # For now mark run as completed with zero results
        TestService.complete_run(run.id)

        # Placeholder coverage recording (0)
        cov = CoverageService.record_coverage(run.id, total_lines=0, covered_lines=0, report_json={})

        gate_result = None
        if gate_id:
            gate_result = QualityGateService.evaluate_gate(gate_id, run_id=run.id)

        # Optionally trigger a pipeline if gate passes
        pipeline_run = None
        if gate_result is None or gate_result.get('passed'):
            # find default pipeline for repo or use a placeholder
            pipeline_run = None

        return {
            'run': run,
            'coverage': cov,
            'gate_result': gate_result,
            'pipeline_run': pipeline_run,
        }
