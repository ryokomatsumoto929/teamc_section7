from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from dotenv import load_dotenv
import os

db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    load_dotenv()

    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///default.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'super-secret')

    db.init_app(app)
    jwt.init_app(app)
    
    # 🔧 CORS設定追加
    CORS(app, origins=['http://localhost:3000', 'http://localhost:3001'])

    from .routes import bp
    app.register_blueprint(bp)

    # modelsをインポート（テーブル定義を読み込み）
    from . import models

    # アプリ起動時にテーブル自動作成
    with app.app_context():
        db.create_all()

    return app