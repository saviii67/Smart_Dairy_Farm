from flask import render_template
from flask_login import login_required
from ...models.cow import Cow
from . import bp


@bp.route('/farm/herds')
@login_required
def herd_dashboard():
    cows = Cow.query.all()  # Fetch all cows from the database
    # Placeholder farm/herd management landing page
    return render_template('farm_herd/herd_dashboard.html', cows=cows)


@bp.route('/farm/herds/new')
@login_required
def new_herd():
    # Placeholder for adding a new herd or animal profile
    return render_template('farm_herd/new_herd.html')
