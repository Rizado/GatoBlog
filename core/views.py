from . import core_bp
from .forms import FormLogin, FormRegister
from .models import db, User
from flask_babel import gettext as _
from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from urllib.parse import urlparse


@core_bp.route('/<lang:lang>/')
def index(lang):
    return render_template('index.html')


@core_bp.route('/<lang:lang>/about/')
def about(lang):
    return render_template('about.html')


@core_bp.route('/<lang:lang>/contacts/')
def contacts(lang):
    return render_template('contacts.html')


@core_bp.route('/<lang:lang>/login/', methods=['GET', 'POST'])
def login(lang):
    if current_user.is_authenticated:
        return redirect(url_for('core.index'))

    form = FormLogin()
    if form.validate_on_submit():
        user = User.query.filter_by(user_name=form.username.data).first()

        if user and user.check_password(form.password.data):
            if not user.is_active:
                flash(_('Your account is inactive or blocked.'), 'error')
            else:
                login_user(user, remember=form.remember.data)
                flash(_('You successfully logged into a system.'), 'success')

                next_page = request.args.get('next')
                if not next_page or urlparse(next_page).netloc != '':
                    next_page = url_for('core.index')
                return redirect(next_page)
        else:
            flash(_('Incorrect user name or password.'), 'error')

    return render_template('login.html', form=form)


@core_bp.route('/<lang:lang>/register/', methods=['GET', 'POST'])
def register(lang):
    if current_user.is_authenticated:
        return redirect(url_for('core.index'))

    form = FormRegister()
    if form.validate_on_submit():
        new_user = User(
            user_name=form.user_name.data.strip(),
            user_email=form.user_email.data.strip().lower(),
            user_register_ip=request.remote_addr or '0.0.0.0'
        )
        new_user.set_password(form.password.data)

        db.session.add(new_user)
        db.session.commit()

        flash(_('Your registration is successful! Now you can login.'), 'success')
        return redirect(url_for('core.login'))

    return render_template('register.html', form=form)


@core_bp.route('/<lang:lang>/logout/')
@login_required
def logout(lang):
    logout_user()
    flash(_('You successfully logged out from a system.'), 'success')
    return redirect(url_for('core.index'))

