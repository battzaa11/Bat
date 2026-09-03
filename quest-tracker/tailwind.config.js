/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        ink: {
          DEFAULT: '#140d24',
          900: '#0b0714',
          800: '#170f28',
          700: '#211636',
          600: '#2c1e47',
        },
        parchment: {
          DEFAULT: '#f2e4c2',
          100: '#fbf4e2',
          300: '#f2e4c2',
          500: '#e4cf9a',
          700: '#a68a58',
        },
        gold: {
          DEFAULT: '#e8b64a',
          300: '#f4d488',
          500: '#e8b64a',
          600: '#c9932a',
          700: '#9c701b',
        },
        arcane: {
          DEFAULT: '#8a5cff',
          300: '#c0aaff',
          500: '#8a5cff',
          700: '#5732b8',
        },
        ember: {
          DEFAULT: '#ff6a45',
          500: '#ff6a45',
          600: '#e0472a',
        },
        mana: {
          DEFAULT: '#33d6a6',
          500: '#33d6a6',
          600: '#1fa87f',
        },
      },
      fontFamily: {
        fantasy: ['"Cinzel"', 'ui-serif', 'Georgia', 'serif'],
        body: ['"Inter"', 'system-ui', '-apple-system', 'sans-serif'],
      },
      boxShadow: {
        glow: '0 0 14px 2px rgba(232, 182, 74, 0.55)',
        'glow-sm': '0 0 8px 1px rgba(232, 182, 74, 0.5)',
        'glow-arcane': '0 0 18px 3px rgba(138, 92, 255, 0.55)',
        'glow-ember': '0 0 18px 3px rgba(255, 106, 69, 0.55)',
        'glow-mana': '0 0 18px 3px rgba(51, 214, 166, 0.5)',
        parchment: 'inset 0 1px 0 rgba(255,255,255,0.4), 0 8px 20px -6px rgba(0,0,0,0.5)',
      },
      keyframes: {
        popIn: {
          '0%': { transform: 'scale(0.5)', opacity: '0' },
          '60%': { transform: 'scale(1.08)', opacity: '1' },
          '100%': { transform: 'scale(1)', opacity: '1' },
        },
        floatUp: {
          '0%': { transform: 'translateY(0)', opacity: '1' },
          '100%': { transform: 'translateY(-28px)', opacity: '0' },
        },
        shake: {
          '0%, 100%': { transform: 'translateX(0)' },
          '20%': { transform: 'translateX(-6px)' },
          '40%': { transform: 'translateX(6px)' },
          '60%': { transform: 'translateX(-4px)' },
          '80%': { transform: 'translateX(4px)' },
        },
        glowPulse: {
          '0%, 100%': { boxShadow: '0 0 8px 2px rgba(232,182,74,0.4)' },
          '50%': { boxShadow: '0 0 22px 6px rgba(232,182,74,0.85)' },
        },
        burst: {
          '0%': { transform: 'scale(0.3) rotate(-8deg)', opacity: '0' },
          '55%': { transform: 'scale(1.15) rotate(3deg)', opacity: '1' },
          '100%': { transform: 'scale(1) rotate(0deg)', opacity: '1' },
        },
        slideDown: {
          '0%': { transform: 'translateY(-16px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        confetti: {
          '0%': { transform: 'translateY(0) rotate(0deg)', opacity: '1' },
          '100%': { transform: 'translateY(120px) rotate(360deg)', opacity: '0' },
        },
        flicker: {
          '0%, 100%': { transform: 'scale(1) rotate(-2deg)' },
          '50%': { transform: 'scale(1.08) rotate(2deg)' },
        },
      },
      animation: {
        popIn: 'popIn 0.35s ease-out',
        floatUp: 'floatUp 1.1s ease-out forwards',
        shake: 'shake 0.4s ease-in-out',
        glowPulse: 'glowPulse 2.2s ease-in-out infinite',
        burst: 'burst 0.55s cubic-bezier(0.34,1.56,0.64,1)',
        slideDown: 'slideDown 0.3s ease-out',
        confetti: 'confetti 1.4s ease-in forwards',
        flicker: 'flicker 1.6s ease-in-out infinite',
      },
    },
  },
  plugins: [],
};
