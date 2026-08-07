import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        ink: "#0A0A0A",
        paper: "#FFFFFF",
        muted: "#9A9A9A",
        accent: "#2B6BFF",
        ember: "#FF7A29",
        deepblue: "#1B2CC1",
        lavender: "#DDE1F8",
        line: "rgba(255,255,255,0.1)",
      },
      fontFamily: {
        display: ["var(--font-display)", "sans-serif"],
        body: ["var(--font-body)", "sans-serif"],
        mono: ["var(--font-mono)", "monospace"],
      },
      letterSpacing: {
        eyebrow: "0.22em",
      },
      screens: {
        xs: "390px",
      },
    },
  },
  plugins: [],
};
export default config;
