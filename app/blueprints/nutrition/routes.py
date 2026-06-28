from flask import jsonify, request
from . import bp
from ...services.nutrition.feed_library_service import FeedLibraryService
from ...services.nutrition.ration_service import RationFormulationService
from ...services.nutrition.schedule_service import FeedScheduleService
from ...services.nutrition.consumption_service import FeedConsumptionService


from ...models.feed import Feed

@bp.route('/feeds', methods=['GET'])
def list_feeds():
    feeds = Feed.query.all()

    return jsonify([
        {
            "id": feed.id,
            "name": feed.name,
            "category": feed.category,
            "cost_per_kg": feed.cost_per_kg
        }
        for feed in feeds
    ])


@bp.route('/feeds', methods=['POST'])
def create_feed():
    payload = request.json or {}

    feed = FeedLibraryService.add_custom_feed(
        name=payload.get("name"),
        category=payload.get("category"),
        dry_matter_percentage=payload.get("dry_matter_percentage"),
        tdn_percentage=payload.get("tdn_percentage"),
        crude_protein_percentage=payload.get("crude_protein_percentage"),
        metabolizable_energy_kcal_kg=payload.get("metabolizable_energy_kcal_kg"),
        calcium_percentage=payload.get("calcium_percentage"),
        phosphorus_percentage=payload.get("phosphorus_percentage"),
        cost_per_kg=payload.get("cost_per_kg"),
        subcategory=payload.get("subcategory"),
    )

    return jsonify({
        "id": feed.id,
        "name": feed.name,
        "category": feed.category,
        "cost_per_kg": feed.cost_per_kg,
    }), 201

from ...models.ration_formulation import RationFormulation

@bp.route('/rations', methods=['GET'])
def list_rations():
    rations = RationFormulation.query.all()

    return jsonify([
        {
            "id": ration.id,
            "cow_id": ration.cow_id,
            "status": ration.status,
            "estimated_milk_yield_liters": ration.estimated_milk_yield_liters
        }
        for ration in rations
    ])


@bp.route('/rations', methods=['POST'])
def create_ration():
    payload = request.json or {}

    ration = RationFormulationService.create_ration(
        cow_id=payload.get("cow_id"),
        body_weight_kg=payload.get("body_weight_kg"),
        milk_yield_liters=payload.get("milk_yield_liters"),
        lactation_stage=payload.get("lactation_stage", "mid"),
        pregnancy_status=payload.get("pregnancy_status", "not_pregnant"),
        ingredients=payload.get("ingredients"),
    )

    return jsonify({
        "id": ration.id,
        "cow_id": ration.cow_id,
        "status": ration.status,
        "effective_from": ration.effective_from,
    }), 201
