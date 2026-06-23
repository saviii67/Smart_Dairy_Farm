from flask import render_template
from flask_login import login_required
from . import bp


@bp.route('/sensors')
@login_required
def sensor_dashboard():
    return render_template('sensor_integration/sensor_dashboard.html')


@bp.route('/sensors/register-device')
@login_required
def register_device():
    return render_template('sensor_integration/register_device.html')
