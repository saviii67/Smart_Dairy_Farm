from flask import render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from ...models.user import User
from . import bp


def admin_required():
    if not current_user.is_authenticated or current_user.role != 'farm_owner':
        flash('Administrator access required.', 'danger')
        return False
    return True


@bp.route('/users')
@login_required
def user_list():
    if not admin_required():
        return redirect(url_for('auth.login'))
    
    users = User.query.all()  # Fetch all users from the database

    # Placeholder for listing users and managing roles
    return render_template('user_management/user_list.html',users=users)


@bp.route('/roles')
@login_required
def role_list():
    if not admin_required():
        return redirect(url_for('auth.login'))
    # Placeholder for role management and permission configuration
    return render_template('user_management/role_list.html')
