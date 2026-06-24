from ...extensions import db
from ...models.user import User
from ...models.roles import Role
from ...models.audit_log import AuditLog


class AdminService:
    """Handles administrative user, role, and permission management."""

    @staticmethod
    def get_all_users():
        return User.query.order_by(User.created_at.desc()).all()

    @staticmethod
    def get_user(user_id: int):
        return User.query.get(user_id)

    @staticmethod
    def get_all_roles():
        return Role.query.order_by(Role.name).all()

    @staticmethod
    def create_role(name: str, description: str | None = None):
        role = Role(name=name, description=description)
        db.session.add(role)
        db.session.commit()
        return role

    @staticmethod
    def update_role(role_id: int, name: str | None = None, description: str | None = None):
        role = Role.query.get(role_id)
        if not role:
            raise ValueError(f'Role with id {role_id} not found.')
        if name:
            role.name = name
        if description is not None:
            role.description = description
        db.session.commit()
        return role

    @staticmethod
    def delete_role(role_id: int):
        role = Role.query.get(role_id)
        if not role:
            raise ValueError(f'Role with id {role_id} not found.')
        db.session.delete(role)
        db.session.commit()
        return True

    @staticmethod
    def log_admin_action(user_id: int | None, event_type: str, action: str, status: str, message: str | None = None, target_type: str | None = None, target_id: int | None = None, metadata: dict | None = None):
        log = AuditLog(
            event_type=event_type,
            user_id=user_id,
            action=action,
            status=status,
            message=message,
            target_type=target_type,
            target_id=target_id,
            metadata=metadata or {},
        )
        db.session.add(log)
        db.session.commit()
        return log
