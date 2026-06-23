from datetime import datetime

from ..extensions import db


class FAQEntry(db.Model):
    """Frequently asked questions and answers for operational support."""

    __tablename__ = 'faq_entries'

    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.Text, nullable=False)
    answer = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(100), nullable=True)
    tags = db.Column(db.JSON, nullable=True)
    published = db.Column(db.Boolean, default=True, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<FAQEntry question={self.question[:50]}...>'
