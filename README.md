# TeamC Section7 - 認証機能付き書籍管理アプリ

## 📖 プロジェクト概要

Flask + Next.js で構築する書籍管理アプリケーション。JWT 認証機能を実装し、
ユーザーが自分の書籍を管理しつつ、全ユーザーの書籍一覧も閲覧できる Web アプリです。

### 🎯 プロジェクトの目的

**このプロジェクトは、チーム開発の実践的な学習を主目的としています。**

- **チーム開発の体験**: Git Flow、プルリクエスト、コードレビューの実践
- **GitHub 連携の習得**: Issues、Projects（カンバン）を使ったタスク管理
- **非同期コミュニケーション**: GitHub Issues/PR を活用し、時間や場所に縛られない開発
- **MVP 開発**: 最小限の機能で動くアプリを完成させることを優先

### 📝 設計方針

**シンプルさを重視した設計:**

- **テーブル構成**: User、Book の 2 テーブルのみ
- **機能範囲**: CRUD 操作に絞った最小限の実装
- **認証**: JWT 認証の基本的な実装

この設計により、チーム開発のプロセスに集中でき、全員が全体像を把握しやすくなっています。

### 🚀 主な機能

- ユーザー認証（サインアップ/ログイン）
- 書籍の登録・一覧表示・削除
- みんなの書籍一覧（認証不要）
- 自分の書籍一覧（認証必要）
- パーソナライズされたユーザー体験

## 🛠️ 技術スタック

### バックエンド

- **Flask** - 軽量 Web フレームワーク
- **Flask-SQLAlchemy** - ORM
- **Flask-JWT-Extended** - JWT 認証
- **PostgreSQL** - データベース
- **Docker** - コンテナ化

### フロントエンド

- **Next.js 14 (TypeScript)** - React フレームワーク（App Router）
- **Tailwind CSS** - スタイリング
- **SWR** - データフェッチング
- **Fetch API** - API 通信

### 開発環境

- **Docker Compose** - 開発環境管理
- **GitHub** - バージョン管理
- **GitHub Projects** - タスク管理（カンバン方式）

## 📱 画面遷移図

```mermaid
flowchart TB
    %% スタイル定義
    classDef public fill:#90EE90,stroke:#006400,stroke-width:2px
    classDef needLogin fill:#87CEEB,stroke:#00008B,stroke-width:2px
    classDef notReady fill:#FFE4B5,stroke:#FF8C00,stroke-width:2px,stroke-dasharray: 5 5

    %% 画面定義
    TOP["🏠 トップページ<br/>みんなの書籍一覧<br/>（ログイン不要）"]:::public
    LOGIN["🔐 ログイン"]:::public
    SIGNUP["📝 新規登録"]:::public
    MY_BOOKS["📚 〇〇さんの書籍一覧<br/>（要ログイン）"]:::needLogin
    ADD_BOOK["➕ 書籍追加<br/>（要ログイン）"]:::needLogin
    BOOK_DETAIL["📖 書籍詳細<br/>（未実装）"]:::notReady

    %% 実装済みの画面遷移
    LOGIN -->|ログイン成功| TOP
    SIGNUP -->|登録成功| TOP
    ADD_BOOK -->|追加完了| TOP
    MY_BOOKS -->|本をクリック| BOOK_DETAIL
    MY_BOOKS -->|トップへ戻る| TOP

    %% ヘッダーナビゲーション（常に利用可能）
    TOP -.->|ヘッダー| LOGIN
    TOP -.->|ヘッダー| SIGNUP
    TOP -.->|ヘッダー<br/>ログイン時| MY_BOOKS
    TOP -.->|ヘッダー<br/>ログイン時| ADD_BOOK
    MY_BOOKS -.->|ヘッダー| ADD_BOOK
    ADD_BOOK -.->|ヘッダー| MY_BOOKS

    %% ログアウト
    MY_BOOKS -->|ログアウト| TOP
    ADD_BOOK -->|ログアウト| TOP
```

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
 ├── compose.yml            # Docker Compose設定
 ├── README.md              # このファイル
 ├── backend                # Flask API
 │ ├── .env                 # 環境変数（要作成）
 │ ├── main.py              # エントリーポイント
 │ ├── requirements.txt     # Python依存関係
 │ ├── Dockerfile           # Dockerイメージ定義
 │ └── app/
 │     ├── __init__.py      # Application Factory
 │     ├── models.py        # データベースモデル
 │     ├── routes.py        # APIルート定義
 │     └── utils.py         # バリデーション等
 └── frontend/              # Next.js アプリ
     ├── package.json
     ├── src/
     │ └── app/    # App Router
     │   ├── page.tsx         # トップページ
     │   ├── login/           # ログインページ
     │   ├── signup/          # 新規登録ページ
     │   ├── books/           # 書籍関連ページ
     │   ├── components/      # 共通コンポーネント
     │   └── hooks/           # カスタムフック
     └── ...
