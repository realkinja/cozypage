import "./global.css";
import { AppProps } from "next/app";
import Punishment from "@/components/punishment";
import localFont from "next/font/local";
import Head from "next/head";

const author = localFont({
  variable: "--font-author",
  src: [
    {
      path: "../fonts/Author-Light.woff2",
      weight: "300",
      style: "normal",
    },
    {
      path: "../fonts/Author-Regular.woff2",
      weight: "400",
      style: "normal",
    },
    {
      path: "../fonts/Author-Medium.woff2",
      weight: "500",
      style: "normal",
    },
    {
      path: "../fonts/Author-Semibold.woff2",
      weight: "600",
      style: "normal",
    },
    {
      path: "../fonts/Author-Bold.woff2",
      weight: "700",
      style: "normal",
    },
  ],
});


export default function App({ Component, pageProps }: AppProps) {
  return (
    <>
    <Head>
      <title>Cozypage – the coziest startpage</title>
    </Head>
    <main className={author.className}>
      <noscript>
        <Punishment />
      </noscript>

      <Component {...pageProps} />
      </main>
    </>
  );
}
