"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import LogoutButton from "./LogoutButton";

export default function Navbar() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);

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
      {/* ログイン状態で表示を切り替え */}
      {isLoggedIn ? (
        <>
          {/* ログインしている時だけ表示 */}
          <Link href="/books">自分の書籍一覧</Link>
          <Link href="/books/new">書籍追加</Link>
          <LogoutButton />
        </>
      ) : (
        <>
          {/* ログインしていない時だけ表示 */}
          <Link href="/login">ログイン</Link>
          <Link href="/signup">新規アカウント登録</Link>
        </>
      )}
    </nav>
  );
}
