import useSWR from "swr";

// ユーザー情報の型定義
interface User {
  id: number;
  username: string;
  email: string;
}

// fetcher関数
const fetcher = async (url: string) => {
  const token = localStorage.getItem("token");
  if (!token) throw new Error("No token");

  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  if (!res.ok) throw new Error("Failed to fetch");
  return res.json();
};

// カスタムフック
export const useCurrentUser = () => {
  const { data, error, isLoading } = useSWR<{ user: User }>(
    "http://localhost:5001/api/auth/profile",
    fetcher,
    {
      // エラー時のリトライを制限
      errorRetryCount: 1,
      // トークンがない場合は実行しない
      shouldRetryOnError: false,
    }
  );

  return {
    user: data?.user,
    isLoading,
    isError: error,
  };
};
