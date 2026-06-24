from datetime import datetime

from ..extensions import db


class ExportJob(db.Model):
    """Stores export metadata for generated report files."""

    __tablename__ = 'export_jobs'

    id = db.Column(db.Integer, primary_key=True)
    report_id = db.Column(db.Integer, db.ForeignKey('reports.id'), nullable=False, index=True)
    export_format = db.Column(db.String(50), nullable=False)
    file_name = db.Column(db.String(255), nullable=False)
    storage_path = db.Column(db.String(512), nullable=True)
    file_url = db.Column(db.String(512), nullable=True)
    status = db.Column(db.String(50), nullable=False, default='pending')
    meta_data = db.Column(db.JSON, nullable=True)
    error_message = db.Column(db.Text, nullable=True)
    started_at = db.Column(db.DateTime, nullable=True)
    completed_at = db.Column(db.DateTime, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    report = db.relationship('Report', backref='export_jobs')

    def __repr__(self):
        return f'<ExportJob id={self.id} report_id={self.report_id} format={self.export_format} status={self.status}>'
