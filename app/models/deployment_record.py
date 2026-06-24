from datetime import datetime

from ..extensions import db


class DeploymentRecord(db.Model):
    """Records deployment events, versions, and rollback metadata."""

    __tablename__ = 'deployment_records'

    id = db.Column(db.Integer, primary_key=True)
    version = db.Column(db.String(100), nullable=False)
    deployed_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    deployed_by = db.Column(db.String(200), nullable=True)
    status = db.Column(db.String(50), nullable=False, default='deployed')
    notes = db.Column(db.Text, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<DeploymentRecord version={self.version} status={self.status}>'
