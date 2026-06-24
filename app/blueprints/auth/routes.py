from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from ...forms.auth_forms import LoginForm, RegistrationForm
from ...models.user import User, ROLE_CHOICES
from ...extensions import db
from . import bp


@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('farm_herd.herd_dashboard'))  # Redirect to a default page if already logged in

    form = LoginForm()

    print(form.errors)

    if form.validate_on_submit():
       email = (form.email.data or "").strip().lower()

    user = User.query.filter_by(email=email).first()

    if user and user.check_password(form.password.data):
        login_user(user, remember=form.remember.data)
        next_page = request.args.get('next') or url_for('farm_herd.herd_dashboard')
        return redirect(next_page)

    flash('Invalid email or password', 'danger')
        
    if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            next_page = request.args.get('next') or url_for('farm_herd.herd_dashboard')
            return redirect(next_page)
    flash('Invalid email or password', 'danger')
    return render_template('auth/login.html', form=form)

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))


@bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(email=form.email.data.lower(), role=form.role.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful. Please log in.', 'success')
        return redirect(url_for('auth.login'))
    return render_template('auth/register.html', form=form, roles=ROLE_CHOICES)
