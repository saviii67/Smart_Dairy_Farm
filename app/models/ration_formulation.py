from datetime import datetime, date

from ..extensions import db


class RationFormulation(db.Model):
    """Calculated ration formulation for an animal based on body weight, milk yield, and lactation stage."""

    __tablename__ = 'ration_formulations'

    id = db.Column(db.Integer, primary_key=True)
    cow_id = db.Column(db.Integer, db.ForeignKey('cows.id'), nullable=False, index=True)

    formulation_date = db.Column(db.Date, default=date.today, nullable=False)
    effective_from = db.Column(db.Date, nullable=False, index=True)
    effective_to = db.Column(db.Date, nullable=True)

    body_weight_kg = db.Column(db.Float, nullable=False)
    estimated_milk_yield_liters = db.Column(db.Float, nullable=False)
    lactation_stage = db.Column(db.String(50), nullable=False)
    pregnancy_status = db.Column(db.String(50), default='not_pregnant', nullable=False)

    total_dry_matter_kg = db.Column(db.Float, nullable=True)
    total_tdn_kg = db.Column(db.Float, nullable=True)
    total_crude_protein_kg = db.Column(db.Float, nullable=True)
    total_metabolizable_energy_kcal = db.Column(db.Float, nullable=True)
    total_calcium_kg = db.Column(db.Float, nullable=True)
    total_phosphorus_kg = db.Column(db.Float, nullable=True)

    req_dry_matter_kg = db.Column(db.Float, nullable=True)
    req_tdn_kg = db.Column(db.Float, nullable=True)
    req_crude_protein_kg = db.Column(db.Float, nullable=True)
    req_metabolizable_energy_kcal = db.Column(db.Float, nullable=True)
    req_calcium_kg = db.Column(db.Float, nullable=True)
    req_phosphorus_kg = db.Column(db.Float, nullable=True)

    status = db.Column(db.String(50), default='active', nullable=False)
    notes = db.Column(db.Text, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    cow = db.relationship('Cow', backref='ration_formulations')
    ingredients = db.relationship('RationIngredient', backref='ration', cascade='all, delete-orphan')

    def __repr__(self):
        return (
            f'<RationFormulation id={self.id} cow_id={self.cow_id} '
            f'formulation_date={self.formulation_date} lactation={self.lactation_stage}>')
