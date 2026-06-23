from ...extensions import db
from ...models.disease import Disease


class DiseaseService:
    """Service for managing disease registry and lookup."""

    DEFAULT_DISEASES = [
        {'name': 'Mastitis', 'code': 'MAST', 'description': 'Inflammation of the mammary gland.', 'infectious': False},
        {'name': 'Foot and Mouth Disease', 'code': 'FMD', 'description': 'Highly contagious viral disease.', 'infectious': True},
        {'name': 'Anthrax', 'code': 'ANTH', 'description': 'Acute infectious disease caused by Bacillus anthracis.', 'infectious': True},
        {'name': 'Black Quarter', 'code': 'BQ', 'description': 'Infectious bacterial disease caused by Clostridium chauvoei.', 'infectious': True},
        {'name': 'Bluetongue', 'code': 'BT', 'description': 'Viral disease transmitted by midges.', 'infectious': True},
        {'name': 'Bovine Ephemeral Fever', 'code': 'BEF', 'description': 'Viral infection also known as three-day sickness.', 'infectious': True},
        {'name': 'Theileriosis', 'code': 'THEI', 'description': 'Tick-borne protozoal disease.', 'infectious': True},
        {'name': 'Anaplasmosis', 'code': 'ANAP', 'description': 'Tick-borne rickettsial disease.', 'infectious': True},
    ]

    @classmethod
    def initialize_registry(cls):
        existing_count = Disease.query.count()
        if existing_count > 0:
            return {'status': 'already_initialized', 'count': existing_count}

        count = 0
        for disease_data in cls.DEFAULT_DISEASES:
            disease = Disease(
                name=disease_data['name'],
                code=disease_data['code'],
                description=disease_data['description'],
                category='infectious' if disease_data['infectious'] else 'non_infectious',
                infectious=disease_data['infectious'],
                active=True,
            )
            db.session.add(disease)
            count += 1

        db.session.commit()
        return {'status': 'initialized', 'count': count}

    @staticmethod
    def get_all_diseases(active_only: bool = True):
        query = Disease.query
        if active_only:
            query = query.filter_by(active=True)
        return query.order_by(Disease.name).all()

    @staticmethod
    def find_disease_by_name(name: str):
        return Disease.query.filter(Disease.name.ilike(f'%{name}%')).all()

    @staticmethod
    def get_disease_by_code(code: str):
        return Disease.query.filter_by(code=code).first()

    @staticmethod
    def add_disease(name: str, code: str | None = None, description: str | None = None, infectious: bool = False):
        existing = Disease.query.filter_by(name=name).first()
        if existing:
            raise ValueError(f'Disease "{name}" already exists.')

        disease = Disease(
            name=name,
            code=code,
            description=description,
            category='infectious' if infectious else 'non_infectious',
            infectious=infectious,
            active=True,
        )
        db.session.add(disease)
        db.session.commit()
        return disease
