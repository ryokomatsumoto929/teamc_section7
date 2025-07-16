import { useEffect } from "react";
import { useRouter } from "next/navigation";

// 未ログインユーザーを/login へリダイレクト
export const useRequireAuth = () => {
  const router = useRouter();

  useEffect(() => {
    const token = localStorage.getItem("token");

    if (!token) {
      router.push("/login");
    }
  }, [router]);
};

// ログイン済みユーザーを/books へリダイレクト
export const useRedirectIfAuthenticated = () => {
  const router = useRouter();

  useEffect(() => {
    const token = localStorage.getItem("token");

    if (token) {
      router.push("/books");
    }
  }, [router]);
};
