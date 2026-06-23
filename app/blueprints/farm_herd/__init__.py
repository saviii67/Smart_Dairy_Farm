from flask import Blueprint

bp = Blueprint('farm_herd', __name__, template_folder='../../templates/farm_herd')

from . import routes  # noqa: F401
