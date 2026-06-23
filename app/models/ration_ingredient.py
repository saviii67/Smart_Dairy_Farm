from datetime import datetime

from ..extensions import db


class RationIngredient(db.Model):
    """Individual feed ingredients within a ration formulation."""

    __tablename__ = 'ration_ingredients'

    id = db.Column(db.Integer, primary_key=True)
    ration_formulation_id = db.Column(db.Integer, db.ForeignKey('ration_formulations.id'), nullable=False, index=True)
    feed_id = db.Column(db.Integer, db.ForeignKey('feeds.id'), nullable=False)

    quantity_kg = db.Column(db.Float, nullable=False)
    percentage_of_ration = db.Column(db.Float, nullable=True)

    contributed_dry_matter_kg = db.Column(db.Float, nullable=True)
    contributed_tdn_kg = db.Column(db.Float, nullable=True)
    contributed_crude_protein_kg = db.Column(db.Float, nullable=True)
    contributed_metabolizable_energy_kcal = db.Column(db.Float, nullable=True)
    contributed_calcium_kg = db.Column(db.Float, nullable=True)
    contributed_phosphorus_kg = db.Column(db.Float, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    feed = db.relationship('Feed', backref='ration_ingredients')

    def __repr__(self):
        return (
            f'<RationIngredient id={self.id} ration_id={self.ration_formulation_id} '
            f'feed_id={self.feed_id} quantity={self.quantity_kg}kg>')
