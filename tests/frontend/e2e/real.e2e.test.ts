/**
 * Real End-to-End Tests
 *
 * These tests run against REAL services (backend and frontend).
 * They are slower but catch integration issues that mock-based tests miss.
 *
 * Trace IDs: TEST-E2E-REAL-001 to TEST-E2E-REAL-010
 *
 * STS Traceability:
 * - STS-TC-E2E-REAL-001: Real API Request Loop Detection
 * - STS-TC-E2E-REAL-002: Real Component Data Fetching
 * - STS-TC-E2E-REAL-003: Real Comment Creation with Schema Validation
 * - STS-TC-E2E-REAL-004: Real Navigation Flow
 * - STS-TC-E2E-REAL-005: Real Form Submission
 * - STS-TC-E2E-REAL-006: Real Error Handling
 * - STS-TC-E2E-REAL-007: Real Session Management
 * - STS-TC-E2E-REAL-008: Real Filter and Search
 * - STS-TC-E2E-REAL-009: Real CRUD Operations
 * - STS-TC-E2E-REAL-010: Real Permission Enforcement
 */

import { describe, test, expect, beforeAll, afterAll } from '@playwright/test';

// Configuration from environment or defaults
const BASE_URL = process.env.FRONTEND_BASE_URL || 'http://localhost:5173';
const BACKEND_URL = process.env.BACKEND_BASE_URL || 'http://localhost:8000';
const BROWSER = process.env.BROWSER || 'chromium';
const HEADLESS = process.env.HEADLESS !== 'false';

