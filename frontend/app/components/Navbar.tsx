import Link from "next/link";

export default function Navbar() {
  return (
    <nav className="bg-gray-100 p-4 shadow-md flex gap-4">
      <Link href="/login">ログイン</Link>
      <Link href="/signup">新規登録</Link>
      <Link href="/books">本一覧</Link>
      <Link href="/logout">ログアウト</Link> {/* 仮リンク */}
    </nav>
  );
}
