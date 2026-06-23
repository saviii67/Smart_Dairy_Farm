from flask import Blueprint

bp = Blueprint('devops', __name__, template_folder='../../templates/devops')

from . import routes  # noqa: F401
