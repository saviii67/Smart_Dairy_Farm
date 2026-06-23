from flask import Blueprint

bp = Blueprint('integrations', __name__, url_prefix='/api/v1')

from . import routes  # noqa: F401
