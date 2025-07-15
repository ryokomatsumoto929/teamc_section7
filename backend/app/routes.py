# from flask import Blueprint, jsonify

# bp = Blueprint('api', __name__)  # APIのグループを作る

# @bp.route('/ping')  # http://localhost:5000/ping にアクセス
# def ping():
#     return jsonify({"message": "pong!"})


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



# 書籍登録API：ログインユーザーが本を1冊登録する
@bp.route('/books', methods=['POST'])
@jwt_required()  # JWTトークンが必要
def create_book():
    # JWTから現在のユーザーIDを取得
    current_user_id = get_jwt_identity()

    # JSONボディからtitleとauthorを取得
    data = request.get_json()
    title = data.get('title')
    author = data.get('author')

    # バリデーション（titleとauthorは必須）
    if not title or not author:
        return jsonify({"error": "タイトルと著者は必須です"}), 400

    # Bookインスタンスを作成
    new_book = Book(
        title=title,
        author=author,
        user_id=current_user_id  # 所有者として現在のユーザーを設定
    )

    # DBに追加して保存
    db.session.add(new_book)
    db.session.commit()

    # 登録された本の情報を返す
    return jsonify(new_book.to_dict()), 201


# 書籍詳細API：特定の本をIDで取得（認証なし）
@bp.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    # Bookモデルから指定IDの本を検索（なければNone）
    book = Book.query.get(book_id)

    # 該当本が見つからない場合は404エラーを返す
    if not book:
        return jsonify({"error": "本が見つかりません"}), 404

    # 本が存在する場合は、JSONで情報を返す
    return jsonify(book.to_dict()), 200


# 書籍削除API：ログインユーザーが自分の本を削除する
@bp.route('/books/<int:book_id>', methods=['DELETE'])
@jwt_required()  # JWTが必要
def delete_book(book_id):
    # ログインユーザーのIDをJWTから取得
    current_user_id = get_jwt_identity()

    # 指定されたIDの本を取得
    book = Book.query.get(book_id)

    # 本が存在しない場合は404を返す
    if not book:
        return jsonify({"error": "本が見つかりません"}), 404

    # 本の所有者がログインユーザーと違う場合は403を返す
    if book.user_id != current_user_id:
        return jsonify({"error": "この本を削除する権限がありません"}), 403

    # 問題なければDBから削除
    db.session.delete(book)
    db.session.commit()

    # 204 No Content を返す（成功だが内容なし）
    return '', 204
