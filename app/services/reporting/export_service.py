from datetime import datetime
import csv
import json
import os

from ...extensions import db
from ...models.export_job import ExportJob
from ...models.report import Report


class ExportService:
    """Handles exporting report data to CSV, PDF, and Excel metadata foundation."""

    SUPPORTED_FORMATS = ('csv', 'pdf', 'xlsx')

    @classmethod
    def create_export_job(cls, report_id: int, export_format: str, file_name: str, storage_path: str | None = None, file_url: str | None = None, metadata: dict | None = None):
        if export_format not in cls.SUPPORTED_FORMATS:
            raise ValueError(f'Unsupported export format: {export_format}')

        export_job = ExportJob(
            report_id=report_id,
            export_format=export_format,
            file_name=file_name,
            storage_path=storage_path,
            file_url=file_url,
            status='pending',
            metadata=metadata or {},
        )
        db.session.add(export_job)
        db.session.commit()
        return export_job

    @classmethod
    def execute_export(cls, export_job_id: int, output_directory: str):
        job = ExportJob.query.get(export_job_id)
        if not job:
            raise ValueError(f'ExportJob with id {export_job_id} not found.')

        report = Report.query.get(job.report_id)
        if not report:
            raise ValueError(f'Report with id {job.report_id} not found.')

        job.status = 'running'
        job.started_at = datetime.utcnow()
        db.session.commit()

        try:
            if job.export_format == 'csv':
                job.storage_path = cls._export_csv(report, output_directory, job)
            elif job.export_format == 'pdf':
                job.storage_path = cls._export_pdf(report, output_directory, job)
            elif job.export_format == 'xlsx':
                job.storage_path = cls._export_excel(report, output_directory, job)
            else:
                raise ValueError(f'Unsupported export format: {job.export_format}')

            job.status = 'completed'
            job.completed_at = datetime.utcnow()
            job.error_message = None
            db.session.commit()
        except Exception as exc:
            job.status = 'failed'
            job.error_message = str(exc)
            job.completed_at = datetime.utcnow()
            db.session.commit()
            raise

        return job

    @classmethod
    def _export_csv(cls, report: Report, output_directory: str, job: ExportJob) -> str:
        file_path = os.path.join(output_directory, job.file_name)
        report_data = report.detailed_data or report.summary_data or {}

        rows = cls._flatten_report_data(report_data)
        if not rows:
            rows = [{'message': 'No exportable data available'}]

        with open(file_path, mode='w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=rows[0].keys())
            writer.writeheader()
            for row in rows:
                writer.writerow({k: json.dumps(v) if isinstance(v, (dict, list)) else v for k, v in row.items()})

        return file_path

    @classmethod
    def _export_pdf(cls, report: Report, output_directory: str, job: ExportJob) -> str:
        file_path = os.path.join(output_directory, job.file_name)
        with open(file_path, mode='w', encoding='utf-8') as file:
            file.write('PDF export placeholder for report: ')
            file.write(report.name + '\n')
            file.write('Report type: ' + report.report_type + '\n')
            file.write('Status: ' + report.status + '\n')
            file.write('Summary data:' + '\n')
            file.write(json.dumps(report.summary_data or {}, indent=2))
        return file_path

    @classmethod
    def _export_excel(cls, report: Report, output_directory: str, job: ExportJob) -> str:
        file_path = os.path.join(output_directory, job.file_name)
        with open(file_path, mode='w', encoding='utf-8') as file:
            file.write('Excel export placeholder for report: ' + report.name + '\n')
            file.write('This file should be generated using a dedicated Excel library in the future.\n')
            file.write(json.dumps(report.detailed_data or report.summary_data or {}, indent=2))
        return file_path

    @staticmethod
    def _flatten_report_data(data: dict | list) -> list[dict]:
        if isinstance(data, list):
            return [item if isinstance(item, dict) else {'value': item} for item in data]
        if isinstance(data, dict):
            rows = []
            if any(isinstance(value, list) for value in data.values()):
                lists = {k: v for k, v in data.items() if isinstance(v, list)}
                keys = list(lists.keys())
                for index in range(max(len(v) for v in lists.values())):
                    row = {}
                    for k, v in data.items():
                        if isinstance(v, list):
                            row[k] = v[index] if index < len(v) else None
                        else:
                            row[k] = v
                    rows.append(row)
                return rows
            return [data]
        return [{'value': str(data)}]

    @classmethod
    def get_export_history(cls, report_id: int):
        return ExportJob.query.filter_by(report_id=report_id).order_by(ExportJob.created_at.desc()).all()
