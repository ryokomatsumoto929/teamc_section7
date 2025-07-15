# backend/app/models.py

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Book(db.Model):
    __tablename__ = 'books'

    id = db.Column(db.Integer, primary_key=True)  # 本のID
    title = db.Column(db.String(100), nullable=False)  # 本のタイトル（必須）
    author = db.Column(db.String(100), nullable=False)  # 著者名（必須）
    created_at = db.Column(db.DateTime, default=datetime.utcnow)  # 登録日時（自動で現在時刻）

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id', ondelete='CASCADE'),  # ユーザー削除時に本も削除
        nullable=False
    )

    user = db.relationship('User', backref='books')

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'created_at': self.created_at.isoformat()
        }
