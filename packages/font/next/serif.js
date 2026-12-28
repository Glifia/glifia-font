import localFont from "next/font/local";

export const GlifiaSerif = localFont({
  src: [
    { path: "../assets/GlifiaSerif-Variable.woff2", weight: "300 900", style: "normal" },
  ],
  variable: "--font-glifia-serif",
  display: "swap",
  adjustFontFallback: "Times New Roman",
  fallback: ["ui-serif", "Georgia", "serif"],
});
