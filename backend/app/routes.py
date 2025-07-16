from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from .models import db, Book, User
from .utils import validate_signup_data  # 必要なら

bp = Blueprint('api', __name__, url_prefix='/api')


# ✅ 共通：書籍関連のルーティング

@bp.route('/books', methods=['GET'])
@jwt_required()
def get_books():
    current_user_id = get_jwt_identity()
    books = Book.query.filter_by(user_id=current_user_id).order_by(Book.created_at.desc()).all()
    return jsonify([book.to_dict() for book in books]), 200


@bp.route('/books', methods=['POST'])
@jwt_required()
def create_book():
    current_user_id = get_jwt_identity()
    data = request.get_json()
    title = data.get('title')
    author = data.get('author')

    if not title or not author:
        return jsonify({"error": "タイトルと著者は必須です"}), 400

    new_book = Book(title=title, author=author, user_id=current_user_id)
    db.session.add(new_book)
    db.session.commit()

    return jsonify(new_book.to_dict()), 201


@bp.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({"error": "本が見つかりません"}), 404
    return jsonify(book.to_dict()), 200


@bp.route('/books/<int:book_id>', methods=['DELETE'])
@jwt_required()
def delete_book(book_id):
    current_user_id = get_jwt_identity()
    book = Book.query.get(book_id)

    if not book:
        return jsonify({"error": "本が見つかりません"}), 404

    if book.user_id != current_user_id:
        return jsonify({"error": "この本を削除する権限がありません"}), 403

    db.session.delete(book)
    db.session.commit()
    return '', 204


# ✅ 共通：認証関連のルーティング

@bp.route('/auth/signup', methods=['POST'])
def signup():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Request data is required'}), 400

        validation_result = validate_signup_data(data)
        if not validation_result['valid']:
            return jsonify({
                'error': 'Validation failed',
                'field_errors': validation_result['field_errors'],
                'general_errors': validation_result['general_errors']
            }), 400

        username = data['username']
        email = data['email']
        password = data['password']

        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already taken'}), 409
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already registered'}), 409

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        access_token = create_access_token(identity=str(user.id))
        return jsonify({
            'message': 'User created successfully',
            'access_token': access_token,
            'user': user.to_dict()
        }), 201
    except Exception:
        db.session.rollback()
        return jsonify({'error': 'Registration failed'}), 500


