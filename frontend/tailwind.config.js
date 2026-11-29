/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: [
    './index.html',
    './src/**/*.{js,ts,jsx,tsx}',
  ],
  theme: {
    extend: {
      colors: {
        canvas: '#13111c',
        platform: '#f7f7f8',
        mist: '#a1a0ab',
        deploy: '#553f83',
        lilac: '#a78bfa',
        navy: '#1b2132',
        pine: '#1f2b2e',
        plum: '#251823',
        carriage: '#1c1a28',
        console: '#0b0b0f',
        track: '#6b7280',
        signal: '#42946e',
        peach: '#eab38a',
      },
      fontFamily: {
        serif: ['"IBM Plex Serif"', 'Georgia', 'Cambria', 'Times New Roman', 'serif'],
        sans: ['Inter', '-apple-system', 'BlinkMacSystemFont', '"Segoe UI"', 'sans-serif'],
        tight: ['"Inter Tight"', 'Inter', 'sans-serif'],
        mono: ['ui-monospace', 'SFMono-Regular', '"SF Mono"', '"JetBrains Mono"', 'Consolas', 'monospace'],
      },
      borderRadius: {
        flap: '4px',
        ghost: '6px',
        btn: '8px',
        window: '10px',
        card: '12px',
        panel: '16px',
        boarding: '28px',
      },
    },
  },
  plugins: [],
}
