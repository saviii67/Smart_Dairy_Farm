from datetime import datetime

from ..extensions import db


class Document(db.Model):
    """Base document entity for system documentation and guides."""

    __tablename__ = 'documents'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), nullable=False, unique=True)
    category = db.Column(db.String(100), nullable=False)
    subtype = db.Column(db.String(100), nullable=True)
    content = db.Column(db.Text, nullable=True)
    meta_data = db.Column(db.JSON, nullable=True)
    version = db.Column(db.String(50), nullable=True)
    published = db.Column(db.Boolean, default=True, nullable=False)
    created_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<Document title={self.title} category={self.category}>'
