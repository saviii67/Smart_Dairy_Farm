from flask import Blueprint

bp = Blueprint('milking', __name__, template_folder='../../templates/milking')

from . import routes  # noqa: F401
