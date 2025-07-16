// ユーザーが「新しくアカウント登録」するページ
// 成功したら自動で /books ページなどに遷移

"use client";

import { useRedirectIfAuthenticated } from "../hooks/useAuth";

export default function SignupPage() {
  // ログイン済みの場合は/booksへリダイレクト
  useRedirectIfAuthenticated();

  return <div>{/* 既存の新規登録フォーム */}</div>;
}
