from datetime import datetime

from ..extensions import db


class ReportTemplate(db.Model):
    """Defines reusable report templates and default report configuration."""

    __tablename__ = 'report_templates'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    report_type = db.Column(db.String(100), nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    configuration = db.Column(db.JSON, nullable=True)
    default_format = db.Column(db.String(50), default='csv', nullable=False)
    active = db.Column(db.Boolean, default=True, nullable=False)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    created_by = db.relationship('User', backref='report_templates')

    def __repr__(self):
        return f'<ReportTemplate id={self.id} name={self.name} type={self.report_type}>'
