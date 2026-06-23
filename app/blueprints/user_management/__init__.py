from flask import Blueprint

bp = Blueprint('user_management', __name__, template_folder='../../templates/user_management')

from . import routes  # noqa: F401
