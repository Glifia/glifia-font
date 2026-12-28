import localFont from "next/font/local";

export const GlifiaSans = localFont({
  src: [
    { path: "../assets/GlifiaSans-Variable.woff2", weight: "100 900", style: "normal" },
    { path: "../assets/GlifiaSans-Italic-Variable.woff2", weight: "100 900", style: "italic" },
  ],
  variable: "--font-glifia-sans",
  display: "swap",
  adjustFontFallback: "Arial",
  fallback: ["ui-sans-serif", "system-ui", "sans-serif"],
});
