from flask import Flask, Blueprint, g, request, url_for, current_app, redirect
from flask_babel import Babel
from werkzeug.routing import BaseConverter
from werkzeug.exceptions import NotFound
import os

core_bp = Blueprint('core', __name__)
babel = Babel()


class LangConverter(BaseConverter):
	regex = '[a-zA-Z]{2}'

	def to_python(self, value):
		if value not in current_app.config['LANGUAGES']:
			raise NotFound()
		return value


def load_locales(locales_dir):
	locales = []

	if not os.path.exists(locales_dir):
		return locales

	for lang_code in os.listdir(locales_dir):
		lang_path = os.path.join(locales_dir, lang_code)
		if not os.path.isdir(lang_path):
			continue

		info_file = os.path.join(lang_path, 'lang.info')
		if not os.path.exists(info_file):
			continue

		locale_info = {'code': lang_code}

		try:
			with open(info_file, 'r', encoding='utf-8') as f:
				for line in f:
					line = line.strip()
					if not line or line.startswith('#'):
						continue
					if '=' in line:
						key, value = line.split('=', 1)
						locale_info[key.strip().lower()] = value.strip()
		except Exception:
			continue

		locales.append(locale_info)

	return locales


def create_app():
	BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
	LOCALES_DIR = os.path.join(BASE_DIR, 'locales')

	app = Flask(
		__name__,
		template_folder=os.path.join(BASE_DIR, 'templates')
	)

	app.config['SECRET_KEY'] = 'PLACE-YOUR-SECRET-KEY-HERE'

	app.config['LOCALES'] = load_locales(LOCALES_DIR)
	app.config['LANGUAGES'] = [loc['code'] for loc in app.config['LOCALES']]
	app.config['BABEL_DEFAULT_LOCALE'] = 'ru'

	app.url_map.converters['lang'] = LangConverter

	@app.before_request
	def handle_locale_redirect():
		if request.path.startswith('/static/'):
			return

		allowed_langs = app.config['LANGUAGES']
		path = request.path.strip('/')
		parts = path.split('/') if path else []

		if parts and parts[0] in allowed_langs:
			g.current_lang = parts[0]
			return

		best_match = request.accept_languages.best_match(allowed_langs)
		default_lang = best_match or allowed_langs[0]
		g.current_lang = default_lang

		new_path = f"/{default_lang}{request.full_path}"
		new_path = new_path.replace('//', '/')

		return redirect(new_path, code=302)

	def get_locale():
		return g.get('current_lang', app.config['BABEL_DEFAULT_LOCALE'])

	babel.init_app(app, locale_selector=get_locale)

	@core_bp.url_defaults
	def add_language_code(endpoint, values):
		if 'lang' in values or not g.get('current_lang'):
			return
		if app.url_map.is_endpoint_expecting(endpoint, 'lang'):
			values['lang'] = g.current_lang

	@app.context_processor
	def inject_locales():
		return {
			'locales': app.config.get('LOCALES', []),
		}

	@app.context_processor
	def inject_url_helpers():
		def url_for_lang(new_lang):
			view_args = request.view_args.copy() if request.view_args else {}
			view_args['lang'] = new_lang
			return url_for(request.endpoint, **view_args)

		return {'url_for_lang': url_for_lang}

	from core import views
	app.register_blueprint(core_bp)

	return app
