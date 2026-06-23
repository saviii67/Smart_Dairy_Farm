from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from ..extensions import db


# Role constants
ROLE_FARM_OWNER = 'farm_owner'
ROLE_FARM_MANAGER = 'farm_manager'
ROLE_WORKER = 'worker'
ROLE_VETERINARIAN = 'veterinarian'
ROLE_AI_TECHNICIAN = 'ai_technician'
ROLE_MILK_COLLECTION_AGENT = 'milk_collection_agent'
ROLE_AUDITOR = 'auditor'
ROLE_GOVERNMENT_OFFICER = 'government_officer'

ROLE_CHOICES = [
    (ROLE_FARM_OWNER, 'Farm Owner'),
    (ROLE_FARM_MANAGER, 'Farm Manager'),
    (ROLE_WORKER, 'Worker'),
    (ROLE_VETERINARIAN, 'Veterinarian'),
    (ROLE_AI_TECHNICIAN, 'AI Technician'),
    (ROLE_MILK_COLLECTION_AGENT, 'Milk Collection Agent'),
    (ROLE_AUDITOR, 'Auditor'),
    (ROLE_GOVERNMENT_OFFICER, 'Government Officer'),
]

ROLE_PERMISSIONS = {
    ROLE_FARM_OWNER: {
        'manage_users',
        'manage_roles',
        'manage_operations',
        'access_health_records',
        'access_ai_records',
        'access_milk_records',
        'perform_audit',
        'inspection_access',
    },
    ROLE_FARM_MANAGER: {
        'manage_operations',
        'access_health_records',
        'access_milk_records',
    },
    ROLE_WORKER: {'complete_tasks'},
    ROLE_VETERINARIAN: {'access_health_records'},
    ROLE_AI_TECHNICIAN: {'access_ai_records'},
    ROLE_MILK_COLLECTION_AGENT: {'access_milk_records'},
    ROLE_AUDITOR: {'perform_audit'},
    ROLE_GOVERNMENT_OFFICER: {'inspection_access'},
}


class User(UserMixin, db.Model):
    """Basic user model for authentication and authorization.

    Note: This model is intentionally minimal. Business-related fields
    (profile, farm assignments, etc.) will be added later in domain modules.
    """

    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(50), nullable=False, default=ROLE_WORKER)
    active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def is_admin(self) -> bool:
        return self.role in {ROLE_FARM_OWNER, ROLE_FARM_MANAGER}

    def has_permission(self, permission: str) -> bool:
        return permission in ROLE_PERMISSIONS.get(self.role, set())
