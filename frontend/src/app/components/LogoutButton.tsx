"use client";

import { useRouter } from "next/navigation";

export default function LogoutButton() {
  const router = useRouter();

  const handleLogout = () => {
    // トークンを削除
    localStorage.removeItem("token");

    // カスタムイベントを発火 👈
    window.dispatchEvent(new Event("auth-change"));

    // ログアウト後、トップページへリダイレクト
    router.push("/");
  };

  return (
    <button
      onClick={handleLogout}
      className="bg-red-500 hover:bg-red-600 text-white font-bold py-2 px-4 rounded transition duration-200"
    >
      ログアウト
    </button>
  );
}
