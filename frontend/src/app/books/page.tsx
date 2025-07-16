// 「ログイン中のユーザーの本の一覧」を表示するページ(APIから「自分が登録した本一覧」を取得して一覧表示)
// 書籍が1つもない場合は「まだ登録されていません」と表示

"use client";

import { useRequireAuth } from "../hooks/useAuth";

export default function BooksPage() {
  useRequireAuth(); // 認証チェック

  return <h1>各ユーザーの本の一覧ページ</h1>;
}
