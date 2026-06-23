from datetime import datetime, timedelta

from ...extensions import db
from ...models.alert import Alert
from ...models.escalation_policy import EscalationPolicy
from ...models.user import User


class EscalationService:
    """Service for processing escalations and assigning responsible users."""

    @staticmethod
    def get_policy(policy_id: int):
        return EscalationPolicy.query.get(policy_id)

    @classmethod
    def escalate_alert(cls, alert_id: int):
        alert = Alert.query.get(alert_id)
        if not alert:
            raise ValueError(f'Alert with id {alert_id} not found.')

        policy = alert.rule.escalation_policy if alert.rule else None
        if not policy or not policy.auto_escalate:
            return alert

        if alert.escalation_level >= policy.levels:
            return alert

        alert.escalation_level += 1
        db.session.commit()
        return alert

    @classmethod
    def get_next_escalation_time(cls, alert: Alert):
        policy = alert.rule.escalation_policy if alert.rule else None
        if not policy:
            return None

        if alert.acknowledged_at:
            return alert.acknowledged_at + timedelta(minutes=policy.delay_minutes)

        return alert.created_at + timedelta(minutes=policy.delay_minutes)

    @staticmethod
    def assign_responsible_user(role: str):
        return User.query.filter_by(role=role, active=True).first()

    @classmethod
    def execute_escalation_cycle(cls):
        alerts = Alert.query.filter_by(status='active').all()
        escalated = []
        for alert in alerts:
            policy = alert.rule.escalation_policy if alert.rule else None
            if not policy or not policy.auto_escalate:
                continue

            next_time = cls.get_next_escalation_time(alert)
            if next_time and datetime.utcnow() >= next_time:
                alert.escalation_level += 1
                db.session.commit()
                escalated.append(alert)

        return escalated
