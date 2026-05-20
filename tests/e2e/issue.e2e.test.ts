/**
 * E2E Tests for Issue Management Workflows
 * Trace IDs: STS-TC-E2E-002, STS-TC-E2E-003, STS-TC-E2E-004, STS-TC-E2E-005, STS-TC-E2E-008
 *
 * Uses Playwright for browser automation
 * Tests complete issue management workflows
 */

import { test, expect } from '@playwright/test';

/**
 * Helper Functions
 */
async function login(page: any) {
  await page.goto('/login');
  await page.fill('input[name="username"]', 'testuser');
  await page.fill('input[name="password"]', 'TestPassword123!');
  await page.click('button[type="submit"]');
  await page.waitForURL(/\/issues/);
}

/**
 * STS-TC-E2E-002: Create Issue Workflow
 */
test.describe('Create Issue Workflow', () => {
  test('should complete issue creation from login to persistence', async ({ page }) => {
    // Login
    await login(page);

    // Navigate to create issue page
    await page.click('a:has-text("Create Issue")');
    await expect(page).toHaveURL(/\/issues\/create/);

    // Fill issue form
    await page.fill('input[name="title"]', 'Test Issue Title');
    await page.fill('textarea[name="description"]', 'This is a test issue description');
    await page.selectOption('select[name="status"]', 'Open');
    await page.selectOption('select[name="priority"]', 'Medium');

    // Submit form
    await page.click('button[type="submit"]');

    // Verify redirect to issue detail page
    await expect(page).toHaveURL(/\/issues\/\d+/);

    // Verify issue details are displayed correctly
    await expect(page.locator('h1:has-text("Test Issue Title")')).toBeVisible();
    await expect(page.locator('text=This is a test issue description')).toBeVisible();
    await expect(page.locator('text=Open')).toBeVisible();
    await expect(page.locator('text=Medium')).toBeVisible();

    // Navigate back to issue list
    await page.click('a:has-text("Back to Issues")');

    // Verify new issue appears in list
    await expect(page.locator('text=Test Issue Title')).toBeVisible();
  });
});

/**
 * STS-TC-E2E-003: Edit Issue Workflow
 */
test.describe('Edit Issue Workflow', () => {
  test('should complete issue edit workflow', async ({ page }) => {
    // Setup: Create an issue
    await login(page);
    await page.click('a:has-text("Create Issue")');
    await page.fill('input[name="title"]', 'Original Title');
    await page.fill('textarea[name="description"]', 'Original description');
    await page.click('button[type="submit"]');

    // Click edit button
    await page.click('button:has-text("Edit")');

    // Verify edit form is pre-populated
    await expect(page.locator('input[name="title"]')).toHaveValue('Original Title');
    await expect(page.locator('textarea[name="description"]')).toHaveValue('Original description');

    // Modify issue title and status
    await page.fill('input[name="title"]', 'Updated Title');
    await page.selectOption('select[name="status"]', 'In Progress');

    // Submit edit form
    await page.click('button[type="submit"]');

    // Verify redirect to issue detail page
    await expect(page).toHaveURL(/\/issues\/\d+/);

    // Verify issue details are updated correctly
    await expect(page.locator('h1:has-text("Updated Title")')).toBeVisible();
    await expect(page.locator('text=In Progress')).toBeVisible();
  });
});

/**
 * STS-TC-E2E-004: Delete Issue Workflow
 */
test.describe('Delete Issue Workflow', () => {
  test('should complete issue deletion with confirmation', async ({ page }) => {
    // Setup: Create an issue with comments
    await login(page);
    await page.click('a:has-text("Create Issue")');
    await page.fill('input[name="title"]', 'Issue to Delete');
    await page.click('button[type="submit"]');

    // Add a comment
    await page.fill('textarea[name="comment"]', 'This comment will be deleted');
    await page.click('button:has-text("Add Comment")');
    await expect(page.locator('text=This comment will be deleted')).toBeVisible();

    // Click delete button
    await page.click('button:has-text("Delete")');

    // Verify confirmation dialog is displayed
    await expect(page.locator('text=Are you sure you want to delete this issue?')).toBeVisible();

    // Confirm deletion
    await page.click('button:has-text("Confirm")');

    // Verify redirect to issue list page
    await expect(page).toHaveURL(/\/issues/);

    // Verify deleted issue no longer appears in list
    await expect(page.locator('text=Issue to Delete')).not.toBeVisible();
  });
});

