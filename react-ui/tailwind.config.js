/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
    "./components/**/*.{js,jsx,ts,tsx}",
  ],
  darkMode: ['class', '[data-theme="dark"]'],
  theme: {
    extend: {
      colors: {
        // Light theme colors
        'bg-light': '#F7FAFB',
        'card-light': '#FFFFFF',
        'text-light': '#0f172a',
        // Dark theme colors
        'bg-dark': '#0b0f14',
        'card-dark': '#121316',
        'text-dark': '#E6EEF6',
        // Accent colors (CSS variables)
        'accent': 'var(--accent-color)',
        'accent-gradient': 'var(--accent-gradient)',
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
      },
      fontSize: {
        base: '17px',
      },
      boxShadow: {
        'card': '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)',
        'card-hover': '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)',
        'neumorphic': '8px 8px 16px #bebebe, -8px -8px 16px #ffffff',
      },
      transitionDuration: {
        '150': '150ms',
      },
    },
  },
  plugins: [],
}

