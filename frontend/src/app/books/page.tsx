// 「ログイン中のユーザーの本の一覧」を表示するページ(APIから「自分が登録した本一覧」を取得して一覧表示)
// 書籍が1つもない場合は「まだ登録されていません」と表示

"use client";

import React, { JSX } from "react"; // JSX型エラー対策
import useSWR from "swr";
import Link from "next/link";
import { useCurrentUser } from "../hooks/useCurrentUser";

export default function BooksPage(): JSX.Element {
  const { user } = useCurrentUser();

  const { data, error, isLoading } = useSWR(
    "http://localhost:5001/api/books",
    async (url) => {
      const res = await fetch(url, {
        headers: {
          Authorization: `Bearer ${localStorage.getItem("token") || ""}`,
        },
      });
      if (!res.ok) throw new Error("エラー");
      return res.json();
    }
  );

  if (isLoading) return <p>読み込み中...</p>;
  if (error) return <p>取得に失敗しました</p>;

  return (
    <div className="container mx-auto p-4">
      {/* ユーザー名を含むタイトル */}
      <h1 className="text-2xl font-bold mb-4">
        {user ? `${user.username}さんの書籍一覧` : "書籍一覧"}
      </h1>

      {!data || data.length === 0 ? (
        <p>書籍が登録されていません。</p>
      ) : (
        <ul className="space-y-2">
          {data.map((book: any) => (
            <li key={book.id} className="border p-3 rounded">
              {/* XSS対策: JSX式により自動エスケープされる */}
              <strong>{book.title}</strong> - {book.author}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
