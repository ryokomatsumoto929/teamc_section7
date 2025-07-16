import { useEffect } from "react";
import { useRouter } from "next/navigation";

// 既存のフック（未ログインユーザーを/loginへ）
export const useRequireAuth = () => {
  const router = useRouter();

  useEffect(() => {
    const token = localStorage.getItem("access_token");

    if (!token) {
      router.push("/login");
    }
  }, [router]);
};

// 新規追加：ログイン済みユーザーを/booksへリダイレクト
export const useRedirectIfAuthenticated = () => {
  const router = useRouter();

  useEffect(() => {
    const token = localStorage.getItem("access_token");

    if (token) {
      router.push("/books");
    }
  }, [router]);
};
