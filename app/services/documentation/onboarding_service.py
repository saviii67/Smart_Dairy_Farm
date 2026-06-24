from ...extensions import db
from ...models.onboarding_guide import OnboardingGuide


class OnboardingService:
    """Manage structured onboarding guides for roles and new users."""

    @staticmethod
    def add_onboarding_guide(title: str, slug: str, audience: str | None = None, summary: str | None = None, steps: list | None = None, related_guides: list | None = None, published: bool = True):
        guide = OnboardingGuide(
            title=title,
            slug=slug,
            audience=audience,
            summary=summary,
            steps=steps or [],
            related_guides=related_guides or [],
            published=published,
        )
        db.session.add(guide)
        db.session.commit()
        return guide

    @staticmethod
    def list_audience_guides(audience: str | None = None):
        q = OnboardingGuide.query
        if audience:
            q = q.filter_by(audience=audience)
        return q.order_by(OnboardingGuide.title).all()
