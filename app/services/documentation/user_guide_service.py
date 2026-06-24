from ...extensions import db
from ...models.user_guide import UserGuide


class UserGuideService:
    """Manage user guides and role-specific operational documentation."""

    @staticmethod
    def add_guide(title: str, slug: str, role: str | None = None, summary: str | None = None, content: str | None = None, tags: dict | None = None, published: bool = True):
        guide = UserGuide(
            title=title,
            slug=slug,
            role=role,
            summary=summary,
            content=content,
            tags=tags or {},
            published=published,
        )
        db.session.add(guide)
        db.session.commit()
        return guide

    @staticmethod
    def list_guides(role: str | None = None):
        q = UserGuide.query
        if role:
            q = q.filter_by(role=role)
        return q.order_by(UserGuide.title).all()
