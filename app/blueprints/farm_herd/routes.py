from flask import render_template
from flask_login import login_required
from . import bp


@bp.route('/farm/herds')
@login_required
def herd_dashboard():
    # Placeholder farm/herd management landing page
    return render_template('farm_herd/herd_dashboard.html')


@bp.route('/farm/herds/new')
@login_required
def new_herd():
    # Placeholder for adding a new herd or animal profile
    return render_template('farm_herd/new_herd.html')
