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

## ✅ README.md テンプレート（初期構成用）

# 📚 学習記録アプリ（Book Tracker）

## 📌 概要

- ログイン後、自分専用の本リストを管理できるアプリ
- フロント：Next.js（App Router）
- バックエンド：Flask（JWT 認証）
- DB：PostgreSQL（Docker 上で動作）
- 認証後の API は JWT トークンで保護

---

## 📁 ディレクトリ構成（モノレポ）

```
my-bookshelf-app/
├── frontend/      # Next.js (React + TypeScript)
├── backend/       # Flask (Python)
├── docs/          # 設計書や仕様書
└── docker/        # DB構成など
```

---

## ⚙️ 起動方法（予定）

```bash
# 初回ビルドと起動
docker-compose up --build

# Next.js → http://localhost:3000
# Flask API → http://localhost:5000
# PostgreSQL → localhost:5432
```

## 🔐 認証仕様

- ログイン時に JWT トークンを取得し、localStorage に保存
- 以降の API 通信では `Authorization: Bearer トークン` を付与
- Flask では `@jwt_required()` でアクセス制御
