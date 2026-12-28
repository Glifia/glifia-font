import localFont from "next/font/local";

export const GlifiaMono = localFont({
  src: [
    { path: "../assets/GlifiaMono-Variable.woff2", weight: "100 900", style: "normal" },
    { path: "../assets/GlifiaMono-Italic-Variable.woff2", weight: "100 900", style: "italic" },
  ],
  variable: "--font-glifia-mono",
  display: "swap",
  adjustFontFallback: false,
  fallback: ["ui-monospace", "SFMono-Regular", "Menlo", "Consolas", "monospace"],
});
