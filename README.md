# TeamC Section7 - 認証機能付き書籍管理アプリ

## 📖 プロジェクト概要

Flask + Next.js で構築する書籍管理アプリケーション。JWT認証機能を実装し、ユーザーが書籍名と作成日時のシンプルな書籍情報を管理できるWebアプリです。

**MVP（Minimum Viable Product）仕様:**
- ユーザー認証（サインアップ/ログイン）
- 書籍の登録・一覧表示・削除
- 認証ガード機能
- レスポンシブUI

## 🛠️ 技術スタック

### バックエンド
- **Flask** - 軽量Webフレームワーク
- **Flask-SQLAlchemy** - ORM
- **Flask-JWT-Extended** - JWT認証
- **PostgreSQL** - データベース
- **Docker** - コンテナ化

### フロントエンド
- **Next.js (TypeScript)** - React フレームワーク
- **Tailwind CSS** - スタイリング
- **Fetch API** - API通信

### 開発環境
- **Docker Compose** - 開発環境管理
- **GitHub** - バージョン管理
- **GitHub Projects** - タスク管理（カンバン方式）

## 🚀 環境構築

### 前提条件
- Docker & Docker Compose がインストール済み
- Node.js 18+ がインストール済み
- Git がインストール済み

### 1. リポジトリのクローン
```bash
git clone https://github.com/ms-engineer-bc25-06/teamc_section7.git
cd teamc_section7
```

### 2. 環境変数ファイルの作成
```bash
# バックエンド環境変数
cd backend
cp .env.example .env  # .envファイルを作成して以下を設定

# backend/.env の内容
DATABASE_URL=postgresql://postgres:postgres@db:5432/bookapp
FLASK_ENV=development
FLASK_DEBUG=True
JWT_SECRET_KEY=your-super-secret-jwt-key-change-in-production
SECRET_KEY=your-secret-key-for-flask-sessions
```

### 3. バックエンド + データベース起動
```bash
# プロジェクトルートで実行
docker compose up --build

# アクセス確認
curl http://localhost:5001/ping
# 期待される応答: {"message": "pong!"}
```

### 4. フロントエンド起動（ローカル）
```bash
cd frontend
npm install
npm run dev

# アクセス: http://localhost:3000
```

## 📁 プロジェクト構成

```
teamc_section7/
├── compose.yml                 # Docker Compose設定
├── README.md                   # このファイル
├── backend/                    # Flask API
│   ├── .env                   # 環境変数（要作成）
│   ├── main.py                # エントリーポイント
│   ├── requirements.txt       # Python依存関係
│   ├── Dockerfile            # Dockerイメージ定義
│   └── app/
│       ├── __init__.py       # Application Factory
│       ├── models.py         # データベースモデル
│       └── routes.py         # APIルート定義
└── frontend/                  # Next.js アプリ
    ├── package.json
    ├── src/
    └── ...
```

## 🔌 API エンドポイント

### 基本
- `GET /ping` - ヘルスチェック

### 認証 (Aさん担当)
- `POST /api/auth/signup` - ユーザー登録
- `POST /api/auth/login` - ログイン  
- `GET /api/auth/profile` - ユーザー情報取得 (JWT必須)

### 書籍管理 (Bさん担当) - MVP版
- `GET /api/books` - 書籍一覧
- `POST /api/books` - 書籍作成 (JWT必須)
- `DELETE /api/books/:id` - 書籍削除 (JWT必須)

**書籍データ構造（簡素版）:**
```json
{
  "id": 1,
  "title": "書籍名",
  "created_at": "2025-07-14T10:00:00Z"
}
```

## 🎯 開発フロー（チーム開発）

### ブランチ戦略
```bash
main          # 本番環境
├── develop   # 開発統合ブランチ  
│   ├── feature/user-authentication    # 認証機能
│   ├── feature/book-crud             # 書籍CRUD
│   └── feature/ui-components         # UIコンポーネント
```

### 開発手順
1. developブランチから新しいフィーチャーブランチを作成
2. GitHub Issuesで作業を管理（カンバン方式）
3. 実装完了後、プルリクエストを作成
4. コードレビュー後、developにマージ

### 作業開始時
```bash
git checkout develop
git pull origin develop
git checkout -b feature/your-feature-name

# 作業...

git add .
git commit -m "feat: 機能の説明"
git push origin feature/your-feature-name
```

## 📝 開発ルール

### コミットメッセージ
- `feat:` 新機能
- `fix:` バグ修正
- `docs:` ドキュメント
- `style:` コードスタイル
- `refactor:` リファクタリング
- `test:` テスト追加

### コーディング規約
- **Python**: PEP 8準拠
- **TypeScript**: ESLint + Prettier
- **命名**: 英語、わかりやすい名前

## 🐛 トラブルシューティング

### ポート競合エラー
```bash
# エラー: bind: address already in use
lsof -i :5001  # ポート使用状況確認
```

### データベース接続エラー
```bash
# PostgreSQLコンテナの状態確認
docker compose logs db
```

### フロントエンドビルドエラー
```bash
# node_modulesを再インストール
rm -rf node_modules package-lock.json
npm install
```

## 🤝 チーム情報

### 担当分担
- **りょうこ 🧑‍💼**: 認証機能（サインアップ/ログイン/JWT管理）
  - Flask-JWT-Extended, Next.jsフォーム, fetch
- **めぐ 📚**: 本のCRUD（登録・取得・削除）
  - Flask REST API, SWR, SQLAlchemy
- **さやか 🖼️**: UIと画面遷移全体、認証ガード、状態管理  
  - Next.jsルーティング, コンポーネント整理, SWR, ページ構成



## 📚 参考資料

- [Flask公式ドキュメント](https://flask.palletsprojects.com/)
- [Flask-JWT-Extended](https://flask-jwt-extended.readthedocs.io/)
- [Next.js公式ドキュメント](https://nextjs.org/docs)
- [SQLAlchemy](https://docs.sqlalchemy.org/)

---

**開発開始前に必ず環境構築を完了させてください。質問は Slack または GitHub Issues でお願いします。**
