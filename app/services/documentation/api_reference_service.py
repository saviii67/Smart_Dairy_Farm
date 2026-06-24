from ...extensions import db
from ...models.api_reference import APIReference


class APIReferenceService:
    """Manage API documentation resources and versioned endpoint references."""

    @staticmethod
    def add_reference(endpoint: str, method: str, summary: str | None = None, request_example: str | None = None, response_example: str | None = None, authentication: str | None = None, error_codes: dict | None = None, version: str | None = None, tags: dict | None = None, published: bool = True):
        ref = APIReference(
            endpoint=endpoint,
            method=method,
            summary=summary,
            request_example=request_example,
            response_example=response_example,
            authentication=authentication,
            error_codes=error_codes or {},
            version=version,
            tags=tags or {},
            published=published,
        )
        db.session.add(ref)
        db.session.commit()
        return ref

    @staticmethod
    def list_references(version: str | None = None, endpoint: str | None = None):
        q = APIReference.query
        if version:
            q = q.filter_by(version=version)
        if endpoint:
            q = q.filter(APIReference.endpoint.ilike(f'%{endpoint}%'))
        return q.order_by(APIReference.endpoint).all()
