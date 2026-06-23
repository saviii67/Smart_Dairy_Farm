from datetime import datetime

from ..extensions import db


class EscalationPolicy(db.Model):
    """Escalation policy defining levels, delays, and responsible roles."""

    __tablename__ = 'escalation_policies'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False, unique=True, index=True)
    description = db.Column(db.Text, nullable=True)
    levels = db.Column(db.Integer, default=1, nullable=False)
    delay_minutes = db.Column(db.Integer, default=30, nullable=False)
    responsible_role = db.Column(db.String(100), nullable=True)
    auto_escalate = db.Column(db.Boolean, default=True, nullable=False)
    active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<EscalationPolicy id={self.id} name={self.name} levels={self.levels}>'
