from datetime import datetime
import secrets

from ...extensions import db
from ...models.api_key import ApiKey
from ...models.api_client import ApiClient


class ApiAuthService:
    """Handles API key creation, verification, and token-based authentication metadata."""

    @classmethod
    def create_api_key(cls, client_id: int, permissions: dict | None = None, expires_at: datetime | None = None):
        client = ApiClient.query.get(client_id)
        if not client:
            raise ValueError(f'ApiClient with id {client_id} not found.')

        api_key = ApiKey(
            client_id=client_id,
            key=secrets.token_urlsafe(32),
            secret=secrets.token_urlsafe(32),
            permissions=permissions or {},
            expires_at=expires_at,
            active=True,
        )
        db.session.add(api_key)
        db.session.commit()
        return api_key

    @classmethod
    def validate_api_key(cls, api_key_value: str):
        api_key = ApiKey.query.filter_by(key=api_key_value, active=True).first()
        if not api_key:
            return None
        if api_key.expires_at and api_key.expires_at < datetime.utcnow():
            return None
        api_key.usage_count += 1
        db.session.commit()
        return api_key

    @classmethod
    def revoke_api_key(cls, api_key_id: int):
        api_key = ApiKey.query.get(api_key_id)
        if not api_key:
            raise ValueError(f'ApiKey with id {api_key_id} not found.')
        api_key.active = False
        db.session.commit()
        return api_key
