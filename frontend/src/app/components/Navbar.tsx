"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import LogoutButton from "./LogoutButton";
import { useCurrentUser } from "../hooks/useCurrentUser";

export default function Navbar() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const { user, isLoading } = useCurrentUser();

  // ログイン状態をチェック
  useEffect(() => {
    const checkLoginStatus = () => {
      const token = localStorage.getItem("token");
      setIsLoggedIn(!!token);
    };

    // 初回チェック
    checkLoginStatus();

    // localStorageの変更を監視
    window.addEventListener("storage", checkLoginStatus);

    // カスタムイベントも監視（同じタブ内の変更用）
    window.addEventListener("auth-change", checkLoginStatus);

    return () => {
      window.removeEventListener("storage", checkLoginStatus);
      window.removeEventListener("auth-change", checkLoginStatus);
    };
  }, []);

  return (
    <nav className="bg-gray-100 p-4 shadow-md flex gap-4">
      <div className="flex gap-4">
        {/* ログイン状態で表示を切り替え */}
        {isLoggedIn ? (
          <>
            {/* ログインしている時だけ表示 */}
            <Link href="/books">自分の書籍一覧</Link>
            <Link href="/books/new">書籍追加</Link>
          </>
        ) : (
          <>
            {/* ログインしていない時だけ表示 */}
            <Link href="/login">ログイン</Link>
            <Link href="/signup">新規アカウント登録</Link>
          </>
        )}
      </div>

      {/* ユーザー名表示とログアウトボタン */}
      <div className="flex items-center gap-4">
        {isLoggedIn && !isLoading && user && (
          <span className="text-gray-700">こんにちは {user.username} さん</span>
        )}
        {isLoggedIn && <LogoutButton />}
      </div>
    </nav>
  );
}
