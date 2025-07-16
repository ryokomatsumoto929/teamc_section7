// 既に登録済みのユーザーが「ログイン」するページ
//成功したら /books ページに遷移、失敗したらエラーメッセージ表示

"use client";

import { useRedirectIfAuthenticated } from "../hooks/useAuth";

export default function LoginPage() {
  // ログイン済みの場合は/booksへリダイレクト
  useRedirectIfAuthenticated();

  return <div>{/* 既存のログインフォーム */}</div>;
}
