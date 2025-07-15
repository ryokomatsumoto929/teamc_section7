# from flask import Blueprint, jsonify

# bp = Blueprint('api', __name__)  # APIのグループを作る

# @bp.route('/ping')  # http://localhost:5000/ping にアクセス
# def ping():
#     return jsonify({"message": "pong!"})

# backend/app/routes.py


from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from .models import db, Book, User

bp = Blueprint('api', __name__, url_prefix='/api')

# 書籍一覧API：ログインユーザーの本のみ取得
@bp.route('/books', methods=['GET'])
@jwt_required()  # JWT認証が必要
def get_books():
    # JWTからユーザーIDを取得（ログインユーザーを特定）
    current_user_id = get_jwt_identity()

    # ユーザーIDに紐づく書籍を全件取得（ORDERは任意）
    books = Book.query.filter_by(user_id=current_user_id).order_by(Book.created_at.desc()).all()

    # 各Bookオブジェクトを辞書に変換してJSONで返す
    return jsonify([book.to_dict() for book in books]), 200

