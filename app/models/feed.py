from datetime import datetime

from ..extensions import db


class Feed(db.Model):
    """Feed library with nutritional composition."""

    __tablename__ = 'feeds'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False, index=True)
    category = db.Column(db.String(50), nullable=False, index=True)
    subcategory = db.Column(db.String(100), nullable=True)
    description = db.Column(db.Text, nullable=True)

    dry_matter_percentage = db.Column(db.Float, nullable=True)
    tdn_percentage = db.Column(db.Float, nullable=True)
    crude_protein_percentage = db.Column(db.Float, nullable=True)
    metabolizable_energy_kcal_kg = db.Column(db.Float, nullable=True)
    calcium_percentage = db.Column(db.Float, nullable=True)
    phosphorus_percentage = db.Column(db.Float, nullable=True)

    cost_per_kg = db.Column(db.Float, nullable=True)
    unit = db.Column(db.String(50), default='kg', nullable=False)
    availability = db.Column(db.String(50), default='seasonal', nullable=False)

    active = db.Column(db.Boolean, default=True, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<Feed id={self.id} name={self.name} category={self.category}>'
