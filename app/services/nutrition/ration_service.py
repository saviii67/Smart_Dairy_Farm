from datetime import date, timedelta

from ...extensions import db
from ...models.ration_formulation import RationFormulation
from ...models.ration_ingredient import RationIngredient
from ...models.feed import Feed
from ...models.cow import Cow


class RationFormulationService:
    """Service for calculating rations based on animal requirements and available feeds."""

    LACTATION_STAGES = ('dry', 'early', 'mid', 'late', 'milking')

    @staticmethod
    def calculate_requirements(
        body_weight_kg: float,
        milk_yield_liters: float | None = None,
        lactation_stage: str = 'mid',
        pregnancy_status: str = 'not_pregnant',
    ):
        """
        Calculate nutritional requirements for a dairy cow.
        Based on body weight, milk yield, lactation stage, and pregnancy status.
        """

        if lactation_stage not in RationFormulationService.LACTATION_STAGES:
            raise ValueError(f'Invalid lactation stage: {lactation_stage}')

        milk_yield_liters = milk_yield_liters or 0.0

        dry_matter_requirement_kg = 0.02 * body_weight_kg + (0.1 * milk_yield_liters)

        tdn_requirement_kg = (0.0033 * body_weight_kg) + (0.4 * milk_yield_liters)

        maintenance_protein_g = 3.8 * (body_weight_kg ** 0.75)
        production_protein_g = milk_yield_liters * 50.0
        pregnancy_protein_g = 0.0
        if pregnancy_status == 'pregnant_late':
            pregnancy_protein_g = 300.0
        elif pregnancy_status == 'pregnant_early':
            pregnancy_protein_g = 100.0

        total_protein_g = maintenance_protein_g + production_protein_g + pregnancy_protein_g
        crude_protein_kg = total_protein_g / 1000.0

        metabolizable_energy_requirement_kcal = (
            (77.0 * body_weight_kg ** 0.75) + (3.3 * milk_yield_liters * 1000)
        )

        calcium_requirement_kg = (0.0045 * body_weight_kg) + (0.0085 * milk_yield_liters)

        phosphorus_requirement_kg = (0.0035 * body_weight_kg) + (0.0065 * milk_yield_liters)

        return {
            'dry_matter_kg': round(dry_matter_requirement_kg, 2),
            'tdn_kg': round(tdn_requirement_kg, 2),
            'crude_protein_kg': round(crude_protein_kg, 2),
            'metabolizable_energy_kcal': round(metabolizable_energy_requirement_kcal, 0),
            'calcium_kg': round(calcium_requirement_kg, 3),
            'phosphorus_kg': round(phosphorus_requirement_kg, 3),
        }

    @classmethod
    def create_ration(
        cls,
        cow_id: int,
        body_weight_kg: float,
        milk_yield_liters: float | None = None,
        lactation_stage: str = 'mid',
        pregnancy_status: str = 'not_pregnant',
        effective_from: date | None = None,
        ingredients: list | None = None,
    ):
        """
        Create a ration formulation for a cow.
        ingredients: list of {'feed_id': int, 'quantity_kg': float}
        """

        cow = Cow.query.get(cow_id)
        if not cow:
            raise ValueError(f'Cow with id {cow_id} not found.')

        if lactation_stage not in cls.LACTATION_STAGES:
            raise ValueError(f'Invalid lactation stage: {lactation_stage}')

        effective_from = effective_from or date.today()

        requirements = cls.calculate_requirements(body_weight_kg, milk_yield_liters, lactation_stage, pregnancy_status)

        ration = RationFormulation(
            cow_id=cow_id,
            formulation_date=date.today(),
            effective_from=effective_from,
            body_weight_kg=body_weight_kg,
            estimated_milk_yield_liters=milk_yield_liters or 0.0,
            lactation_stage=lactation_stage,
            pregnancy_status=pregnancy_status,
            req_dry_matter_kg=requirements['dry_matter_kg'],
            req_tdn_kg=requirements['tdn_kg'],
            req_crude_protein_kg=requirements['crude_protein_kg'],
            req_metabolizable_energy_kcal=requirements['metabolizable_energy_kcal'],
            req_calcium_kg=requirements['calcium_kg'],
            req_phosphorus_kg=requirements['phosphorus_kg'],
            status='active',
        )
        db.session.add(ration)
        db.session.flush()

        total_dry_matter = 0.0
        total_tdn = 0.0
        total_protein = 0.0
        total_energy = 0.0
        total_calcium = 0.0
        total_phosphorus = 0.0

        if ingredients:
            total_quantity = sum(ing['quantity_kg'] for ing in ingredients)

            for ingredient in ingredients:
                feed_id = ingredient['feed_id']
                quantity_kg = ingredient['quantity_kg']

                feed = Feed.query.get(feed_id)
                if not feed:
                    raise ValueError(f'Feed with id {feed_id} not found.')

                dm = (feed.dry_matter_percentage or 0) / 100.0 * quantity_kg if feed.dry_matter_percentage else 0.0
                tdn = (feed.tdn_percentage or 0) / 100.0 * quantity_kg if feed.tdn_percentage else 0.0
                protein = (feed.crude_protein_percentage or 0) / 100.0 * quantity_kg if feed.crude_protein_percentage else 0.0
                energy = (feed.metabolizable_energy_kcal_kg or 0) * quantity_kg if feed.metabolizable_energy_kcal_kg else 0.0
                calcium = (feed.calcium_percentage or 0) / 100.0 * quantity_kg if feed.calcium_percentage else 0.0
                phosphorus = (feed.phosphorus_percentage or 0) / 100.0 * quantity_kg if feed.phosphorus_percentage else 0.0

                total_dry_matter += dm
                total_tdn += tdn
                total_protein += protein
                total_energy += energy
                total_calcium += calcium
                total_phosphorus += phosphorus

                ration_ingredient = RationIngredient(
                    ration_formulation_id=ration.id,
                    feed_id=feed_id,
                    quantity_kg=quantity_kg,
                    percentage_of_ration=(quantity_kg / total_quantity * 100.0) if total_quantity > 0 else 0.0,
                    contributed_dry_matter_kg=round(dm, 3),
                    contributed_tdn_kg=round(tdn, 3),
                    contributed_crude_protein_kg=round(protein, 3),
                    contributed_metabolizable_energy_kcal=round(energy, 0),
                    contributed_calcium_kg=round(calcium, 4),
                    contributed_phosphorus_kg=round(phosphorus, 4),
                )
                db.session.add(ration_ingredient)

        ration.total_dry_matter_kg = round(total_dry_matter, 2)
        ration.total_tdn_kg = round(total_tdn, 2)
        ration.total_crude_protein_kg = round(total_protein, 2)
        ration.total_metabolizable_energy_kcal = round(total_energy, 0)
        ration.total_calcium_kg = round(total_calcium, 4)
        ration.total_phosphorus_kg = round(total_phosphorus, 4)

        db.session.commit()
        return ration

    @classmethod
    def get_ration(cls, ration_id: int):
        """Retrieve a ration formulation by id."""
        return RationFormulation.query.get(ration_id)

    @classmethod
    def get_active_ration_for_cow(cls, cow_id: int, check_date: date | None = None):
        """Get the active ration for a cow on a specific date."""

        check_date = check_date or date.today()

        ration = RationFormulation.query.filter(
            RationFormulation.cow_id == cow_id,
            RationFormulation.effective_from <= check_date,
            db.or_(RationFormulation.effective_to == None, RationFormulation.effective_to >= check_date),
            RationFormulation.status == 'active',
        ).order_by(RationFormulation.effective_from.desc()).first()

        return ration

    @classmethod
    def get_ration_history(cls, cow_id: int, limit: int = 10):
        """Retrieve ration history for a cow."""

        return RationFormulation.query.filter_by(cow_id=cow_id).order_by(
            RationFormulation.formulation_date.desc()
        ).limit(limit).all()

    @classmethod
    def retire_ration(cls, ration_id: int):
        """Mark a ration as retired."""

        ration = RationFormulation.query.get(ration_id)
        if not ration:
            raise ValueError(f'RationFormulation with id {ration_id} not found.')

        ration.status = 'retired'
        ration.effective_to = date.today()
        db.session.commit()
        return ration
