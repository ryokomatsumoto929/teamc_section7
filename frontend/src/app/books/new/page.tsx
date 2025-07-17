// 「新しく本を登録する」ためのページ
// 成功すれば / に戻って一覧が更新される。入力チェックも必要（空欄は登録できない、など）

"use client"; // クライアントコンポーネント

import { useState } from "react";
import { useRouter } from "next/navigation";

export default function NewBookPage() {
  const [title, setTitle] = useState(""); // 本のタイトル
  const [author, setAuthor] = useState(""); // 著者名
  const [errorMessage, setErrorMessage] = useState(""); // エラー表示用
  const router = useRouter(); // ページ遷移に使う

  // フォーム送信時の処理
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault(); // ページリロードを防ぐ
    setErrorMessage(""); // エラーを初期化

    // タイトルまたは著者が空欄ならエラー
    if (!title.trim() || !author.trim()) {
      setErrorMessage("タイトルと著者は必須です");
      return;
    }

    // JWTトークンを取得（ログイン時に保存されている想定）
    const token = localStorage.getItem("token");

    try {
      // APIにPOSTリクエストを送る
      const response = await fetch("http://localhost:5001/api/books", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`, // JWTトークンをヘッダーに付与
        },
        body: JSON.stringify({ title, author }),
      });

      // 成功したらトップページ（みんなの書籍一覧）に移動
      if (response.ok) {
        router.push("/");
      } else {
        // 失敗した場合のエラー表示
        const data = await response.json();
        setErrorMessage(data.error || "登録に失敗しました");
      }
    } catch (error) {
      // 通信エラーなど
      setErrorMessage("サーバーエラーが発生しました");
    }
  };

  return (
    <div className="max-w-md mx-auto mt-8 px-4">
      <h1 className="text-xl font-bold mb-4">📘 新しい本を登録</h1>

      {/* フォーム */}
      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block mb-1">タイトル</label>
          <input
            className="w-full border px-3 py-2 rounded"
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            placeholder="例：React入門"
            required
          />
        </div>

        <div>
          <label className="block mb-1">著者</label>
          <input
            className="w-full border px-3 py-2 rounded"
            type="text"
            value={author}
            onChange={(e) => setAuthor(e.target.value)}
            placeholder="例：山田太郎"
            required
          />
        </div>

        {/* エラーメッセージ表示 */}
        {errorMessage && <p className="text-red-500 text-sm">{errorMessage}</p>}

        <button
          type="submit"
          className="w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700"
        >
          本を登録する
        </button>
      </form>
    </div>
  );
}
