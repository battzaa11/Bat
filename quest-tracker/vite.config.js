import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  // Relative base so the built assets resolve correctly regardless of the
  // subpath they're served from (e.g. GitHub Pages project sites at
  // https://<user>.github.io/<repo>/).
  base: './',
  plugins: [react()],
  server: {
    host: true,
  },
});
