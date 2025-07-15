# 🌿 Git 運用ルール

## 📋 基本的な考え方

- **develop ブランチ**: 開発用のメインブランチ
- **feature ブランチ**: 新機能開発用のブランチ
- **main/master ブランチ**: 本番用（今回は使用しない）

## 🌿 ブランチ命名規則

### パターン

```
feature/機能名
```

### 例

```
feature/login-page          # ログイン画面
feature/book-list          # 本一覧機能
feature/add-book           # 本追加機能
feature/user-registration  # ユーザー登録機能
```

## 💬 コミットメッセージ規則

### 基本形式

```
種類: 変更内容
```

### 種類一覧

- `add`: 新規追加（ファイル、機能）
- `fix`: バグ修正
- `update`: 機能更新・改善
- `remove`: 削除
- `docs`: ドキュメント変更

### 例

```
add: ログイン画面のコンポーネントを追加
fix: パスワード入力時のバリデーション修正
update: 本一覧のデザインを改善
remove: 不要なコンソールログを削除
docs: README.mdにセットアップ手順を追加
```

## 🔄 基本的な作業の流れ

### 1. 最新の develop ブランチを取得

```bash
# developブランチに移動
git checkout develop

# 最新の変更を取得
git pull origin develop
```

### 2. 新しい feature ブランチを作成

```bash
# featureブランチを作成して移動
git checkout -b feature/login-page
```

### 3. 作業を進める

```bash
# ファイルを編集後、変更を確認
git status

# 変更を追加
git add .

# コミット
git commit -m "add: ログイン画面のコンポーネントを追加"
```

### 4. 定期的にプッシュ

```bash
# リモートにプッシュ
git push origin feature/login-page
```

### 5. 作業完了後、プルリクエスト作成

1. GitHub でプルリクエスト作成
2. タイトル：`[機能名] 簡単な説明`
3. 説明：何を作ったか、どう動作するか
4. レビュアーを指定

### 6. マージ後の後片付け

```bash
# developブランチに戻る
git checkout develop

# 最新を取得
git pull origin develop

# 作業済みのfeatureブランチを削除
git branch -d feature/login-page
```

## 🚨 やってはいけないこと

### ❌ 直接 develop ブランチで作業

```bash
# これはダメ！
git checkout develop
# ここで直接ファイルを編集してコミット
```

### ❌ 曖昧なコミットメッセージ

```bash
# これはダメ！
git commit -m "修正"
git commit -m "更新"
git commit -m "変更"
```

### ❌ 巨大なコミット

```bash
# これはダメ！一度に10個のファイルを変更
git add .
git commit -m "add: 全機能を追加"
```

## ✅ 良い習慣

### 📝 こまめなコミット

```bash
# 小さな単位でコミット
git add src/components/LoginForm.tsx
git commit -m "add: ログインフォームコンポーネントを追加"

git add src/pages/login.tsx
git commit -m "add: ログインページを追加"
```

### 🔄 定期的な同期

```bash
# 作業開始前に必ず最新を取得
git checkout develop
git pull origin develop
git checkout feature/your-feature
git merge develop  # 最新のdevelopを取り込む
```

## 🆘 困ったときのコマンド

### 間違ったファイルを add してしまった

```bash
# addを取り消し
git reset HEAD ファイル名

# 全部取り消し
git reset HEAD .
```

### 間違ったコミットメッセージを書いてしまった

```bash
# 直前のコミットメッセージを修正
git commit --amend -m "正しいメッセージ"
```

### 間違ったブランチで作業してしまった

```bash
# 変更を一時保存
git stash

# 正しいブランチに移動
git checkout correct-branch

# 変更を復元
git stash pop
```

### マージコンフリクトが発生した

```bash
# コンフリクトファイルを確認
git status

# ファイルを手動で修正後
git add 修正したファイル
git commit -m "fix: マージコンフリクトを解決"
```

## 📋 プルリクエストの書き方

### タイトル例

```
[ログイン機能] ユーザー認証機能を追加
[本管理] 本一覧表示機能を実装
[UI改善] レスポンシブデザインを適用
```

### 説明テンプレート

```markdown
## 変更内容

- ログイン画面のコンポーネントを追加
- バリデーション機能を実装
- エラーハンドリングを追加

## 確認方法

1. http://localhost:3000/login にアクセス
2. メールアドレスとパスワードを入力
3. ログインボタンをクリック

## 注意点

- まだユーザー登録機能は未実装
- テストデータでの動作確認のみ
```

## 🎯 チーム開発のポイント

1. **作業開始前**: 必ず最新の develop を取得
2. **作業中**: こまめにコミット・プッシュ
3. **作業完了後**: プルリクエストを作成
4. **困ったとき**: チームメンバーに相談

## 🔄 更新履歴

- 2025-07-15: 初版作成
- 今後、運用しながら改善予定
