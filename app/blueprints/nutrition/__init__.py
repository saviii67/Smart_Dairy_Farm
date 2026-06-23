from flask import Blueprint

bp = Blueprint('nutrition', __name__, template_folder='../../templates/nutrition')

from . import routes  # noqa: F401
