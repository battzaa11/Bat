/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        paper: {
          DEFAULT: '#f9fafb',
          50: '#ffffff',
          100: '#f9fafb',
          300: '#f3f4f6',
          500: '#e5e7eb',
          700: '#d1d5db',
        },
        ink: {
          DEFAULT: '#111827',
          900: '#111827',
          700: '#374151',
          500: '#6b7280',
        },
        sepia: {
          DEFAULT: '#6b7280',
          300: '#9ca3af',
          500: '#6b7280',
          700: '#4b5563',
        },
        rule: {
          DEFAULT: '#059669',
          500: '#059669',
          700: '#047857',
        },
      },
      fontFamily: {
        display: ['"Inter"', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        body: ['"Inter"', 'ui-sans-serif', 'system-ui', 'sans-serif'],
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