```

## 🔌 API エンドポイント

### 基本

- `GET /ping` - ヘルスチェック

### 認証

- `POST /api/auth/signup` - ユーザー登録
- `POST /api/auth/login` - ログイン
- `GET /api/auth/profile` - ユーザー情報取得 (JWT 必須)

### 書籍管理

- `GET /api/books` - 自分の書籍一覧 (JWT 必須)
- `GET /api/books/all` - 全ユーザーの書籍一覧（公開）
- `POST /api/books` - 書籍作成 (JWT 必須)
- `GET /api/books/:id` - 書籍詳細
- `DELETE /api/books/:id` - 書籍削除 (JWT 必須)

**書籍データ構造:**

```json
{
  "id": 1,
  "title": "書籍名",
  "author": "著者名",
  "user_name": "投稿者名",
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
│   ├── feature/all-books-display    # みんなの書籍一覧
│   └── feature/display-username      # ユーザー名表示
```

### 開発手順

1. develop ブランチから新しいフィーチャーブランチを作成
2. GitHub Issues で作業を管理（カンバン方式）
3. 実装完了後、プルリクエストを作成
4. コードレビュー後、develop にマージ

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

- **Python**: PEP 8 準拠
- **TypeScript**: ESLint + Prettier
- **命名**: 英語、わかりやすい名前

## 🐛 トラブルシューティング

### ポート競合エラー

```bash
# エラー: bind: address already in use
lsof -i :5001  # ポート使用状況確認
kill -9 <PID>  # プロセスを終了
```

### データベース接続エラー

```bash
# PostgreSQLコンテナの状態確認
docker compose logs db

# データベースを再作成
docker compose down -v
docker compose up --build
```

### フロントエンドビルドエラー

```bash
# node_modulesを再インストール
rm -rf node_modules package-lock.json
npm install
```

## 🤝 チーム情報

### 担当分担

- **りょうこ 🧑‍💼**: 認証機能（サインアップ/ログイン/JWT 管理）
  - Flask-JWT-Extended, Next.js フォーム, fetch
- **さやか 📚**: 本の CRUD（登録・取得・削除）
  - Flask REST API, SWR, SQLAlchemy
- **めぐ 🖼️**: UI と画面遷移全体、認証ガード、状態管理
  - Next.js ルーティング, コンポーネント整理, SWR, ページ構成

### 主な実装内容

- JWT 認証による安全なユーザー管理
- みんなの書籍一覧（トップページ）
- パーソナライズされた書籍管理
- リアルタイムでのヘッダー更新

## 💭 チーム開発の学び

### 実践できたこと

- GitHub Issues でのタスク管理
- プルリクエストとコードレビュー
- ブランチ戦略（Git Flow）
- 非同期でのコミュニケーション

### 工夫した点

- シンプルなテーブル設計で全体像を把握しやすく
- MVP に機能を絞って完成を優先
- 明確な役割分担とタスクの可視化

## 📚 参考資料

- [Flask 公式ドキュメント](https://flask.palletsprojects.com/)
- [Flask-JWT-Extended](https://flask-jwt-extended.readthedocs.io/)
- [Next.js 公式ドキュメント](https://nextjs.org/docs)
- [SQLAlchemy](https://docs.sqlalchemy.org/)

---

**開発開始前に必ず環境構築を完了させてください。質問は Slack または GitHub Issues でお願いします。**
