from datetime import datetime
from . import db
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from . import db

# 【要確認！】
# kazuさんのアドバイスで、下記の db = SQLAlchemy()をコメントアウトして上記 from . import db を追加。
# backend/app/__init__.py の db = SQLAlchemy()と被ってるから？

# TODO: 下記のコンフリの際のコメントアウト整理すること。


# db = SQLAlchemy()


# 👤 ユーザーモデル
class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<User {self.username}>'

    def set_password(self, password):
        self.password_hash = generate_password_hash(password, method='pbkdf2:sha256')

# 🔐 パスワードセキュリティ実装 
    
#     セキュリティ対策:
#     - pbkdf2:sha256: 業界標準のハッシュ化方式
#     - Werkzeugによる自動ソルト生成: レインボーテーブル攻撃を防御
    
#     防御する攻撃:
#     - レインボーテーブル攻撃: 事前計算されたハッシュ辞書による高速解読
#     - ブルートフォース攻撃: 総当たりでパスワードを解読
    
#     技術詳細:
#     - Werkzeug: Flaskの基盤ライブラリによるセキュリティ機能ここでソルトの取得をしている
#     - ソルト: ユーザーごとにランダム生成される文字列
#     - ハッシュ化: 不可逆な暗号化（元のパスワードは復元不可能）
    
#     - Firebase等のサービスでは内部で自動処理される部分

    def check_password(self, password):
    #     パスワード照合処理
    
    # 照合の流れ:
    # 1. 保存されたハッシュからソルトを取得
    # 2. 入力パスワード + ソルトで再ハッシュ化  
    # 3. 既存ハッシュと新ハッシュを比較
    # 4. 一致すれば認証成功
    
   
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat()
        }


# 📚 書籍モデル
class Book(db.Model):
    __tablename__ = 'books'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id', ondelete='CASCADE'),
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


# ユーザーモデル＆ブックモデルを統合

# <<<<<<< HEAD
# # backend/app/models.py

# from datetime import datetime
# from flask_sqlalchemy import SQLAlchemy

# db = SQLAlchemy()

# class Book(db.Model):
#     __tablename__ = 'books'

#     id = db.Column(db.Integer, primary_key=True)  # 本のID
#     title = db.Column(db.String(100), nullable=False)  # 本のタイトル（必須）
#     author = db.Column(db.String(100), nullable=False)  # 著者名（必須）
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)  # 登録日時（自動で現在時刻）

#     user_id = db.Column(
#         db.Integer,
#         dclass User(db.Model):
# ユーザー削除時に本も削除
#         nullable=False
#     )

#     user = db.relationship('User', backref='books')

#     def to_dict(self):
#         return {
#             'id': self.id,
#             'title': self.title,
#             'author': self.author,
#             'created_at': self.created_at.isoformat()
#         }
# =======
# from datetime import datetime
# from werkzeug.security import generate_password_hash, check_password_hash
# from . import db

# class User(db.Model):
#     """ユーザーモデル"""
#     __tablename__ = 'users'
    
#     # 主キー
#     id = db.Column(db.Integer, primary_key=True)
    
#     # ユーザー名（一意、必須）
#     username = db.Column(db.String(80), unique=True, nullable=False)
    
#     # メールアドレス（一意、必須）
#     email = db.Column(db.String(120), unique=True, nullable=False)
    
#     # パスワードハッシュ（必須）
#     password_hash = db.Column(db.String(255), nullable=False)
    
#     # 作成日時（自動設定）
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
#     def __repr__(self):
#         """オブジェクトの文字列表現"""
#         return f'<User {self.username}>'
    
#     def set_password(self, password):
#         """パスワードをハッシュ化して保存"""
#         self.password_hash = generate_password_hash(password)
    
#     def check_password(self, password):
#         """パスワードを検証"""
#         return check_password_hash(self.password_hash, password)
    
#     def to_dict(self):
#         """JSON用の辞書に変換（パスワードは除外）"""
#         return {
#             'id': self.id,
#             'username': self.username,
#             'email': self.email,
#             'created_at': self.created_at.isoformat()
#         }
    
# >>>>>>> develop
