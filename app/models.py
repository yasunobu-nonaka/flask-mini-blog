from datetime import datetime
from operator import index
from flask_login import UserMixin
from sqlalchemy import func
from . import db, login_manager, bcrypt

# 多対多: Post と Tag の中間テーブル
post_tags = db.Table(
    'post_tags',
    db.Column('post_id', db.Integer, db.ForeignKey('post.id'), primary_key=True),
    db.Column('tag_id', db.Integer, db.ForeignKey('tag.id'), primary_key=True)
)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(32), unique=True, nullable=False, index=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=func.now(), nullable=False)

    # 1対多: User(1) - Post(*), User(1) - Comment(*)
    posts = db.relationship('Post', back_polulates='author', cascade='all, delete-orphan')
    comments = db.relationship('Comment', back_polulates='author', cascade='all, delete-orphan')

    def set_password(self, password: str) -> None:
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self, password: str) -> bool:
        return bcrypt.check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

# Flask-Login がIDからユーザーを復元するためのフック
@login_manager.user_loader
def load_user(user_id: str):
    return User.query.get(int(user_id))

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(32), unique=True, nullable=False, index=True)

    # 1対多: Category(1) - Post(*)
    posts = db.relationship('Post', back_polulates='category', cascade='all, delete')

    def __repr__(self):
        return f'<Category {self.name}>'

class Tag(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(32), unique=True, nullable=False, index=True)

    # 多対多: Tag(*) - Post(*)
    posts = db.relationship('Post', secondary=post_tags, back_polulates='tags')

    def __repr__(self) -> str:
        return f'<Tag {self.name}>'

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(140), nullable=False, index=True)
    content = db.Column(db.Text, nullable=False)
    image_filename = db.Column(db.String(255), nullable=True)

    created_at = db.Column(db.DateTime, server_default=func.now(), nullable=False)
    updated_at = db.Column(db.DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    # 外部キー
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=True)

    # リレーション
    author = db.relationship('User', back_polulates='posts')
    category = db.relationship('Category', back_polulates='posts')
    comments = db.relationship('Comment', back_polulates='post', cascade='all, delete-orphan')
    tags = db.relationship('Tag', secondary=post_tags, back_polulates='posts')

    def __repr__(self) -> str:
        return f'<Post {self.title}>'

class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)

    created_at = db.Column(db.DateTime, server_default=func.now(), nullable=False)

    # 外部キー
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)

    # リレーション
    author = db.relationship('User', back_polulates='comments')
    post = db.relationship('Post', back_polulates='comments')

    def __repr__(self) -> str:
        return f'<Comment {self.id}>'