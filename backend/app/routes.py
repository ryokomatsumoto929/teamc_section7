from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from .models import db, Book, User
from .utils import validate_signup_data

bp = Blueprint('api', __name__, url_prefix='/api')

# ✅ 書籍関連のルーティング

@bp.route('/books', methods=['GET'])
@jwt_required()
def get_books():
    current_user_id = get_jwt_identity()
    books = Book.query.filter_by(user_id=current_user_id).order_by(Book.created_at.desc()).all()
    return jsonify([book.to_dict() for book in books]), 200

@bp.route('/books/all', methods=['GET'])
def get_all_books():
    """全ユーザーの書籍を取得（認証不要）"""
    try:
        # 全ての書籍を新しい順に取得
        books = Book.query.order_by(Book.created_at.desc()).all()
        
        # 各書籍の情報に投稿者名を含める
        books_data = []
        for book in books:
            book_dict = book.to_dict()
            # ユーザー情報を追加
            if book.user:
                book_dict['user_name'] = book.user.username
            else:
                book_dict['user_name'] = 'Unknown'
            books_data.append(book_dict)
        
        return jsonify(books_data), 200
    except Exception as e:
        print(f"Error in get_all_books: {e}")
        return jsonify({'error': 'Failed to fetch books'}), 500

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

# プリントデバッグを多用する（例：print("########1"), print("########2") など）
#  → どこまで処理が進んでいるかの確認がしやすくなる

# ✅ 共通：認証関連のルーティング

@bp.route('/auth/signup', methods=['POST'])
def signup():
#   ユーザー登録API - セキュアな認証実装
    
#     🔐 実装したセキュリティ機能:
#     1. 入力バリデーション - XSS/SQLインジェクション対策
#     2. 重複チェック - データ整合性保証
#     3. パスワードハッシュ化 - Werkzeug pbkdf2による強力な暗号化
#     4. JWT発行 - ステートレス認証システム
    
      
    try:
        print("########1")
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Request data is required'}), 400
        print("########2")
        validation_result = validate_signup_data(data)
        if not validation_result['valid']:
            return jsonify({
                'error': 'Validation failed',
                'field_errors': validation_result['field_errors'],
                'general_errors': validation_result['general_errors']
            }), 400
        print("########3")
        username = data['username']
        email = data['email']
        password = data['password']
        print("########4")
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already taken'}), 409
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already registered'}), 409
        print("########5")
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        print("########6")
        access_token = create_access_token(identity=str(user.id))
        return jsonify({
            'message': 'User created successfully',
            'access_token': access_token,
            'user': user.to_dict()
        }), 201
    # Kazuさんよりアドバイスいただき 下記エラーハンドリング追加
    except Exception as e:
        print(e)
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