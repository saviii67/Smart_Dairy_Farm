from datetime import datetime

from ..extensions import db


class InventoryItem(db.Model):
    """General inventory item for feed, medication, and consumables."""

    __tablename__ = 'inventory_items'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, index=True)
    item_type = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=True)
    feed_id = db.Column(db.Integer, db.ForeignKey('feeds.id'), nullable=True)
    medicine_name = db.Column(db.String(200), nullable=True)
    quantity_on_hand = db.Column(db.Float, nullable=False, default=0.0)
    unit = db.Column(db.String(50), nullable=False, default='kg')
    reorder_level = db.Column(db.Float, nullable=False, default=0.0)
    supplier = db.Column(db.String(200), nullable=True)
    location = db.Column(db.String(200), nullable=True)
    active = db.Column(db.Boolean, default=True, nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    feed = db.relationship('Feed', backref='inventory_items')

    def __repr__(self):
        return f'<InventoryItem id={self.id} name={self.name} type={self.item_type} quantity={self.quantity_on_hand}>'
