from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os

db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    load_dotenv()

    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///default.db')  # 仮のDBでもOK
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'super-secret')

    db.init_app(app)
    jwt.init_app(app)

    from .routes import bp
    app.register_blueprint(bp)

    # 🔧 修正点1: modelsをインポート（テーブル定義を読み込み）
    from . import models

    # 🔧 修正点2: アプリ起動時にテーブル自動作成
    with app.app_context():
        db.create_all()

    return app