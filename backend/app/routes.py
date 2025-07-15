from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from .models import User, db

bp = Blueprint('api', __name__)  # APIのグループを作る

@bp.route('/ping')  # http://localhost:5001/ping にアクセス
def ping():
    return jsonify({"message": "pong!"})

# 🔐 認証API群

@bp.route('/api/auth/signup', methods=['POST'])
def signup():
    """新規ユーザー登録"""
    try:
        # 1. リクエストデータを取得
        data = request.get_json()
        
        # 2. 必須フィールドチェック
        if not data or not data.get('username') or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Username, email, and password are required'}), 400
        
        username = data['username']
        email = data['email']
        password = data['password']
        
        # 3. 重複チェック
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already exists'}), 400
        
        # 4. 新しいユーザーを作成
        user = User(username=username, email=email)
        user.set_password(password)  # パスワードハッシュ化
        
        # 5. データベースに保存
        db.session.add(user)
        db.session.commit()
        
        # 6. JWTトークン生成
        access_token = create_access_token(identity=user.id)
        
        # 7. 成功レスポンス
        return jsonify({
            'message': 'User created successfully',
            'access_token': access_token,
            'user': user.to_dict()
        }), 201
        
    except Exception as e:
        # 8. エラーハンドリング
        db.session.rollback()
        return jsonify({'error': 'Registration failed'}), 500

@bp.route('/api/auth/login', methods=['POST'])
def login():
    """ユーザーログイン"""
    try:
        # 1. リクエストデータを取得
        data = request.get_json()
        
        # 2. 必須フィールドチェック
        if not data or not data.get('username') or not data.get('password'):
            return jsonify({'error': 'Username and password are required'}), 400
        
        username = data['username']
        password = data['password']
        
        # 3. ユーザー検索
        user = User.query.filter_by(username=username).first()
        
        # 4. ユーザー存在 & パスワード検証
        if user and user.check_password(password):
            # 5. JWTトークン生成
            access_token = create_access_token(identity=user.id)
            
            # 6. 成功レスポンス
            return jsonify({
                'message': 'Login successful',
                'access_token': access_token,
                'user': user.to_dict()
            }), 200
        
        # 7. 認証失敗
        return jsonify({'error': 'Invalid username or password'}), 401
        
    except Exception as e:
        # 8. エラーハンドリング
        return jsonify({'error': 'Login failed'}), 500

@bp.route('/api/auth/profile', methods=['GET'])
@jwt_required()  # ← JWT認証必須
def get_profile():
    """ユーザープロフィール取得（認証必須）"""
    try:
        # 1. JWTトークンからユーザーID取得
        current_user_id = get_jwt_identity()
        
        # 2. ユーザー情報をデータベースから取得
        user = User.query.get(current_user_id)
        
        # 3. ユーザーが存在しない場合
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # 4. ユーザー情報を返却
        return jsonify({
            'message': 'Profile retrieved successfully',
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        # 5. エラーハンドリング
        return jsonify({'error': 'Failed to retrieve profile'}), 500