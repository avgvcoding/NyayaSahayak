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
        paper: "#f7f1e8",
        ivory: "#fffaf2",
        ink: "#18151a",
        brass: "#c59a47",
        brick: "#813b2c",
        moss: "#51644f",
        slate: "#5d6673",
      },
      boxShadow: {
        card: "0 24px 80px rgba(24, 21, 26, 0.12)",
      },
      borderRadius: {
        xl2: "1.5rem",
      },
    },
  },
  plugins: [],
};

export default config;
