# 🛠️ 開発環境構築手順書

## 📋 事前準備

以下がインストールされていることを確認してください：

- Docker Desktop
- Node.js (v18 以上)
- Python (v3.11)
- Git

## 📁 プロジェクト構成

```
my-bookshelf-app/
├── frontend/          # Next.js (React + TypeScript)
├── backend/           # Flask (Python)
│   ├── .env          # 環境変数
│   ├── Dockerfile    # Dockerイメージ設定
│   ├── requirements.txt
│   └── main.py       # Flask起動ファイル
├── docker-compose.yml # Docker構成
└── docs/             # 設計書
```

## 🚀 初回セットアップ

### 1. リポジトリをクローン

```bash
# GitHubからプロジェクトをクローン
git clone <リポジトリURL>
cd my-bookshelf-app
```

### 2. バックエンドの環境変数設定

```bash
# backend/.env ファイルを作成（既に作成済みの場合はスキップ）
cd backend
cat > .env << EOF
DATABASE_URL=postgresql://postgres:postgres@db:5432/bookapp
JWT_SECRET_KEY=your-secret-key
EOF
cd ..
```

### 3. データベース起動

```bash
# PostgreSQLをDockerで起動
docker-compose up -d db

# 起動確認（以下のメッセージが出れば成功）
# "database system is ready to accept connections"
```

### 4. データベース接続確認

```bash
# PostgreSQLに接続してみる
docker exec -it <コンテナ名> psql -U postgres -d bookapp

# 接続できたら以下のコマンドで確認
\l  # データベース一覧
\q  # 終了
```

### 5. バックエンド起動

```bash
# 新しいターミナルを開いて
cd backend

# 必要なパッケージをインストール
pip install -r requirements.txt

# Flask起動
python main.py
```

**確認：** `http://localhost:5000` で Flask が起動しているか確認

### 6. フロントエンド起動

```bash
# さらに新しいターミナルを開いて
cd frontend

# 必要なパッケージをインストール
npm install

# Next.js起動
npm run dev
```

**確認：** `http://localhost:3000` で Next.js が起動しているか確認

## 🔧 日常的な開発作業

### 毎回の起動手順

```bash
# 1. データベース起動
docker-compose up -d db

# 2. バックエンド起動（新しいターミナル）
cd backend
python main.py

# 3. フロントエンド起動（新しいターミナル）
cd frontend
npm run dev
```

### 終了手順

```bash
# 各ターミナルで Ctrl+C を押して停止

# データベースも停止する場合
docker-compose down
```

## 🗄️ データベース操作

### データベースに接続

```bash
# PostgreSQLに接続
docker exec -it $(docker-compose ps -q db) psql -U postgres -d bookapp
```

### 基本的な SQL 操作

```sql
-- テーブル一覧を確認
\dt

-- usersテーブルの中身を確認
SELECT * FROM users;

-- booksテーブルの中身を確認
SELECT * FROM books;

-- 終了
\q
```

### データベースをリセット

```bash
# コンテナを停止・削除
docker-compose down -v

# 再度起動
docker-compose up -d db
```

## 🛠️ 開発ツール

### DBeaver（データベース管理）

**接続情報：**

- Host: localhost
- Port: 15432
- Database: bookapp
- Username: postgres
- Password: postgres

### VSCode 拡張機能（推奨）

- Python
- Python Docstring Generator
- ES7+ React/Redux/React-Native snippets
- Tailwind CSS IntelliSense

## 🚨 よくあるエラーと解決方法

### 1. PostgreSQL が起動しない

```bash
# エラー確認
docker-compose logs db

# 解決方法：ポート競合の場合
docker-compose down
docker-compose up -d db
```

### 2. "port 5000 is already in use"

```bash
# 5000番ポートを使用しているプロセスを確認
lsof -i :5000

# プロセスを終了
kill -9 <PID>
```

### 3. "pip install"でエラー

```bash
# Python仮想環境を作成
python -m venv venv

# 仮想環境を有効化
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

# 再度インストール
pip install -r requirements.txt
```

### 4. データベース接続エラー

```bash
# データベースが起動しているか確認
docker-compose ps

# 環境変数を確認
cat backend/.env
```

### 5. "npm install"でエラー

```bash
# Node.jsのバージョン確認
node --version

# npm キャッシュクリア
npm cache clean --force

# 再度インストール
npm install
```

## 📝 動作確認チェックリスト

- [ ] PostgreSQL が起動している（`docker-compose ps`で確認）
- [ ] Flask API が起動している（`http://localhost:5000`にアクセス）
- [ ] Next.js が起動している（`http://localhost:3000`にアクセス）
- [ ] データベースに接続できる（DBeaver 等で確認）

## 🆘 困ったときは

1. **エラーメッセージを確認**：ターミナルのエラーメッセージをよく読む
2. **再起動**：`docker-compose down` → `docker-compose up -d db`
3. **チームメンバーに相談**：同じエラーに遭遇した人がいるかも
4. **ドキュメントを更新**：解決方法が分かったらこのファイルに追記

## 🔄 更新履歴

- 2024-07-15: 初版作成
- 今後、エラー対応などを追記予定
