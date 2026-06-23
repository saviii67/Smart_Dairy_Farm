from datetime import datetime

from ...extensions import db
from ...models.alert import Alert
from ...models.alert_rule import AlertRule
from ...models.alert_history import AlertHistory
from ...models.escalation_policy import EscalationPolicy
from ...models.user import User


class AlertService:
    """Service for generating and managing alerts."""

    ALERT_STATUSES = ('active', 'acknowledged', 'resolved')

    @classmethod
    def create_alert(
        cls,
        source_type: str,
        severity: str,
        description: str,
        rule_id: int | None = None,
        source_id: int | None = None,
        escalation_level: int = 0,
    ):
        alert = Alert(
            rule_id=rule_id,
            source_type=source_type,
            source_id=source_id,
            description=description,
            severity=severity,
            status='active',
            escalation_level=escalation_level,
        )
        db.session.add(alert)
        db.session.commit()

        cls.record_history(alert.id, 'created', f'Alert created with severity {severity}')
        return alert

    @classmethod
    def acknowledge_alert(cls, alert_id: int, actor_id: int | None = None):
        alert = Alert.query.get(alert_id)
        if not alert:
            raise ValueError(f'Alert with id {alert_id} not found.')

        alert.status = 'acknowledged'
        alert.acknowledged_at = datetime.utcnow()
        db.session.commit()

        cls.record_history(alert.id, 'acknowledged', 'Alert acknowledged', actor_id)
        return alert

    @classmethod
    def resolve_alert(cls, alert_id: int, actor_id: int | None = None, resolution_notes: str | None = None):
        alert = Alert.query.get(alert_id)
        if not alert:
            raise ValueError(f'Alert with id {alert_id} not found.')

        alert.status = 'resolved'
        alert.resolved_at = datetime.utcnow()
        alert.resolved_by_id = actor_id
        alert.resolution_notes = resolution_notes
        db.session.commit()

        cls.record_history(alert.id, 'resolved', resolution_notes or 'Alert resolved', actor_id)
        return alert

    @staticmethod
    def record_history(alert_id: int, event_type: str, event_details: str | None = None, actor_id: int | None = None):
        history = AlertHistory(
            alert_id=alert_id,
            event_type=event_type,
            event_details=event_details,
            actor_id=actor_id,
        )
        db.session.add(history)
        db.session.commit()
        return history

    @staticmethod
    def get_alerts(status: str | None = None):
        query = Alert.query
        if status:
            query = query.filter_by(status=status)
        return query.order_by(Alert.created_at.desc()).all()

    @staticmethod
    def get_alert_history(alert_id: int):
        return AlertHistory.query.filter_by(alert_id=alert_id).order_by(AlertHistory.created_at).all()

    @classmethod
    def apply_rule(cls, rule: AlertRule, source_value: float, source_id: int | None = None):
        operator = rule.threshold_operator
        threshold = rule.threshold_value
        match = False

        if operator == '>':
            match = source_value > threshold
        elif operator == '<':
            match = source_value < threshold
        elif operator == '>=':
            match = source_value >= threshold
        elif operator == '<=':
            match = source_value <= threshold
        elif operator == '==':
            match = source_value == threshold
        elif operator == '!=':
            match = source_value != threshold

        if not match or not rule.enabled:
            return None

        alert = cls.create_alert(
            source_type=rule.source_type,
            severity=rule.severity,
            description=f'{rule.metric} {operator} {threshold}',
            rule_id=rule.id,
            source_id=source_id,
        )
        return alert

    @classmethod
    def requeue_escalation(cls, alert: Alert):
        policy = alert.rule.escalation_policy if alert.rule else None
        if not policy or not policy.auto_escalate:
            return alert

        if alert.escalation_level >= policy.levels:
            return alert

        if alert.status == 'active':
            alert.escalation_level += 1
            db.session.commit()
            cls.record_history(
                alert.id,
                'escalated',
                f'Alert escalated to level {alert.escalation_level}',
            )
        return alert

    @staticmethod
    def get_escalation_policy_for_role(role: str):
        return EscalationPolicy.query.filter_by(responsible_role=role, active=True).first()
