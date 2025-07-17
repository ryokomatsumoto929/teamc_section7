# 🌐 API 設計書

## 🔐 認証 API

### POST /api/auth/signup

- 内容：新規登録
- リクエストボディ：

```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

- レスポンス：

```json
{
  "message": "User created successfully"
}
```

### POST /api/auth/login

- 内容：ログイン（JWT 返却）
- リクエストボディ：

```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

- レスポンス：

```json
{
  "token": "JWT_TOKEN"
}
```

## 📚 Book API（トークン必須）

### GET /api/books

- 内容：ユーザーの本一覧取得
- ヘッダー：`Authorization: Bearer {token}`

### POST /api/books

- 内容：新規追加
- ヘッダー：`Authorization: Bearer {token}`
- ボディ：

```json
{
  "title": "React入門",
  "author": "山田太郎"
}
```

### PATCH /api/books/:id

- 内容：本の編集
- ボディ（例）：

```json
{
  "title": "React中級"
}
```

### DELETE /api/books/:id

- 内容：本の削除

---
