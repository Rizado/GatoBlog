from extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timezone


class User(db.Model, UserMixin):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(50), unique=True, nullable=False)
    user_email = db.Column(db.String(100), unique=True, nullable=False)
    user_password = db.Column(db.String(255), nullable=False)
    user_level = db.Column(db.Integer, nullable=False, default=0)
    user_status = db.Column(db.Integer, nullable=False, default=1)
    user_register_ip = db.Column(db.String(40), nullable=False, default='0.0.0.0')
    user_joined = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    user_last_active = db.Column(db.DateTime, nullable=True)
    user_location = db.Column(db.String(100), nullable=True)
    user_occupation = db.Column(db.String(100), nullable=True)
    user_birthday = db.Column(db.Date, nullable=True)

    user_vk = db.Column(db.String(100), nullable=True)
    user_facebook = db.Column(db.String(100), nullable=True)
    user_instagram = db.Column(db.String(100), nullable=True)
    user_x = db.Column(db.String(100), nullable=True)
    user_telegram = db.Column(db.String(100), nullable=True)
    user_wa = db.Column(db.String(100), nullable=True)
    user_github = db.Column(db.String(100), nullable=True)
    user_linkedin = db.Column(db.String(100), nullable=True)

    def set_password(self, password):
        self.user_password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.user_password, password)

    def get_id(self):
        return str(self.user_id)

    @property
    def is_active(self):
        return self.user_status == 1


class PendingItem(db.Model):
    __tablename__ = 'pending_items'

    pending_id = db.Column(db.Integer, primary_key=True)
    entity_type = db.Column(db.String(50), nullable=False)
    submitted_by = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=True)
    pending_token = db.Column(db.String(64), nullable=True)
    pending_data = db.Column(db.JSON, nullable=False)
    pending_status = db.Column(db.String(20), nullable=False, default='pending')
    pending_created = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    pending_expires = db.Column(db.DateTime, nullable=False)