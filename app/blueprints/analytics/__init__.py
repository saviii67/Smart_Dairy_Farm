from flask import Blueprint

bp = Blueprint('analytics', __name__, template_folder='../../templates/analytics')

from . import routes  # noqa: F401
