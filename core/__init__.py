from flask import Flask, Blueprint
import os


core_bp = Blueprint('core', __name__)

def create_app():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, 'templates')
    )
    app.config['SECRET_KEY'] = 'PLACE-YOUR-SECRET-KEY-HERE'

    from core import views
    app.register_blueprint(core_bp)

    return app