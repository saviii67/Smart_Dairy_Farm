from ...extensions import db
from ...models.faq_entry import FAQEntry


class FAQService:
    """Manage FAQ entries for common operational and user questions."""

    @staticmethod
    def add_entry(question: str, answer: str, category: str | None = None, tags: dict | None = None, published: bool = True):
        entry = FAQEntry(
            question=question,
            answer=answer,
            category=category,
            tags=tags or {},
            published=published,
        )
        db.session.add(entry)
        db.session.commit()
        return entry

    @staticmethod
    def list_entries(category: str | None = None, tag: str | None = None):
        q = FAQEntry.query
        if category:
            q = q.filter_by(category=category)
        if tag:
            q = q.filter(FAQEntry.tags.contains([tag]))
        return q.order_by(FAQEntry.created_at.desc()).all()
