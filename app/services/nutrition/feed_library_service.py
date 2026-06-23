from ...extensions import db
from ...models.feed import Feed


class FeedLibraryService:
    """Service for managing feed library and initialization."""

    FEED_LIBRARY = {
        'green_fodder': {
            'CO3': {
                'dry_matter_percentage': 15.0,
                'tdn_percentage': 60.0,
                'crude_protein_percentage': 6.5,
                'metabolizable_energy_kcal_kg': 2200,
                'calcium_percentage': 0.35,
                'phosphorus_percentage': 0.25,
            },
            'CO4': {
                'dry_matter_percentage': 15.5,
                'tdn_percentage': 61.0,
                'crude_protein_percentage': 7.0,
                'metabolizable_energy_kcal_kg': 2250,
                'calcium_percentage': 0.38,
                'phosphorus_percentage': 0.26,
            },
            'CO5': {
                'dry_matter_percentage': 16.0,
                'tdn_percentage': 62.0,
                'crude_protein_percentage': 7.5,
                'metabolizable_energy_kcal_kg': 2300,
                'calcium_percentage': 0.40,
                'phosphorus_percentage': 0.27,
            },
            'Super Napier': {
                'dry_matter_percentage': 20.0,
                'tdn_percentage': 58.0,
                'crude_protein_percentage': 10.0,
                'metabolizable_energy_kcal_kg': 2100,
                'calcium_percentage': 0.42,
                'phosphorus_percentage': 0.28,
            },
            'Hybrid Napier': {
                'dry_matter_percentage': 18.0,
                'tdn_percentage': 59.0,
                'crude_protein_percentage': 9.5,
                'metabolizable_energy_kcal_kg': 2150,
                'calcium_percentage': 0.40,
                'phosphorus_percentage': 0.27,
            },
            'Agathi': {
                'dry_matter_percentage': 22.0,
                'tdn_percentage': 55.0,
                'crude_protein_percentage': 18.0,
                'metabolizable_energy_kcal_kg': 2000,
                'calcium_percentage': 0.85,
                'phosphorus_percentage': 0.30,
            },
            'Mulberry': {
                'dry_matter_percentage': 25.0,
                'tdn_percentage': 60.0,
                'crude_protein_percentage': 16.0,
                'metabolizable_energy_kcal_kg': 2200,
                'calcium_percentage': 1.20,
                'phosphorus_percentage': 0.32,
            },
            'Moringa': {
                'dry_matter_percentage': 20.0,
                'tdn_percentage': 65.0,
                'crude_protein_percentage': 28.0,
                'metabolizable_energy_kcal_kg': 2400,
                'calcium_percentage': 2.00,
                'phosphorus_percentage': 0.35,
            },
            'Desmanthus': {
                'dry_matter_percentage': 24.0,
                'tdn_percentage': 58.0,
                'crude_protein_percentage': 16.5,
                'metabolizable_energy_kcal_kg': 2100,
                'calcium_percentage': 0.95,
                'phosphorus_percentage': 0.33,
            },
        },
        'silage': {
            'Maize Silage': {
                'dry_matter_percentage': 32.0,
                'tdn_percentage': 68.0,
                'crude_protein_percentage': 7.0,
                'metabolizable_energy_kcal_kg': 2500,
                'calcium_percentage': 0.25,
                'phosphorus_percentage': 0.20,
            },
            'Grass Silage': {
                'dry_matter_percentage': 30.0,
                'tdn_percentage': 55.0,
                'crude_protein_percentage': 8.5,
                'metabolizable_energy_kcal_kg': 2000,
                'calcium_percentage': 0.45,
                'phosphorus_percentage': 0.25,
            },
            'Sorghum Silage': {
                'dry_matter_percentage': 30.0,
                'tdn_percentage': 62.0,
                'crude_protein_percentage': 6.5,
                'metabolizable_energy_kcal_kg': 2280,
                'calcium_percentage': 0.28,
                'phosphorus_percentage': 0.22,
            },
            'Pineapple Leaf Silage': {
                'dry_matter_percentage': 25.0,
                'tdn_percentage': 50.0,
                'crude_protein_percentage': 6.0,
                'metabolizable_energy_kcal_kg': 1800,
                'calcium_percentage': 0.50,
                'phosphorus_percentage': 0.18,
            },
        },
        'concentrates': {
            'Milma Gold': {
                'dry_matter_percentage': 88.0,
                'tdn_percentage': 75.0,
                'crude_protein_percentage': 18.0,
                'metabolizable_energy_kcal_kg': 2800,
                'calcium_percentage': 1.00,
                'phosphorus_percentage': 0.70,
            },
            'KS Supreme': {
                'dry_matter_percentage': 87.0,
                'tdn_percentage': 74.0,
                'crude_protein_percentage': 17.0,
                'metabolizable_energy_kcal_kg': 2750,
                'calcium_percentage': 0.95,
                'phosphorus_percentage': 0.65,
            },
            'Pellets': {
                'dry_matter_percentage': 90.0,
                'tdn_percentage': 72.0,
                'crude_protein_percentage': 16.0,
                'metabolizable_energy_kcal_kg': 2700,
                'calcium_percentage': 0.80,
                'phosphorus_percentage': 0.55,
            },
            'Rice Bran': {
                'dry_matter_percentage': 88.0,
                'tdn_percentage': 65.0,
                'crude_protein_percentage': 12.5,
                'metabolizable_energy_kcal_kg': 2400,
                'calcium_percentage': 0.07,
                'phosphorus_percentage': 1.50,
            },
            'Wheat Bran': {
                'dry_matter_percentage': 88.0,
                'tdn_percentage': 62.0,
                'crude_protein_percentage': 15.5,
                'metabolizable_energy_kcal_kg': 2300,
                'calcium_percentage': 0.12,
                'phosphorus_percentage': 1.20,
            },
            'DDGS': {
                'dry_matter_percentage': 90.0,
                'tdn_percentage': 80.0,
                'crude_protein_percentage': 27.0,
                'metabolizable_energy_kcal_kg': 2950,
                'calcium_percentage': 0.08,
                'phosphorus_percentage': 0.70,
            },
            'Brewery Waste': {
                'dry_matter_percentage': 25.0,
                'tdn_percentage': 70.0,
                'crude_protein_percentage': 20.0,
                'metabolizable_energy_kcal_kg': 2600,
                'calcium_percentage': 0.15,
                'phosphorus_percentage': 0.45,
            },
            'Groundnut Cake': {
                'dry_matter_percentage': 89.0,
                'tdn_percentage': 70.0,
                'crude_protein_percentage': 42.0,
                'metabolizable_energy_kcal_kg': 2600,
                'calcium_percentage': 0.20,
                'phosphorus_percentage': 0.80,
            },
            'Coconut Oil Cake': {
                'dry_matter_percentage': 87.0,
                'tdn_percentage': 68.0,
                'crude_protein_percentage': 21.0,
                'metabolizable_energy_kcal_kg': 2500,
                'calcium_percentage': 0.18,
                'phosphorus_percentage': 0.60,
            },
        },
    }

    @classmethod
    def initialize_feed_library(cls):
        """Initialize the feed library with default feeds."""

        existing_count = Feed.query.count()
        if existing_count > 0:
            return {'status': 'already_initialized', 'count': existing_count}

        count = 0
        for category, subcategories in cls.FEED_LIBRARY.items():
            for feed_name, nutritional_data in subcategories.items():
                feed = Feed(
                    name=feed_name,
                    category=category,
                    subcategory=category,
                    dry_matter_percentage=nutritional_data.get('dry_matter_percentage'),
                    tdn_percentage=nutritional_data.get('tdn_percentage'),
                    crude_protein_percentage=nutritional_data.get('crude_protein_percentage'),
                    metabolizable_energy_kcal_kg=nutritional_data.get('metabolizable_energy_kcal_kg'),
                    calcium_percentage=nutritional_data.get('calcium_percentage'),
                    phosphorus_percentage=nutritional_data.get('phosphorus_percentage'),
                    cost_per_kg=0.0,
                    unit='kg',
                    availability='seasonal',
                    active=True,
                )
                db.session.add(feed)
                count += 1

        db.session.commit()
        return {'status': 'initialized', 'count': count}

    @classmethod
    def get_feeds_by_category(cls, category: str):
        """Retrieve all active feeds in a category."""
        return Feed.query.filter_by(category=category, active=True).order_by(Feed.name).all()

    @classmethod
    def get_all_feeds(cls):
        """Retrieve all active feeds."""
        return Feed.query.filter_by(active=True).order_by(Feed.category, Feed.name).all()

    @classmethod
    def get_feed_by_name(cls, feed_name: str):
        """Retrieve a feed by name."""
        return Feed.query.filter_by(name=feed_name, active=True).first()

    @classmethod
    def add_custom_feed(
        cls,
        name: str,
        category: str,
        dry_matter_percentage: float | None = None,
        tdn_percentage: float | None = None,
        crude_protein_percentage: float | None = None,
        metabolizable_energy_kcal_kg: float | None = None,
        calcium_percentage: float | None = None,
        phosphorus_percentage: float | None = None,
        cost_per_kg: float | None = None,
        subcategory: str | None = None,
    ):
        """Add a custom feed to the library."""

        existing = Feed.query.filter_by(name=name).first()
        if existing:
            raise ValueError(f'Feed "{name}" already exists in the library.')

        feed = Feed(
            name=name,
            category=category,
            subcategory=subcategory or category,
            dry_matter_percentage=dry_matter_percentage,
            tdn_percentage=tdn_percentage,
            crude_protein_percentage=crude_protein_percentage,
            metabolizable_energy_kcal_kg=metabolizable_energy_kcal_kg,
            calcium_percentage=calcium_percentage,
            phosphorus_percentage=phosphorus_percentage,
            cost_per_kg=cost_per_kg or 0.0,
            unit='kg',
            availability='seasonal',
            active=True,
        )
        db.session.add(feed)
        db.session.commit()
        return feed
