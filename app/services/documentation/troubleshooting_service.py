from ...extensions import db
from ...models.troubleshooting_guide import TroubleshootingGuide


class TroubleshootingService:
    """Manage troubleshooting guides and resolution steps."""

    @staticmethod
    def add_troubleshooting(title: str, slug: str, problem: str | None = None, solution: str | None = None, steps: list | None = None, severity: str | None = None, published: bool = True):
        guide = TroubleshootingGuide(
            title=title,
            slug=slug,
            problem=problem,
            solution=solution,
            steps=steps or [],
            severity=severity,
            published=published,
        )
        db.session.add(guide)
        db.session.commit()
        return guide

    @staticmethod
    def list_troubleshooting(severity: str | None = None):
        q = TroubleshootingGuide.query
        if severity:
            q = q.filter_by(severity=severity)
        return q.order_by(TroubleshootingGuide.title).all()
