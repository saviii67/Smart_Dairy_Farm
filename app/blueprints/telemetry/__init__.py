from flask import Blueprint

bp = Blueprint('telemetry', __name__, template_folder='../../templates/telemetry')

from . import routes  # noqa: F401
