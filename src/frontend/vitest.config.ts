import { defineConfig } from 'vitest/config';
import path from 'path';

export default defineConfig({
  resolve: {
    alias: {
      '@': path.resolve(__dirname),
      '@src': path.resolve(__dirname),
      '@tests': path.resolve(__dirname, '../../tests/frontend'),
    },
  },
  test: {
    // Test files location - explicitly include all test locations
    include: [
      './**/*.{test,spec}.{ts,tsx}',  // src/frontend tests
      './tests/**/*.{test,spec}.{ts,tsx}',  // src/frontend/tests tests
    ],
    // Exclude patterns
    exclude: [
      '**/node_modules/**',
      '**/dist/**',
      '**/cypress/**',
      '**/.{idea,git,cache,output,temp}/**',
      '**/{karma,rollup,webpack,vite,vitest,jest,ava,babel,nyc,cypress,tsup,build}.config.*',
    ],
    // Test environment
    environment: 'jsdom',
    // Global setup
    globals: true,
    // Setup files
    setupFiles: [],
    // Type checking
    typecheck: {
      enabled: false,
    },
    // Transform options
    transformMode: {
      ssr: false,
      web: [/\.(tsx?|jsx)$/],
    },
    // Allow running tests from different directories
    allowOnly: true,
  },
});
