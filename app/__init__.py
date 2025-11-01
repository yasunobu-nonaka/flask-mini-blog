from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate
from config import Config

# 拡張機能のインスタンスを作成
# これらはアプリケーション全体で共有される
db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()
migrate = Migrate()

def create_app(config_class=Config):
    """
    Flaskアプリケーションを作成して設定する関数（アプリケーションファクトリパターン）
    
    このパターンを使うことで:
    - テストやデプロイ時に異なる設定を使いやすい
    - 複数のアプリインスタンスを作成できる
    - 循環インポートの問題を回避できる
    """
    # Flaskアプリケーションのインスタンスを作成
    app = Flask(__name__)

    # 設定を読み込み
    app.config.from_object(config_class)

    # 各拡張機能をアプリケーションに初期化
    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    migrate.init_app(app, db)

    # Flask-Loginの設定
    # ログインが必要なページにアクセスした際のリダイレクト先
    login_manager.login_view = 'auth.login'
    # ログインが必要な場合に表示するページ
    login_manager.login_message = 'このページにアクセスするにはログインが必要です。'
    login_manager.login_message_category = 'info'

    # Blueprintの登録
    # Blueprintはアプリケーションを機能ごとにモジュール化するための仕組み
    from app.routes import auth, main, posts, comments

    app.register_blueprint(auth.bp)
    app.register_blueprint(main.bp)
    app.register_blueprint(posts.bp)
    app.register_blueprint(comments.bp)

    # モデルのインポート（Flask-Migrateがモデルを認識するために必要）
    from app import models

    # 注意: db.create_all() はマイグレーションを使う場合は不要です
    # テーブル作成は flask db upgrade コマンドで行います
    # with app.app_context():
    #     db.create_all()

    return app

