# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: real.e2e.test.ts >> Real End-to-End Tests >> TEST-E2E-REAL-010: Real Permission Enforcement >> should enforce ownership permissions
- Location: e2e\real.e2e.test.ts:337:5

# Error details

```
Error: expect(received).toBeGreaterThan(expected)

Expected: > 0
Received:   0
```

# Test source

```ts
  251 |       await page.click('button[type="submit"]');
  252 |       await page.waitForURL(`${BASE_URL}/issues`);
  253 | 
  254 |       // Reload page
  255 |       await page.reload();
  256 | 
  257 |       // Verify still logged in
  258 |       await page.waitForSelector('text=testuser');
  259 | 
  260 |       // Navigate to different page
  261 |       await page.goto(`${BASE_URL}/issues/1`);
  262 | 
  263 |       // Verify still authenticated
  264 |       const username = await page.textContent('text=testuser');
  265 |       expect(username).toBe('testuser');
  266 | 
  267 |       console.log('✅ Session persists across page reloads');
  268 |     });
  269 |   });
  270 | 
  271 |   test.describe('TEST-E2E-REAL-008: Real Filter and Search', () => {
  272 |     test('should filter and search issues correctly', async ({ page }) => {
  273 |       // Login
  274 |       await page.goto(`${BASE_URL}/login`);
  275 |       await page.fill('#login-username', 'testuser');
  276 |       await page.fill('#login-password', 'password123');
  277 |       await page.click('button[type="submit"]');
  278 |       await page.waitForURL(`${BASE_URL}/issues`);
  279 | 
  280 |       // Filter by status
  281 |       await page.selectOption('select[name="status"]', 'Open');
  282 |       await page.waitForTimeout(500);
  283 | 
  284 |       // Verify filter applied
  285 |       const openIssues = await page.locator('.issue-card').count();
  286 |       console.log(`✅ Found ${openIssues} Open issues`);
  287 | 
  288 |       // Search
  289 |       await page.fill('input[placeholder*="Search"]', 'Test');
  290 |       await page.waitForTimeout(500);
  291 | 
  292 |       // Verify search applied
  293 |       const searchResults = await page.locator('.issue-card').count();
  294 |       console.log(`✅ Found ${searchResults} issues matching 'Test'`);
  295 |     });
  296 |   });
  297 | 
  298 |   test.describe('TEST-E2E-REAL-009: Real CRUD Operations', () => {
  299 |     test('should perform complete CRUD on issue', async ({ page }) => {
  300 |       // Login
  301 |       await page.goto(`${BASE_URL}/login`);
  302 |       await page.fill('#login-username', 'testuser');
  303 |       await page.fill('#login-password', 'password123');
  304 |       await page.click('button[type="submit"]');
  305 |       await page.waitForURL(`${BASE_URL}/issues`);
  306 | 
  307 |       // CREATE
  308 |       await page.click('button:has-text("Create Issue")');
  309 |       await page.waitForURL(`${BASE_URL}/issues/new`);
  310 |       await page.fill('input[name="title"]', 'CRUD Test Issue');
  311 |       await page.click('button[type="submit"]');
  312 |       await page.waitForURL(/\/issues\/\d+/);
  313 | 
  314 |       // READ
  315 |       const title = await page.textContent('h1');
  316 |       expect(title).toContain('CRUD Test Issue');
  317 | 
  318 |       // UPDATE
  319 |       await page.click('text=Edit Issue');
  320 |       await page.fill('input[name="title"]', 'CRUD Test Issue - Updated');
  321 |       await page.click('button[type="submit"]');
  322 |       await page.waitForTimeout(1000);
  323 | 
  324 |       const updatedTitle = await page.textContent('h1');
  325 |       expect(updatedTitle).toContain('Updated');
  326 | 
  327 |       // DELETE
  328 |       await page.click('text=Delete Issue');
  329 |       await page.click('button:has-text("Yes, Delete")');
  330 |       await page.waitForURL(`${BASE_URL}/issues`);
  331 | 
  332 |       console.log('✅ Complete CRUD operations successful');
  333 |     });
  334 |   });
  335 | 
  336 |   test.describe('TEST-E2E-REAL-010: Real Permission Enforcement', () => {
  337 |     test('should enforce ownership permissions', async ({ page }) => {
  338 |       // Login as testuser
  339 |       await page.goto(`${BASE_URL}/login`);
  340 |       await page.fill('#login-username', 'testuser');
  341 |       await page.fill('#login-password', 'password123');
  342 |       await page.click('button[type="submit"]');
  343 |       await page.waitForURL(`${BASE_URL}/issues`);
  344 | 
  345 |       // Go to issue owned by testuser (issue 1)
  346 |       await page.click('text=Test Issue 1');
  347 |       await page.waitForURL(`${BASE_URL}/issues/1`);
  348 | 
  349 |       // Verify edit button is present (testuser is reporter)
  350 |       const editButton = await page.locator('text=Edit Issue').count();
> 351 |       expect(editButton).toBeGreaterThan(0);
      |                          ^ Error: expect(received).toBeGreaterThan(expected)
  352 | 
  353 |       console.log('✅ Permission enforcement works correctly');
  354 |     });
  355 |   });
  356 | });
  357 | 
```