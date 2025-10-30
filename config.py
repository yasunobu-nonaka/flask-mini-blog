import os
from datetime import timedelta

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    """アプリケーションの設定クラス"""

    # セキュリティ関連
    # SECRET_KEYはセッションやCSRF保護に使用される秘密鍵
    # 本番環境では環境変数から読み込むべき
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

    # データベース設定
    # 環境変数DATABASE_URLが設定されていればそれを使用（本番環境用）
    # なければSQLiteを使用（開発環境用）
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'instance', 'blog.db')

    # SQLAlchemyの変更追跡機能を無効化（パフォーマンス向上のため）
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ファイルアップロード設定
    # アップロードされたファイルの保存先
    UPLOAD_FOLDER = os.path.join(basedir, 'app', 'static', 'uploads')
    # 許可する画像ファイルの拡張子
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    # アップロードされたファイルの最大サイズ（デフォルトは16MB）
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    # ページベーション設定
    # 1ページあたりの記事表示数
    POST_PER_PAGE = 10
    # 1ページあたりのコメント表示数
    COMMENTS_PER_PAGE = 20

    # セッション設定
    # セッションの有効期限（7日間）
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
