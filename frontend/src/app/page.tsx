"use client";

import React from "react";
import useSWR from "swr";

// fetcher関数を定義
const fetcher = (url: string) => fetch(url).then((res) => res.json());

export default function HomePage() {
  // 全ユーザーの書籍を取得
  const { data, error, isLoading } = useSWR(
    "http://localhost:5001/api/books/all",
    fetcher
  );

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-3xl font-bold mb-8">📚 書籍管理アプリ</h1>

      {/* ログインユーザー向けのメッセージ */}
      <div className="bg-blue-50 p-4 rounded-lg mb-8">
        <p className="text-gray-700">
          ログイン後は、ナビゲーションから「自分の書籍一覧」や「書籍追加」ができます。
        </p>
      </div>

      {/* みんなの書籍一覧セクション */}
      <section>
        <h2 className="text-2xl font-bold mb-4">みんなの書籍一覧</h2>

        {/* ローディング状態 */}
        {isLoading && (
          <div className="text-center py-8">
            <p className="text-gray-500">読み込み中...</p>
          </div>
        )}

        {/* エラー状態 */}
        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
            書籍の取得に失敗しました。
          </div>
        )}

        {/* データがない場合 */}
        {data && data.length === 0 && (
          <div className="text-center py-8">
            <p className="text-gray-500">まだ誰も書籍を登録していません。</p>
            <p className="text-sm text-gray-400 mt-2">
              ログインして最初の書籍を登録してみましょう！
            </p>
          </div>
        )}

        {/* 書籍一覧 */}
        {data && data.length > 0 && (
          <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
            {data.map((book: any) => (
              <div
                key={book.id}
                className="border border-gray-200 rounded-lg p-4 hover:shadow-lg transition-shadow"
              >
                <h3 className="font-bold text-lg mb-2">{book.title}</h3>
                <p className="text-gray-600 mb-2">著者: {book.author}</p>
                <p className="text-sm text-gray-500">
                  投稿者: {book.user_name}
                </p>
                <p className="text-xs text-gray-400 mt-2">
                  {new Date(book.created_at).toLocaleDateString("ja-JP")}
                </p>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}