@bp.route('/auth/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        if not data or not data.get('username') or not data.get('password'):
            return jsonify({'error': 'Username and password are required'}), 400

        user = User.query.filter_by(username=data['username']).first()
        if user and user.check_password(data['password']):
            access_token = create_access_token(identity=str(user.id))
            return jsonify({
                'message': 'Login successful',
                'access_token': access_token,
                'user': user.to_dict()
            }), 200

        return jsonify({'error': 'Invalid username or password'}), 401
    except Exception:
        return jsonify({'error': 'Login failed'}), 500


@bp.route('/auth/profile', methods=['GET'])
@jwt_required()
def get_profile():
    try:
        current_user_id = int(get_jwt_identity())
        user = User.query.get(current_user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404
        return jsonify({'user': user.to_dict()}), 200
    except Exception:
        return jsonify({'error': 'Failed to retrieve profile'}), 500





# from flask import Blueprint, jsonify
# from flask_jwt_extended import jwt_required, get_jwt_identity
# from .models import db, Book, User

# from flask import Blueprint, jsonify, request
# from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
# from .models import User, db


# bp = Blueprint('api', __name__, url_prefix='/api')

# # 書籍一覧API：ログインユーザーの本のみ取得
# @bp.route('/books', methods=['GET'])
# @jwt_required()  # JWT認証が必要
# def get_books():
#     # JWTからユーザーIDを取得（ログインユーザーを特定）
#     current_user_id = get_jwt_identity()

#     # ユーザーIDに紐づく書籍を全件取得（ORDERは任意）
#     books = Book.query.filter_by(user_id=current_user_id).order_by(Book.created_at.desc()).all()

#     # 各Bookオブジェクトを辞書に変換してJSONで返す
#     return jsonify([book.to_dict() for book in books]), 200



# # 書籍登録API：ログインユーザーが本を1冊登録する
# @bp.route('/books', methods=['POST'])
# @jwt_required()  # JWTトークンが必要
# def create_book():
#     # JWTから現在のユーザーIDを取得
#     current_user_id = get_jwt_identity()

#     # JSONボディからtitleとauthorを取得
#     data = request.get_json()
#     title = data.get('title')
#     author = data.get('author')

#     # バリデーション（titleとauthorは必須）
#     if not title or not author:
#         return jsonify({"error": "タイトルと著者は必須です"}), 400

#     # Bookインスタンスを作成
#     new_book = Book(
#         title=title,
#         author=author,
#         user_id=current_user_id  # 所有者として現在のユーザーを設定
#     )

#     # DBに追加して保存
#     db.session.add(new_book)
#     db.session.commit()

#     # 登録された本の情報を返す
#     return jsonify(new_book.to_dict()), 201


# # 書籍詳細API：特定の本をIDで取得（認証なし）
# @bp.route('/books/<int:book_id>', methods=['GET'])
# def get_book(book_id):
#     # Bookモデルから指定IDの本を検索（なければNone）
#     book = Book.query.get(book_id)

#     # 該当本が見つからない場合は404エラーを返す
#     if not book:
#         return jsonify({"error": "本が見つかりません"}), 404

#     # 本が存在する場合は、JSONで情報を返す
#     return jsonify(book.to_dict()), 200


# # 書籍削除API：ログインユーザーが自分の本を削除する
# @bp.route('/books/<int:book_id>', methods=['DELETE'])
# @jwt_required()  # JWTが必要
# def delete_book(book_id):
#     # ログインユーザーのIDをJWTから取得
#     current_user_id = get_jwt_identity()

#     # 指定されたIDの本を取得
#     book = Book.query.get(book_id)

#     # 本が存在しない場合は404を返す
#     if not book:
#         return jsonify({"error": "本が見つかりません"}), 404

#     # 本の所有者がログインユーザーと違う場合は403を返す
#     if book.user_id != current_user_id:
#         return jsonify({"error": "この本を削除する権限がありません"}), 403

#     # 問題なければDBから削除
#     db.session.delete(book)
#     db.session.commit()

#     # 204 No Content を返す（成功だが内容なし）
#     return '', 204


# @bp.route('/ping')  # ← 追加が必要
# def ping():
#     return jsonify({"message": "pong!"})

# @bp.route('/api/auth/signup', methods=['POST'])
# def signup():
#     """新規ユーザー登録（バリデーション強化版）"""
#     try:
#         # 1. リクエストデータを取得
#         data = request.get_json()
        
#         # 2. データ存在チェック
#         if not data:
#             return jsonify({'error': 'Request data is required'}), 400
        
#         # 3. バリデーション実行
#         from .utils import validate_signup_data
#         validation_result = validate_signup_data(data)
        
#         # 4. バリデーション失敗時
#         if not validation_result['valid']:
#             return jsonify({
#                 'error': 'Validation failed',
#                 'field_errors': validation_result['field_errors'],
#                 'general_errors': validation_result['general_errors']
#             }), 400
        
#         username = data['username']
#         email = data['email']
#         password = data['password']
        
#         # 5. 重複チェック
#         existing_user = User.query.filter_by(username=username).first()
#         if existing_user:
#             return jsonify({
#                 'error': 'Registration failed',
#                 'field_errors': {
#                     'username': ['This username is already taken']
#                 }
#             }), 409
        
#         existing_email = User.query.filter_by(email=email).first()
#         if existing_email:
#             return jsonify({
#                 'error': 'Registration failed',
#                 'field_errors': {
#                     'email': ['This email is already registered']
#                 }
#             }), 409
        
#         # 6. 新しいユーザーを作成
#         user = User(username=username, email=email)
#         user.set_password(password)  # パスワードハッシュ化
        
#         # 7. データベースに保存
#         db.session.add(user)
#         db.session.commit()
        
#         # 8. JWTトークン生成
#         access_token = create_access_token(identity=str(user.id))
        
#         # 9. 成功レスポンス（詳細情報付き）
#         return jsonify({
#             'message': 'User created successfully',
#             'access_token': access_token,
#             'user': user.to_dict(),
#             'next_steps': [
#                 'Your account has been created',
#                 'You are now logged in',
#                 'Start exploring the application'
#             ]
#         }), 201
        
#     except Exception as e:
#         # 10. エラーハンドリング
#         db.session.rollback()
#         return jsonify({
#             'error': 'Registration failed',
#             'message': 'An unexpected error occurred. Please try again.'
#         }), 500

# @bp.route('/api/auth/login', methods=['POST'])
# def login():
#     """ユーザーログイン"""
#     try:
#         # 1. リクエストデータを取得
#         data = request.get_json()
        
#         # 2. 必須フィールドチェック
#         if not data or not data.get('username') or not data.get('password'):
#             return jsonify({'error': 'Username and password are required'}), 400
        
#         username = data['username']
#         password = data['password']
        
#         # 3. ユーザー検索
#         user = User.query.filter_by(username=username).first()
        
#         # 4. ユーザー存在 & パスワード検証
#         if user and user.check_password(password):
#             # 5. JWTトークン生成
#             access_token = create_access_token(identity=str(user.id))
            
#             # 6. 成功レスポンス
#             return jsonify({
#                 'message': 'Login successful',
#                 'access_token': access_token,
#                 'user': user.to_dict()
#             }), 200
        
#         # 7. 認証失敗
#         return jsonify({'error': 'Invalid username or password'}), 401
        
#     except Exception as e:
#         # 8. エラーハンドリング
#         return jsonify({'error': 'Login failed'}), 500

# @bp.route('/api/auth/profile', methods=['GET'])
# @jwt_required()  # ← JWT認証必須
# def get_profile():
#     """ユーザープロフィール取得（認証必須）"""
#     try:
#         # 1. JWTトークンからユーザーID取得
#         current_user_id = int(get_jwt_identity())
        
#         # 2. ユーザー情報をデータベースから取得
#         user = User.query.get(current_user_id)
        
#         # 3. ユーザーが存在しない場合
#         if not user:
#             return jsonify({'error': 'User not found'}), 404
        
#         # 4. ユーザー情報を返却
#         return jsonify({
#             'message': 'Profile retrieved successfully',
#             'user': user.to_dict()
#         }), 200
        
#     except Exception as e:
#         # 5. エラーハンドリング
#         return jsonify({'error': 'Failed to retrieve profile'}), 500

