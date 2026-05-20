/**
 * E2E Tests for Authentication Workflows
 * Trace IDs: STS-TC-E2E-001, STS-TC-E2E-007
 *
 * Uses Playwright for browser automation
 * Tests complete user workflows through UI
 */

import { test, expect, Page } from '@playwright/test';

/**
 * STS-TC-E2E-001: User Registration and Login Workflow
 */
test.describe('User Registration and Login Workflow', () => {
  test('should complete full registration and login workflow', async ({ page }) => {
    // Navigate to registration page
    await page.goto('/register');
    await expect(page).toHaveTitle(/Register/);

    // Fill registration form
    await page.fill('input[name="username"]', 'testuser');
    await page.fill('input[name="password"]', 'TestPassword123!');
    await page.click('button[type="submit"]');

    // Verify user is redirected to main application
    await expect(page).toHaveURL(/\/issues/);
    await expect(page.locator('text=Welcome, testuser')).toBeVisible();

    // Verify user is logged in (session created)
    const localStorage = await page.evaluate(() => window.localStorage);
    expect(localStorage).toHaveProperty('session_token');

    // Logout
    await page.click('button:has-text("Logout")');
    await expect(page).toHaveURL(/\/login/);

    // Navigate to login page
    await page.goto('/login');
    await expect(page).toHaveTitle(/Login/);

    // Fill login form
    await page.fill('input[name="username"]', 'testuser');
    await page.fill('input[name="password"]', 'TestPassword123!');
    await page.click('button[type="submit"]');

    // Verify user is redirected to main application
    await expect(page).toHaveURL(/\/issues/);
    await expect(page.locator('text=Welcome, testuser')).toBeVisible();
  });
});

/**
 * STS-TC-E2E-007: Session Persistence Across Pages
 */
test.describe('Session Persistence Across Pages', () => {
  test.beforeEach(async ({ page }) => {
    // Setup: Login user
    await page.goto('/login');
    await page.fill('input[name="username"]', 'testuser');
    await page.fill('input[name="password"]', 'TestPassword123!');
    await page.click('button[type="submit"]');
    await expect(page).toHaveURL(/\/issues/);
  });

  test('should persist session across page navigation', async ({ page }) => {
    // Verify user is authenticated
    await expect(page.locator('text=Welcome, testuser')).toBeVisible();

    // Navigate to issue list page
    await page.goto('/issues');
    await expect(page.locator('text=Welcome, testuser')).toBeVisible();

    // Navigate to create issue page
    await page.goto('/issues/create');
    await expect(page.locator('text=Welcome, testuser')).toBeVisible();
  });

  test('should persist session across browser refresh', async ({ page }) => {
    // Verify user is authenticated
    await expect(page.locator('text=Welcome, testuser')).toBeVisible();

    // Refresh browser page
    await page.reload();

    // Verify user remains authenticated after refresh
    await expect(page.locator('text=Welcome, testuser')).toBeVisible();
  });

  test('should clear session on logout', async ({ page }) => {
    // Logout
    await page.click('button:has-text("Logout")');
    await expect(page).toHaveURL(/\/login/);

    // Attempt to navigate to protected route
    await page.goto('/issues');

    // Verify redirect to login page
    await expect(page).toHaveURL(/\/login/);
  });
});

/**
 * Helper Functions
 */
async function login(page: Page, username: string, password: string) {
  await page.goto('/login');
  await page.fill('input[name="username"]', username);
  await page.fill('input[name="password"]', password);
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL(/\/issues/);
}

async function register(page: Page, username: string, password: string) {
  await page.goto('/register');
  await page.fill('input[name="username"]', username);
  await page.fill('input[name="password"]', password);
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL(/\/issues/);
}
