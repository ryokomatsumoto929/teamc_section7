// 「特定の本の詳細」を表示するページ(URLの [id] に対応する本の詳細情報を取得して表示)
// （必要があれば）編集・削除ボタンもここに追加

"use client";

import { useRequireAuth } from "../../hooks/useAuth";

/**
 * 📚 書籍詳細ページ
 *
 * 【Bさんへ】
 * このページは個別の本の詳細を表示するページです。
 * URLは /books/1 や /books/2 のように、本のIDが入ります。
 *
 * 【実装してほしいこと】
 * 1. params.id を使って、その本の情報をAPIから取得してください
 *    例: GET /api/books/1 のようなAPIを呼ぶ
 *
 * 2. 取得した本の情報を画面に表示してください
 *    - タイトル
 *    - 著者名
 *
 * 【注意点】
 * - useRequireAuth() は認証チェックなので、削除しないでください！
 * - ログインしていない人は自動的にログインページに飛ばされます
 *
 * 【実装の参考】
 * /books/page.tsx の一覧取得と似たような感じで実装できます
 */

export default function BookDetailPage({ params }: { params: { id: string } }) {
  // 🔐 認証チェック（ログインしてない人は入れないようにする）
  useRequireAuth();

  // 📝 Bさんがここに実装を追加
  // 例えば：
  // const [book, setBook] = useState(null);
  //
  // useEffect(() => {
  //   // ここでAPIを呼んで本の情報を取得
  //   fetch(`/api/books/${params.id}`)
  //     .then(res => res.json())
  //     .then(data => setBook(data));
  // }, [params.id]);

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-2xl font-bold mb-4">
        📖 書籍詳細ページ（Bさん実装待ち）
      </h1>

      {/* 一時的な表示 */}
      <div className="bg-yellow-100 p-4 rounded">
        <p>🚧 このページは実装中です</p>
        <p>本のID: {params.id} の詳細情報をここに表示します</p>
      </div>

      {/* Bさんが実装する部分の例 */}
      <div className="mt-8 p-4 border-2 border-dashed border-gray-300 rounded">
        <p className="text-gray-500">
          【Bさんへ】ここに以下のような情報を表示してください：
        </p>
        <ul className="list-disc list-inside text-gray-500 mt-2">
          <li>本のタイトル</li>
          <li>著者名</li>
          <li>削除ボタン（DELETE /api/books/{params.id}）</li>
        </ul>
      </div>
    </div>
  );
}
