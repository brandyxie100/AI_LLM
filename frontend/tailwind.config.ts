import type { Config } from 'tailwindcss';

const config: Config = {
  content: ['./src/**/*.{js,ts,jsx,tsx,mdx}'],
  theme: {
    extend: {
      colors: {
        kid: {
          blue: '#4F9CF9',
          purple: '#A855F7',
          pink: '#F472B6',
          yellow: '#FBBF24',
          green: '#34D399',
        },
      },
    },
  },
  plugins: [],
};

export default config;
