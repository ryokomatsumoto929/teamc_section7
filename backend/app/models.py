from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from . import db

class User(db.Model):
    """ユーザーモデル"""
    __tablename__ = 'users'
    
    # 主キー
    id = db.Column(db.Integer, primary_key=True)
    
    # ユーザー名（一意、必須）
    username = db.Column(db.String(80), unique=True, nullable=False)
    
    # メールアドレス（一意、必須）
    email = db.Column(db.String(120), unique=True, nullable=False)
    
    # パスワードハッシュ（必須）
    password_hash = db.Column(db.String(255), nullable=False)
    
    # 作成日時（自動設定）
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        """オブジェクトの文字列表現"""
        return f'<User {self.username}>'
    
    def set_password(self, password):
        """パスワードをハッシュ化して保存"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """パスワードを検証"""
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        """JSON用の辞書に変換（パスワードは除外）"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat()
        }
    