from flask import render_template
from core import core_bp

@core_bp.route('/<lang:lang>/')
def index(lang):
    return render_template('index.html')

@core_bp.route('/<lang:lang>/about/')
def about(lang):
    return render_template('about.html')

@core_bp.route('/<lang:lang>/contacts/')
def contacts(lang):
    return render_template('contacts.html')