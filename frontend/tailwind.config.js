/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#0f172a",
        mist: "#e2e8f0",
        cloud: "#f8fafc",
        accent: "#0f766e",
        amber: "#d97706",
        coral: "#dc2626"
      },
      boxShadow: {
        card: "0 20px 40px rgba(15, 23, 42, 0.08)"
      },
      fontFamily: {
        display: ["Poppins", "ui-sans-serif", "system-ui"],
        body: ["Manrope", "ui-sans-serif", "system-ui"]
      },
      backgroundImage: {
        hero: "radial-gradient(circle at top left, rgba(15,118,110,0.18), transparent 35%), radial-gradient(circle at top right, rgba(217,119,6,0.14), transparent 30%), linear-gradient(180deg, #f8fafc 0%, #eef6f4 100%)"
      }
    },
  },
  plugins: [],
};

