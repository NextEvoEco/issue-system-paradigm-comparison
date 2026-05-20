/**
 * Vitest Configuration for Frontend Tests
 */

export default {
  test: {
    globals: true,
    environment: 'node',
    setupFiles: ['./setup.ts'],
    include: ['**/*.test.ts'],
    testTimeout: 10000,
    hookTimeout: 10000,
    isolate: true
  },
  resolve: {
    alias: {
      '/src': '../../src'
    }
  }
};
