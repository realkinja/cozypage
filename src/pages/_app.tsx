import "./global.css";
import { AppProps } from "next/app";
import Punishment from "@/components/punishment";
import Head from "next/head";
import author from "@/lib/fonts";


export default function App({ Component, pageProps }: AppProps) {
  return (
    <div className={author.className}>
      <Head>
        <title>Cozypage – the coziest startpage</title>
      </Head>
      <main>
        <noscript>
          <Punishment />
        </noscript>

        <Component {...pageProps} />
        </main>
    </div>
  );
}
