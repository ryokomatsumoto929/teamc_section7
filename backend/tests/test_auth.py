import pytest
import json
from app import create_app, db
from app.models import User

class TestAuthAPI:
    @pytest.fixture
    def app(self):
        """テスト用のFlaskアプリを作成"""
        # テスト用の環境変数を設定
        import os
        os.environ['FLASK_ENV'] = 'testing'
        os.environ['DATABASE_URL'] = 'sqlite:///:memory:'
        os.environ['JWT_SECRET_KEY'] = 'test-secret-key'
        
        app = create_app()
        app.config['TESTING'] = True
        
        with app.app_context():
            db.create_all()
            yield app
            db.drop_all()

    @pytest.fixture
    def client(self, app):
        """テスト用のクライアントを作成"""
        return app.test_client()

    def test_signup_success(self, client):
        """ユーザー登録成功テスト"""
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'TestPass123!'
        }
        
        response = client.post('/api/auth/signup', 
                             data=json.dumps(data),
                             content_type='application/json')
        
        assert response.status_code == 201
        data = response.get_json()
        assert data['message'] == 'User created successfully'
        assert 'access_token' in data
        assert data['user']['username'] == 'testuser'

    def test_signup_duplicate_username(self, client):
        """ユーザー名重複テスト"""
        # 最初のユーザーを作成
        data = {
            'username': 'testuser',
            'email': 'test1@example.com',
            'password': 'TestPass123!'
        }
        client.post('/api/auth/signup', 
                   data=json.dumps(data),
                   content_type='application/json')
        
        # 同じユーザー名で再度登録を試行
        data2 = {
            'username': 'testuser',  # 同じユーザー名
            'email': 'test2@example.com',
            'password': 'TestPass123!'
        }
        
        response = client.post('/api/auth/signup', 
                             data=json.dumps(data2),
                             content_type='application/json')
        
        assert response.status_code == 409
        data = response.get_json()
        assert 'Username already taken' in data['error']

    def test_login_success(self, client):
        """ログイン成功テスト"""
        # まずユーザーを作成
        signup_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'TestPass123!'
        }
        client.post('/api/auth/signup', 
                   data=json.dumps(signup_data),
                   content_type='application/json')
        
        # ログインを試行
        login_data = {
            'username': 'testuser',
            'password': 'TestPass123!'
        }
        
        response = client.post('/api/auth/login', 
                             data=json.dumps(login_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['message'] == 'Login successful'
        assert 'access_token' in data
        assert data['user']['username'] == 'testuser'

    def test_login_invalid_credentials(self, client):
        """ログイン失敗テスト（無効な認証情報）"""
        login_data = {
            'username': 'nonexistent',
            'password': 'wrongpass'
        }
        
        response = client.post('/api/auth/login', 
                             data=json.dumps(login_data),
                             content_type='application/json')
        
        assert response.status_code == 401
        data = response.get_json()
        assert 'Invalid username or password' in data['error']

    def test_login_missing_data(self, client):
        """ログイン失敗テスト（データ不足）"""
        login_data = {
            'username': 'testuser'
            # password が無い
        }
        
        response = client.post('/api/auth/login', 
                             data=json.dumps(login_data),
                             content_type='application/json')
        
        assert response.status_code == 400
        data = response.get_json()
        assert 'Username and password are required' in data['error']