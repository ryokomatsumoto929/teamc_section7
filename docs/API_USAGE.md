# 📡 認証 API 使用ガイド (チームメンバー向け)

## 🚀 クイックスタート

### 環境起動

```bash
git checkout feature/user-authentication
docker compose up --build
```

### 動作確認

```bash
curl http://localhost:5001/ping
# 期待結果: {"message": "pong!"}
```

## 🔐 認証 API 一覧

### 1. ユーザー登録

**エンドポイント:** `POST /api/auth/signup`

```bash
curl -X POST http://localhost:5001/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "email": "alice@example.com",
    "password": "password123"
  }'
```

**成功レスポンス (201):**

```json
{
  "message": "User created successfully",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "username": "alice",
    "email": "alice@example.com",
    "created_at": "2025-07-14T10:00:00Z"
  }
}
```

**エラーレスポンス (400):**

```json
{
  "error": "Username already exists"
}
```

### 2. ログイン

**エンドポイント:** `POST /api/auth/login`

```bash
curl -X POST http://localhost:5001/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "password": "password123"
  }'
```

**成功レスポンス (200):**

```json
{
  "message": "Login successful",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "username": "alice",
    "email": "alice@example.com",
    "created_at": "2025-07-14T10:00:00Z"
  }
}
```

### 3. プロフィール取得 (認証必須)

**エンドポイント:** `GET /api/auth/profile`

```bash
# まずログインでトークンを取得
TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

# トークンを使ってプロフィール取得
curl -X GET http://localhost:5001/api/auth/profile \
  -H "Authorization: Bearer $TOKEN"
```

**成功レスポンス (200):**

```json
{
  "message": "Profile retrieved successfully",
  "user": {
    "id": 1,
    "username": "alice",
    "email": "alice@example.com",
    "created_at": "2025-07-14T10:00:00Z"
  }
}
```

## 🎯 フロントエンド実装者向け

### JavaScript/Next.js での使用例

#### ユーザー登録

```javascript
const signup = async (username, email, password) => {
  const response = await fetch("/api/auth/signup", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, email, password }),
  });

  const data = await response.json();
  if (response.ok) {
    // トークンを保存
    localStorage.setItem("token", data.access_token);
    return data.user;
  } else {
    throw new Error(data.error);
  }
};
```

#### ログイン

```javascript
const login = async (username, password) => {
  const response = await fetch("/api/auth/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });

  const data = await response.json();
  if (response.ok) {
    localStorage.setItem("token", data.access_token);
    return data.user;
  } else {
    throw new Error(data.error);
  }
};
```

#### 認証付き API 呼び出し

```javascript
const getProfile = async () => {
  const token = localStorage.getItem("token");
  const response = await fetch("/api/auth/profile", {
    headers: { Authorization: `Bearer ${token}` },
  });

  if (response.ok) {
    return await response.json();
  } else {
    // トークン無効の場合、ログインページへ
    localStorage.removeItem("token");
    window.location.href = "/login";
  }
};
```

## 🛠️ バックエンド開発者向け

### 書籍 API 等での認証実装例

```python
from flask_jwt_extended import jwt_required, get_jwt_identity

@bp.route('/api/books', methods=['POST'])
@jwt_required()  # ← JWT認証必須
def create_book():
    # 現在のユーザーIDを取得
    current_user_id = get_jwt_identity()

    # リクエストデータ取得
    data = request.get_json()

    # 書籍作成（作成者情報付き）
    book = Book(
        title=data['title'],
        user_id=current_user_id  # 作成者ID
    )

    db.session.add(book)
    db.session.commit()

    return jsonify(book.to_dict()), 201
```

## 🔧 トラブルシューティング

### よくあるエラー

#### 1. 401 Unauthorized

```json
{ "msg": "Missing Authorization Header" }
```

**解決**: `Authorization: Bearer TOKEN` ヘッダーを追加

#### 2. 422 Unprocessable Entity

```json
{ "msg": "Signature verification failed" }
```

**解決**: 正しい JWT トークンを使用

#### 3. 500 Internal Server Error

```json
{ "error": "Registration failed" }
```

**解決**: Docker 再起動、データベーステーブル確認

### デバッグ方法

```bash
# バックエンドログ確認
docker compose logs backend

# データベース確認
docker compose exec db psql -U postgres -d bookapp -c "SELECT * FROM users;"
```

---

**質問・問題があれば、Slack または GitHub Issues でお気軽にどうぞ！**
