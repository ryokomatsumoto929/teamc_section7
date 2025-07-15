from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from .models import User, db

bp = Blueprint('api', __name__)  # APIのグループを作る

@bp.route('/ping')  # ← 追加が必要
def ping():
    return jsonify({"message": "pong!"})

@bp.route('/api/auth/signup', methods=['POST'])
def signup():
    """新規ユーザー登録（バリデーション強化版）"""
    try:
        # 1. リクエストデータを取得
        data = request.get_json()
        
        # 2. データ存在チェック
        if not data:
            return jsonify({'error': 'Request data is required'}), 400
        
        # 3. バリデーション実行
        from .utils import validate_signup_data
        validation_result = validate_signup_data(data)
        
        # 4. バリデーション失敗時
        if not validation_result['valid']:
            return jsonify({
                'error': 'Validation failed',
                'field_errors': validation_result['field_errors'],
                'general_errors': validation_result['general_errors']
            }), 400
        
        username = data['username']
        email = data['email']
        password = data['password']
        
        # 5. 重複チェック
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            return jsonify({
                'error': 'Registration failed',
                'field_errors': {
                    'username': ['This username is already taken']
                }
            }), 409
        
        existing_email = User.query.filter_by(email=email).first()
        if existing_email:
            return jsonify({
                'error': 'Registration failed',
                'field_errors': {
                    'email': ['This email is already registered']
                }
            }), 409
        
        # 6. 新しいユーザーを作成
        user = User(username=username, email=email)
        user.set_password(password)  # パスワードハッシュ化
        
        # 7. データベースに保存
        db.session.add(user)
        db.session.commit()
        
        # 8. JWTトークン生成
        access_token = create_access_token(identity=str(user.id))
        
        # 9. 成功レスポンス（詳細情報付き）
        return jsonify({
            'message': 'User created successfully',
            'access_token': access_token,
            'user': user.to_dict(),
            'next_steps': [
                'Your account has been created',
                'You are now logged in',
                'Start exploring the application'
            ]
        }), 201
        
    except Exception as e:
        # 10. エラーハンドリング
        db.session.rollback()
        return jsonify({
            'error': 'Registration failed',
            'message': 'An unexpected error occurred. Please try again.'
        }), 500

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
            access_token = create_access_token(identity=str(user.id))
            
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
        current_user_id = int(get_jwt_identity())
        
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