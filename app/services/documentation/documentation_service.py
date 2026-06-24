from datetime import datetime

from ...extensions import db
from ...models.document import Document
from ...models.user_guide import UserGuide
from ...models.api_reference import APIReference
from ...models.faq_entry import FAQEntry
from ...models.onboarding_guide import OnboardingGuide
from ...models.troubleshooting_guide import TroubleshootingGuide


class DocumentationService:
    """Manage generic documentation objects and publication lifecycle."""

    @staticmethod
    def create_document(title: str, slug: str, category: str, subtype: str | None = None, content: str | None = None, metadata: dict | None = None, version: str | None = None, published: bool = True, created_by_id: int | None = None):
        doc = Document(
            title=title,
            slug=slug,
            category=category,
            subtype=subtype,
            content=content,
            metadata=metadata or {},
            version=version,
            published=published,
            created_by_id=created_by_id,
        )
        db.session.add(doc)
        db.session.commit()
        return doc

    @staticmethod
    def update_document(document_id: int, **updates):
        doc = Document.query.get(document_id)
        if not doc:
            raise ValueError(f'Document {document_id} not found')
        for key, value in updates.items():
            if hasattr(doc, key):
                setattr(doc, key, value)
        db.session.commit()
        return doc

    @staticmethod
    def list_documents(category: str | None = None):
        q = Document.query
        if category:
            q = q.filter_by(category=category)
        return q.order_by(Document.title).all()
