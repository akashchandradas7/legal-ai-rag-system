/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          navy: '#0f172a',
          gold: '#fbbf24',
          gray: '#f8fafc',
          text: '#334155'
        }
      }
    },
  },
  plugins: [],
}
