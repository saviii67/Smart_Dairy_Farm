from flask import Blueprint

bp = Blueprint('scheduling', __name__, template_folder='../../templates/scheduling')

from . import routes  # noqa: F401