/**
 * STS-TC-E2E-005: Filter and Search Issues Workflow
 */
test.describe('Filter and Search Issues Workflow', () => {
  test.beforeEach(async ({ page }) => {
    // Setup: Create multiple issues
    await login(page);

    const issues = [
      { title: 'Bug in login', status: 'Open' },
      { title: 'Feature request', status: 'In Progress' },
      { title: 'Bug in API', status: 'Open' },
      { title: 'Documentation update', status: 'Done' }
    ];

    for (const issue of issues) {
      await page.click('a:has-text("Create Issue")');
      await page.fill('input[name="title"]', issue.title);
      await page.selectOption('select[name="status"]', issue.status);
      await page.click('button[type="submit"]');
      await page.click('a:has-text("Back to Issues")');
    }
  });

  test('should filter issues by status', async ({ page }) => {
    // Verify all issues are displayed
    await expect(page.locator('.issue-card')).toHaveCount(4);

    // Select status filter "Open"
    await page.selectOption('select[name="status"]', 'Open');

    // Verify only "Open" issues are displayed
    await expect(page.locator('.issue-card')).toHaveCount(2);
    await expect(page.locator('text=Bug in login')).toBeVisible();
    await expect(page.locator('text=Bug in API')).toBeVisible();

    // Select status filter "In Progress"
    await page.selectOption('select[name="status"]', 'In Progress');

    // Verify only "In Progress" issues are displayed
    await expect(page.locator('.issue-card')).toHaveCount(1);
    await expect(page.locator('text=Feature request')).toBeVisible();
  });

  test('should search issues by title', async ({ page }) => {
    // Verify all issues are displayed
    await expect(page.locator('.issue-card')).toHaveCount(4);

    // Enter search term
    await page.fill('input[name="search"]', 'bug');

    // Verify only issues with "bug" in title are displayed
    await expect(page.locator('.issue-card')).toHaveCount(2);
    await expect(page.locator('text=Bug in login')).toBeVisible();
    await expect(page.locator('text=Bug in API')).toBeVisible();
  });

  test('should combine status and search filters', async ({ page }) => {
    // Combine filters
    await page.selectOption('select[name="status"]', 'Open');
    await page.fill('input[name="search"]', 'bug');

    // Verify issues matching both criteria are displayed
    await expect(page.locator('.issue-card')).toHaveCount(2);
    await expect(page.locator('text=Bug in login')).toBeVisible();
    await expect(page.locator('text=Bug in API')).toBeVisible();
  });
});

/**
 * STS-TC-E2E-008: Complete Issue Lifecycle Workflow
 */
test.describe('Complete Issue Lifecycle Workflow', () => {
  test('should complete full issue lifecycle from creation to completion', async ({ page }) => {
    // Login
    await login(page);

    // Create new issue with status "Open"
    await page.click('a:has-text("Create Issue")');
    await page.fill('input[name="title"]', 'Lifecycle Test Issue');
    await page.selectOption('select[name="status"]', 'Open');
    await page.click('button[type="submit"]');

    // Navigate to issue detail page
    await expect(page.locator('h1:has-text("Lifecycle Test Issue")')).toBeVisible();

    // Edit issue and change status to "In Progress"
    await page.click('button:has-text("Edit")');
    await page.selectOption('select[name="status"]', 'In Progress');
    await page.click('button[type="submit"]');

    // Add comment
    await page.fill('textarea[name="comment"]', 'Started working on this');
    await page.click('button:has-text("Add Comment")');
    await expect(page.locator('text=Started working on this')).toBeVisible();

    // Verify status changed to "In Progress"
    await expect(page.locator('text=In Progress')).toBeVisible();

    // Navigate to issue list
    await page.click('a:has-text("Back to Issues")');
    await expect(page.locator('text=In Progress')).toBeVisible();

    // Navigate back to issue detail
    await page.click('a:has-text("Lifecycle Test Issue")');

    // Edit issue and change status to "Done"
    await page.click('button:has-text("Edit")');
    await page.selectOption('select[name="status"]', 'Done');
    await page.click('button[type="submit"]');

    // Add completion comment
    await page.fill('textarea[name="comment"]', 'Issue completed');
    await page.click('button:has-text("Add Comment")');

    // Verify status shows "Done"
    await expect(page.locator('text=Done')).toBeVisible();

    // Verify both comments are displayed
    await expect(page.locator('text=Started working on this')).toBeVisible();
    await expect(page.locator('text=Issue completed')).toBeVisible();
  });
});
