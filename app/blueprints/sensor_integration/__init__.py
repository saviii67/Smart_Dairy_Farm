from flask import Blueprint

bp = Blueprint('sensor_integration', __name__, template_folder='../../templates/sensor_integration')

from . import routes  # noqa: F401
