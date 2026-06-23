from datetime import datetime

from ..extensions import db


class AlertRule(db.Model):
    """Threshold and source rules for automatic alert generation."""

    __tablename__ = 'alert_rules'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False, unique=True, index=True)
    description = db.Column(db.Text, nullable=True)
    source_type = db.Column(db.String(50), nullable=False)
    metric = db.Column(db.String(100), nullable=False)
    threshold_operator = db.Column(db.String(10), nullable=False)
    threshold_value = db.Column(db.Float, nullable=False)
    severity = db.Column(db.String(50), nullable=False, default='warning')
    enabled = db.Column(db.Boolean, default=True, nullable=False)
    escalation_policy_id = db.Column(db.Integer, db.ForeignKey('escalation_policies.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    escalation_policy = db.relationship('EscalationPolicy', backref='alert_rules')

    def __repr__(self):
        return f'<AlertRule id={self.id} name={self.name} severity={self.severity}>'