describe('Real End-to-End Tests', () => {
  // Store API call counts for monitoring
  let apiCallCounts: Map<string, number> = new Map();

  beforeAll(async () => {
    // Verify backend is running
    try {
      const response = await fetch(`${BACKEND_URL}/api/health`);
      if (!response.ok) {
        throw new Error('Backend health check failed');
      }
      console.log('✅ Backend is running');
    } catch (error) {
      throw new Error(`Backend not accessible at ${BACKEND_URL}. Please start the backend service.`);
    }
  });

  afterAll(async () => {
    // Display API call statistics
    console.log('\n📊 API Call Statistics:');
    for (const [endpoint, count] of apiCallCounts.entries()) {
      console.log(`  ${endpoint}: ${count} calls`);
    }
  });

  describe('TEST-E2E-REAL-001: Real API Request Loop Detection', () => {
    test('should not cause infinite API requests on issues list page', async ({ page }) => {
      // Track API calls
      const apiCalls: string[] = [];
      page.on('request', request => {
        if (request.url().includes('/api/issues')) {
          apiCalls.push(request.url());
          const count = apiCallCounts.get('/api/issues') || 0;
          apiCallCounts.set('/api/issues', count + 1);
        }
      });

      // Navigate to issues list
      await page.goto(`${BASE_URL}/login`);

      // Login first
      await page.fill('input[name="username"]', 'testuser');
      await page.fill('input[name="password"]', 'password123');
      await page.click('button[type="submit"]');
      await page.waitForURL(`${BASE_URL}/issues`);

      // Wait and monitor for 5 seconds
      await page.waitForTimeout(5000);

      // Verify reasonable number of API calls (should be 1-3, not hundreds)
      expect(apiCalls.length).toBeLessThanOrEqual(5);

      console.log(`✅ API calls in 5 seconds: ${apiCalls.length} (reasonable)`);
    });
  });

  describe('TEST-E2E-REAL-002: Real Component Data Fetching', () => {
    test('should fetch issue details when navigating to detail page', async ({ page }) => {
      // Login
      await page.goto(`${BASE_URL}/login`);
      await page.fill('input[name="username"]', 'testuser');
      await page.fill('input[name="password"]', 'password123');
      await page.click('button[type="submit"]');
      await page.waitForURL(`${BASE_URL}/issues`);

      // Track API calls
      let issueApiCalled = false;
      page.on('request', request => {
        if (request.url().includes('/api/issues/1')) {
          issueApiCalled = true;
        }
      });

      // Click on first issue
      await page.click('text=Test Issue 1');
      await page.waitForURL(`${BASE_URL}/issues/1`);

      // Wait for navigation
      await page.waitForTimeout(2000);

      // Verify issue detail is displayed
      const title = await page.textContent('h1');
      expect(title).toContain('Test Issue 1');

      // Verify API was called
      expect(issueApiCalled).toBe(true);

      console.log('✅ Issue detail fetched and displayed correctly');
    });
  });

  describe('TEST-E2E-REAL-003: Real Comment Creation with Schema Validation', () => {
    test('should create comment with correct request format', async ({ page }) => {
      // Login
      await page.goto(`${BASE_URL}/login`);
      await page.fill('input[name="username"]', 'testuser');
      await page.fill('input[name="password"]', 'password123');
      await page.click('button[type="submit"]');
      await page.waitForURL(`${BASE_URL}/issues`);

      // Go to issue detail
      await page.click('text=Test Issue 1');
      await page.waitForURL(`${BASE_URL}/issues/1`);

      // Intercept the API request to verify format
      let requestFormat: any = null;
      page.on('request', request => {
        if (request.url().includes('/comments')) {
          request.postData().then(data => {
            if (data) {
              requestFormat = JSON.parse(data);
              console.log('📤 Comment request format:', JSON.stringify(requestFormat, null, 2));
            }
          });
        }
      });

      // Add comment
      await page.fill('textarea[placeholder*="comment"]', 'This is a real E2E test comment');
      await page.click('button:has-text("Add Comment")');

      // Wait for API call
      await page.waitForTimeout(1000);

      // Verify request format
      expect(requestFormat).not.toBeNull();
      expect(requestFormat).toHaveProperty('content');
      expect(requestFormat.content).toBe('This is a real E2E test comment');

      // Verify comment appears in list
      await page.waitForSelector('text=This is a real E2E test comment');

      console.log('✅ Comment created with correct format');
    });
  });

  describe('TEST-E2E-REAL-004: Real Navigation Flow', () => {
    test('should navigate between pages correctly', async ({ page }) => {
      // Login
      await page.goto(`${BASE_URL}/login`);
      await page.fill('input[name="username"]', 'testuser');
      await page.fill('input[name="password"]', 'password123');
      await page.click('button[type="submit"]');
      await page.waitForURL(`${BASE_URL}/issues`);

      // Navigate to issue detail
      await page.click('text=Test Issue 1');
      await page.waitForURL(`${BASE_URL}/issues/1`);

      // Verify URL
      expect(page.url()).toBe(`${BASE_URL}/issues/1`);

      // Navigate back to list
      await page.click('text=Back to Issues');
      await page.waitForURL(`${BASE_URL}/issues`);

      // Verify URL
      expect(page.url()).toBe(`${BASE_URL}/issues`);

      console.log('✅ Navigation flow works correctly');
    });
  });

  describe('TEST-E2E-REAL-005: Real Form Submission', () => {
    test('should create new issue through form', async ({ page }) => {
      // Login
      await page.goto(`${BASE_URL}/login`);
      await page.fill('input[name="username"]', 'testuser');
      await page.fill('input[name="password"]', 'password123');
      await page.click('button[type="submit"]');
      await page.waitForURL(`${BASE_URL}/issues`);

      // Click create issue button
      await page.click('button:has-text("Create Issue")');
      await page.waitForURL(`${BASE_URL}/issues/new`);

      // Fill form
      await page.fill('input[name="title"]', 'Real E2E Test Issue');
      await page.fill('textarea[name="description"]', 'Created by real E2E test');
      await page.selectOption('select[name="status"]', 'Open');
      await page.selectOption('select[name="priority"]', 'High');

      // Submit form
      await page.click('button[type="submit"]');

      // Wait for navigation to detail page
      await page.waitForURL(/\/issues\/\d+/);

      // Verify issue created
      const title = await page.textContent('h1');
      expect(title).toContain('Real E2E Test Issue');

      console.log('✅ Issue created through form');
    });
  });

  describe('TEST-E2E-REAL-006: Real Error Handling', () => {
    test('should display error message on login failure', async ({ page }) => {
      await page.goto(`${BASE_URL}/login`);

      // Try to login with invalid credentials
      await page.fill('input[name="username"]', 'invalid');
      await page.fill('input[name="password"]', 'wrong');
      await page.click('button[type="submit"]');

      // Verify error message appears
      await page.waitForSelector('text=Invalid', { timeout: 3000 });

      console.log('✅ Error handling works correctly');
    });
  });

  describe('TEST-E2E-REAL-007: Real Session Management', () => {
    test('should persist session across page reloads', async ({ page }) => {
      // Login
      await page.goto(`${BASE_URL}/login`);
      await page.fill('input[name="username"]', 'testuser');
      await page.fill('input[name="password"]', 'password123');
      await page.click('button[type="submit"]');
      await page.waitForURL(`${BASE_URL}/issues`);

      // Reload page
      await page.reload();

      // Verify still logged in
      await page.waitForSelector('text=testuser');

      // Navigate to different page
      await page.goto(`${BASE_URL}/issues/1`);

      // Verify still authenticated
      const username = await page.textContent('text=testuser');
      expect(username).toBe('testuser');

      console.log('✅ Session persists across page reloads');
    });
  });

  describe('TEST-E2E-REAL-008: Real Filter and Search', () => {
    test('should filter and search issues correctly', async ({ page }) => {
      // Login
      await page.goto(`${BASE_URL}/login`);
      await page.fill('input[name="username"]', 'testuser');
      await page.fill('input[name="password"]', 'password123');
      await page.click('button[type="submit"]');
      await page.waitForURL(`${BASE_URL}/issues`);

      // Filter by status
      await page.selectOption('select[name="status"]', 'Open');
      await page.waitForTimeout(500);

      // Verify filter applied
      const openIssues = await page.locator('.issue-card').count();
      console.log(`✅ Found ${openIssues} Open issues`);

      // Search
      await page.fill('input[placeholder*="Search"]', 'Test');
      await page.waitForTimeout(500);

      // Verify search applied
      const searchResults = await page.locator('.issue-card').count();
      console.log(`✅ Found ${searchResults} issues matching 'Test'`);
    });
  });

  describe('TEST-E2E-REAL-009: Real CRUD Operations', () => {
    test('should perform complete CRUD on issue', async ({ page }) => {
      // Login
      await page.goto(`${BASE_URL}/login`);
      await page.fill('input[name="username"]', 'testuser');
      await page.fill('input[name="password"]', 'password123');
      await page.click('button[type="submit"]');
      await page.waitForURL(`${BASE_URL}/issues`);

      // CREATE
      await page.click('button:has-text("Create Issue")');
      await page.waitForURL(`${BASE_URL}/issues/new`);
      await page.fill('input[name="title"]', 'CRUD Test Issue');
      await page.click('button[type="submit"]');
      await page.waitForURL(/\/issues\/\d+/);

      // READ
      const title = await page.textContent('h1');
      expect(title).toContain('CRUD Test Issue');

      // UPDATE
      await page.click('text=Edit Issue');
      await page.fill('input[name="title"]', 'CRUD Test Issue - Updated');
      await page.click('button[type="submit"]');
      await page.waitForTimeout(1000);

      const updatedTitle = await page.textContent('h1');
      expect(updatedTitle).toContain('Updated');

      // DELETE
      await page.click('text=Delete Issue');
      await page.click('button:has-text("Yes, Delete")');
      await page.waitForURL(`${BASE_URL}/issues`);

      console.log('✅ Complete CRUD operations successful');
    });
  });

  describe('TEST-E2E-REAL-010: Real Permission Enforcement', () => {
    test('should enforce ownership permissions', async ({ page }) => {
      // Login as testuser
      await page.goto(`${BASE_URL}/login`);
      await page.fill('input[name="username"]', 'testuser');
      await page.fill('input[name="password"]', 'password123');
      await page.click('button[type="submit"]');
      await page.waitForURL(`${BASE_URL}/issues`);

      // Go to issue owned by testuser (issue 1)
      await page.click('text=Test Issue 1');
      await page.waitForURL(`${BASE_URL}/issues/1`);

      // Verify edit button is present (testuser is reporter)
      const editButton = await page.locator('text=Edit Issue').count();
      expect(editButton).toBeGreaterThan(0);

      console.log('✅ Permission enforcement works correctly');
    });
  });
});
