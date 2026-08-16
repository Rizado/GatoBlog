from .models import User
from flask_babel import lazy_gettext as _
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, SelectField, BooleanField, IntegerField, SubmitField, FileField, SelectMultipleField, HiddenField, DateTimeField
from wtforms.validators import DataRequired, Email, Length, EqualTo, NumberRange, ValidationError, Optional

class FormLogin(FlaskForm):
    username = StringField(_('User name'),
        validators=[DataRequired(), ],
        render_kw={"placeholder": "user", "class": "form-input", },
    )
    password = PasswordField(_('Password'),
        validators=[DataRequired()],
        render_kw={"placeholder": "Password", "class": "form-input", "autocomplete": "off", },
    )
    remember = BooleanField(_('Remember me'),
        render_kw={"class": "form-checkbox", },
    )
    submit = SubmitField(_('Login'),
        render_kw={"class": "form-submit", },
    )


class FormRegister(FlaskForm):
    user_name = StringField(_('User name'),
        validators=[DataRequired(), Length(min=3, max=50)],
        render_kw={'placeholder': _('Your nickname'), "class": "form-input", },
    )
    user_email = StringField('Email',
        validators=[DataRequired(), Email()],
        render_kw={'placeholder': 'user@example.com', "class": "form-input", },
    )
    password = PasswordField(_('Password'),
        validators=[DataRequired(), Length(min=8)],
        render_kw={'placeholder': _('Minimum 8 symbols'), "class": "form-input", },
    )
    confirm_password = PasswordField(_('Confirm password'),
        validators=[DataRequired(), EqualTo('password', message=_('Passwords must match'))],
        render_kw={'placeholder': _('Repeat your password'), "class": "form-input", },
    )
    accept_terms = BooleanField(_('I have read and agree to the terms and conditions'),
        validators=[DataRequired(), ],
        render_kw={"class": "form-checkbox", },
    )
    submit = SubmitField(_('Register'),
        render_kw={'class': 'form-submit', },
    )

    def validate_user_name(self, field):
        user = User.query.filter_by(user_name=field.data).first()
        if user:
            raise ValidationError(_('This username is in use. Please choose a different one.'))

    def validate_user_email(self, field):
        user = User.query.filter_by(user_email=field.data).first()
        if user:
            raise ValidationError(_('This email is already registered. Please choose a different one.'))
