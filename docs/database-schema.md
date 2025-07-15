# 🗄️ データベース設計書

## 📖 この設計書について

このアプリで使用するデータベースの設計についてわかりやすく説明します。

## 🎯 設計のポイント

- **シンプルに**：最低限必要なテーブルのみ
- **分かりやすく**：テーブル名やカラム名は直感的に
- **安全に**：パスワードはハッシュ化して保存

## 📊 テーブル構成図

```
👤 users（ユーザー）
    ↓ 1人のユーザーは
📚 books（本）
    ↓ 複数の本を持てる
```

## 📋 テーブル詳細

### 👤 users テーブル（ユーザー情報）

**役割**: ログインするユーザーの情報を保存

| カラム名   | データ型         | 説明                     | 例                  |
| ---------- | ---------------- | ------------------------ | ------------------- |
| id         | 数字（自動採番） | ユーザーを識別する ID    | 1, 2, 3...          |
| email      | 文字列           | ログイン用メールアドレス | user@example.com    |
| password   | 文字列           | 暗号化されたパスワード   | $2b$12$...          |
| created_at | 日時             | アカウント作成日時       | 2024-01-15 10:30:00 |

**重要なルール**:

- `id`は自動で 1, 2, 3...と番号が振られる
- `email`は重複不可（同じメールアドレスで複数アカウント作成不可）
- `password`は暗号化して保存（生のパスワードは保存しない）

### 📚 books テーブル（本の情報）

**役割**: ユーザーが登録した本の情報を保存

| カラム名   | データ型         | 説明                          | 例                  |
| ---------- | ---------------- | ----------------------------- | ------------------- |
| id         | 数字（自動採番） | 本を識別する ID               | 1, 2, 3...          |
| title      | 文字列           | 本のタイトル                  | React 入門          |
| author     | 文字列           | 著者名                        | 山田太郎            |
| user_id    | 数字             | この本を登録したユーザーの ID | 1                   |
| created_at | 日時             | 本を登録した日時              | 2024-01-15 14:20:00 |

**重要なルール**:

- `user_id`は`users`テーブルの`id`と紐づく
- 1 人のユーザーは複数の本を登録できる
- ユーザーが削除されると、そのユーザーの本も自動削除される

## 🔗 テーブルの関係性

### 「1 対多」の関係

```
👤 ユーザー1人 ←→ 📚 本を何冊でも
```

**具体例**:

- 田中さん（user_id=1）が「React 入門」「JavaScript 基礎」「HTML&CSS」を登録
- 佐藤さん（user_id=2）が「Python 入門」を登録

## 💻 実際の SQL（データベース作成コマンド）

### 基本版（簡単）

```sql
-- ユーザーテーブルを作成
CREATE TABLE users (
    id SERIAL PRIMARY KEY,           -- 自動採番のID
    email TEXT NOT NULL UNIQUE,     -- メールアドレス（重複不可）
    password TEXT NOT NULL,         -- パスワード（必須）
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP  -- 作成日時（自動設定）
);

-- 本テーブルを作成
CREATE TABLE books (
    id SERIAL PRIMARY KEY,           -- 自動採番のID
    title TEXT NOT NULL,            -- 本のタイトル（必須）
    author TEXT NOT NULL,           -- 著者名（必須）
    user_id INTEGER NOT NULL,       -- ユーザーID（必須）
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, -- 作成日時（自動設定）
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE  -- ユーザー削除時に本も削除
);
```

### 検索を高速化するための設定（おまけ）

```sql
-- メールアドレスでの検索を高速化
CREATE INDEX idx_users_email ON users(email);

-- ユーザー別の本一覧を高速化
CREATE INDEX idx_books_user_id ON books(user_id);
```

## 🔍 よくある質問

**Q: SERIAL って何？**
A: PostgreSQL で「自動で 1, 2, 3...と番号を振る」機能です。

**Q: FOREIGN KEY って何？**
A: 他のテーブルとの関係を示すルールです。`books.user_id`は必ず`users.id`に存在する値でないといけません。

**Q: ON DELETE CASCADE って何？**
A: ユーザーが削除されたら、そのユーザーの本も一緒に削除するという設定です。

**Q: TIMESTAMP の DEFAULT CURRENT_TIMESTAMP って何？**
A: データが作成された時刻を自動で記録する設定です。

## 🚀 開発の流れ

1. **データベース作成**: PostgreSQL でデータベースを作成
2. **テーブル作成**: 上記の SQL を実行
3. **アプリ開発**: Flask で API 作成、Next.js でフロントエンド作成
4. **テスト**: 実際にユーザー登録、本の追加をテスト

## 📝 サンプルデータ

### users テーブル

| id  | email              | password   | created_at          |
| --- | ------------------ | ---------- | ------------------- |
| 1   | taro@example.com   | $2b$12$... | 2024-01-15 10:30:00 |
| 2   | hanako@example.com | $2b$12$... | 2024-01-15 11:45:00 |

### books テーブル

| id  | title           | author   | user_id | created_at          |
| --- | --------------- | -------- | ------- | ------------------- |
| 1   | React 入門      | 山田太郎 | 1       | 2024-01-15 14:20:00 |
| 2   | JavaScript 基礎 | 佐藤花子 | 1       | 2024-01-15 15:10:00 |
| 3   | Python 入門     | 田中次郎 | 2       | 2024-01-15 16:30:00 |
