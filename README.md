# Flask ミニブログアプリ

Flask学習用のブログアプリケーションです。

## 機能

- ユーザー登録・認証（ログイン/ログアウト）
- 記事のCRUD操作（作成・閲覧・編集・削除）
- 画像アップロード
- コメント機能
- カテゴリーとタグによる分類
- ページネーション

## 技術スタック

- **Backend**: Flask 3.0
- **Database**: SQLite (開発), MySQL/PostgreSQL対応
- **認証**: Flask-Login, Flask-Bcrypt
- **フォーム**: Flask-WTF, WTForms
- **ORM**: Flask-SQLAlchemy
- **マイグレーション**: Flask-Migrate
- **Frontend**: Bootstrap 5, Jinja2テンプレート

## セットアップ

### 1. リポジトリのクローン

```bash
git clone <repository-url>
cd flask-mini-blog
```

### 2. 仮想環境の作成と有効化

```bash
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# または
.venv\Scripts\activate  # Windows
```

### 3. 依存パッケージのインストール

```bash
pip install -r requirements.txt
```

### 4. データベースのマイグレーション

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 5. アプリケーションの起動

```bash
python run.py
```

ブラウザで `http://localhost:5000` にアクセスしてください。

## プロジェクト構造

```
flask-mini-blog/
├── app/
│   ├── __init__.py          # アプリケーション初期化
│   ├── models.py            # データベースモデル
│   ├── forms.py             # フォーム定義
│   ├── routes/              # ルート（ビュー）
│   │   ├── __init__.py
│   │   ├── auth.py          # 認証関連
│   │   ├── main.py          # メインページ
│   │   ├── posts.py         # 記事関連
│   │   └── comments.py      # コメント関連
│   ├── templates/           # HTMLテンプレート
│   │   ├── base.html
│   │   ├── auth/
│   │   ├── posts/
│   │   └── includes/
│   └── static/              # 静的ファイル（CSS、画像）
│       ├── css/
│       └── uploads/
├── migrations/              # データベースマイグレーション
├── instance/                # インスタンス固有のファイル（DB）
├── config.py                # 設定ファイル
├── requirements.txt         # 依存パッケージ
└── run.py                   # 起動スクリプト
```

## 開発状況

- [x] フェーズ1: プロジェクトセットアップと基本構造
- [ ] フェーズ2: データベースモデルとマイグレーション
- [ ] フェーズ3: ユーザー認証機能
- [ ] フェーズ4: 記事CRUD機能
- [ ] フェーズ5: コメント機能
- [ ] フェーズ6: UI改善と仕上げ

## 学習ポイント

このプロジェクトでは以下のFlask機能を学習できます：

- **アプリケーションファクトリパターン**: 設定の分離とテストしやすい構造
- **Blueprint**: アプリケーションの機能分割
- **SQLAlchemy ORM**: データベース操作の抽象化
- **Flask-Login**: ユーザー認証とセッション管理
- **Flask-WTF**: フォーム処理とCSRF保護
- **Flask-Migrate**: データベーススキーマのバージョン管理
- **Jinja2テンプレート**: 動的HTML生成
- **ファイルアップロード**: 画像の安全な処理

## ライセンス

MIT License
