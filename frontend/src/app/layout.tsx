import "./globals.css";
import Navbar from "../app/components/Navbar";

// ページの <head> に挿入される情報（ブラウザのタブに表示されるタイトル）
export const metadata = {
  title: "Bookshelf App",
  description: "本の管理アプリ",
};

// 全ページのレイアウトベース
export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ja">
      <body>
        <Navbar />
        <main className="p-4">{children}</main>
      </body>
    </html>
  );
}
