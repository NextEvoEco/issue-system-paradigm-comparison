/**
 * Vitest Configuration for Frontend Tests
 */

import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    globals: true,
    environment: 'jsdom',
    setupFiles: ['./setup.ts'],
    coverage: {
      provider: 'v8',
      reporter: ['text', 'json', 'html'],
      exclude: [
        'node_modules/',
        'mocks/',
        '*.config.ts',
        '*.test.ts'
      ],
      thresholds: {
        lines: 80,
        functions: 80,
        branches: 80,
        statements: 80
      }
    },
    include: ['**/*.test.ts'],
    testTimeout: 10000,
    hookTimeout: 10000,
    isolate: true,
    reporters: ['verbose']
  },
  resolve: {
    alias: {
      '@': '/src/frontend/src'
    }
  }
});