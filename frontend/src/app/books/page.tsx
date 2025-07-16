// 「ログイン中のユーザーの本の一覧」を表示するページ(APIから「自分が登録した本一覧」を取得して一覧表示)
// 書籍が1つもない場合は「まだ登録されていません」と表示

"use client";

<<<<<<< HEAD:frontend/app/books/page.tsx
import React, { JSX } from "react"; // JSX型エラー対策
import useSWR from "swr";

export default function BooksPage(): JSX.Element {
  const { data, error, isLoading } = useSWR("/api/books", async (url) => {
    const res = await fetch(url, {
      headers: {
        Authorization: `Bearer ${localStorage.getItem("token") || ""}`,
      },
    });
    if (!res.ok) throw new Error("エラー");
    return res.json();
  });

  if (isLoading) return <p>読み込み中...</p>;
  if (error) return <p>取得に失敗しました</p>;
  if (!data || data.length === 0) return <p>書籍が登録されていません。</p>;

  return (
    <div>
      <h1>あなたの書籍一覧</h1>
      <ul>
        {data.map((book: any) => (
          <li key={book.id}>
            <strong>{book.title}</strong> - {book.author}
          </li>
        ))}
      </ul>
    </div>
  );
=======
import { useRequireAuth } from "../hooks/useAuth";

export default function BooksPage() {
  useRequireAuth(); // 認証チェック

  return <h1>各ユーザーの本の一覧ページ</h1>;
>>>>>>> develop:frontend/src/app/books/page.tsx
}
