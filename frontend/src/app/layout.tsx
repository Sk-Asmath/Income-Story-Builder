import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Income Story Builder",
  description: "Worker-controlled organizer of irregular income",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
