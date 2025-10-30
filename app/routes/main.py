from flask import Blueprint, render_template

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return '<h1>Flask Blog App</h1><p>フェーズ１：セットアップ完了！</p>'