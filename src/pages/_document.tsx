import { Head, Html, Main, NextScript } from "next/document";
import author from "@/lib/fonts";

export default function Document() {
  return (
    <Html lang="en" className={author.className}>
      <Head />
      <body>
          <Main/>
          <NextScript/>
      </body>
    </Html>
  );
}
