/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        paper: {
          DEFAULT: '#f2e9d8',
          50: '#fdfbf5',
          100: '#f8f1e2',
          300: '#f2e9d8',
          500: '#e6d7b8',
          700: '#c7b088',
        },
        ink: {
          DEFAULT: '#241c14',
          900: '#1a140e',
          700: '#3a2e21',
          500: '#5c4c3a',
        },
        sepia: {
          DEFAULT: '#8a6f4e',
          300: '#b39a76',
          500: '#8a6f4e',
          700: '#5e4a32',
        },
        rule: {
          DEFAULT: '#a13d34',
          500: '#a13d34',
          700: '#7c2e27',
        },
      },
      fontFamily: {
        display: ['"Playfair Display"', 'ui-serif', 'Georgia', 'serif'],
        body: ['"Source Serif 4"', 'ui-serif', 'Georgia', 'serif'],
      },
      keyframes: {
        popIn: {
          '0%': { transform: 'scale(0.96)', opacity: '0' },
          '100%': { transform: 'scale(1)', opacity: '1' },
        },
      },
      animation: {
        popIn: 'popIn 0.2s ease-out',
      },
    },
  },
  plugins: [],
};
