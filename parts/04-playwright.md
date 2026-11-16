# Part 4 – Playwright with TypeScript (Weeks 5–7)

Practise on safe public sites: **saucedemo.com** (shop UI, users `standard_user` / `locked_out_user`, password `secret_sauce`), **the-internet.herokuapp.com** (frames, alerts, uploads), **restful-booker.herokuapp.com** (API).

## 4.1 What Playwright is and why companies use it

Playwright is a Microsoft framework that drives real browsers (Chromium, Firefox, WebKit/Safari) and also makes HTTP API calls, all from one test runner.

| Feature | What it gives you |
|---|---|
| Auto-waiting | Waits for elements to be ready before acting; no `sleep` |
| Web-first assertions | `expect` retries until it passes or times out |
| Browser contexts | Each test gets a fresh, isolated browser profile (fast, no leaking cookies) |
| Multiple browsers | Chromium, Firefox, WebKit with one API |
| API testing | Built-in `request` client |
| Tooling | Codegen, UI mode, trace viewer, HTML report |
| Parallel by default | Tests run in parallel workers |

## 4.2 Installation and project structure

```bash
mkdir pw-practice && cd pw-practice
npm init playwright@latest
# choose: TypeScript, tests folder "tests", add GitHub Actions workflow: yes, install browsers: yes
npx playwright test            # run all tests
npx playwright show-report     # open the HTML report
```

```text
pw-practice/
  tests/                 your *.spec.ts test files
  playwright.config.ts   configuration (browsers, base URL, retries, reporter)
  package.json           dependencies and scripts
  .github/workflows/     CI workflow
  playwright-report/     HTML report (generated)
  test-results/          traces, screenshots, videos of failures (generated)
```

## 4.3 Useful commands

| Command | What it does |
|---|---|
| `npx playwright test` | Run all tests (headless) |
| `npx playwright test tests/login.spec.ts` | Run one file |
| `npx playwright test -g "locked out"` | Run tests whose title matches |
| `npx playwright test --headed` | See the browser |
| `npx playwright test --project=chromium` | Only one browser project |
| `npx playwright test --ui` | UI mode: watch, time-travel, pick locators |
| `npx playwright test --debug` | Step through with the inspector |
| `npx playwright test --grep @smoke` | Run tagged tests |
| `npx playwright test --repeat-each=5` | Find flaky tests |
| `npx playwright test --workers=1` | Run one at a time |
| `npx playwright codegen https://www.saucedemo.com` | Record actions into code (to learn locators) |
| `npx playwright show-trace trace.zip` | Open a trace |
| `npx playwright install` | Install/update browsers |

## 4.4 Your first test, line by line

```typescript
import { test, expect } from '@playwright/test';      // test runner + assertions

test('standard user can log in', async ({ page }) => {   // "page" is a fixture: a fresh tab
  await page.goto('https://www.saucedemo.com/');        // open URL, wait for load
  await page.getByPlaceholder('Username').fill('standard_user');
  await page.getByPlaceholder('Password').fill('secret_sauce');
  await page.getByRole('button', { name: 'Login' }).click();
  await expect(page).toHaveURL(/inventory/);            // retries until URL matches
  await expect(page.locator('.inventory_item')).toHaveCount(6);
});
```

- `async ({ page })` – the test receives fixtures as an object; `page` is created fresh for every test.
- Every action returns a Promise, so every line has `await`.

## 4.5 Locators (how to find elements)

A **locator** describes how to find an element. It is evaluated each time you use it, so it never goes stale.

| Locator | Example | When |
|---|---|---|
| `getByRole` | `page.getByRole('button', { name: 'Login' })` | **First choice**: how users/screen readers see it |
| `getByLabel` | `page.getByLabel('Email')` | Form fields with labels |
| `getByPlaceholder` | `page.getByPlaceholder('Username')` | Inputs with placeholder |
| `getByText` | `page.getByText('Products')` | Visible text (non-interactive) |
| `getByAltText` | `page.getByAltText('logo')` | Images |
| `getByTitle` | `page.getByTitle('Close')` | Title attribute |
| `getByTestId` | `page.getByTestId('login-button')` | `data-testid` attributes added for tests |
| CSS | `page.locator('#user-name')`, `.class`, `[name="q"]` | When nothing above fits |
| XPath | `page.locator('//button[text()="Login"]')` | Last resort |

```typescript
// chaining and filtering
const item = page.locator('.inventory_item').filter({ hasText: 'Backpack' });
await item.getByRole('button', { name: 'Add to cart' }).click();

page.locator('.inventory_item').first();
page.locator('.inventory_item').last();
page.locator('.inventory_item').nth(2);           // 0-based
page.getByRole('listitem').filter({ has: page.getByText('Sale') });

// change data-testid attribute name in config: use: { testIdAttribute: 'data-test' }
```

**Common roles:** button, link, textbox, checkbox, radio, combobox, heading, listitem, row, cell, dialog, tab.

## 4.6 Actions

```typescript
await page.goto('/login');
await locator.click();
await locator.dblclick();
await locator.click({ button: 'right' });
await locator.fill('text');                  // clears then types
await locator.pressSequentially('abc', { delay: 100 });  // types key by key
await locator.press('Enter');
await locator.clear();
await locator.check();                       // checkbox / radio
await locator.uncheck();
await locator.selectOption('lohi');          // <select> by value
await locator.selectOption({ label: 'Price (low to high)' });
await locator.hover();
await locator.focus();
await locator.setInputFiles('data/photo.png');   // file upload
await locator.dragTo(page.locator('#target'));
await locator.scrollIntoViewIfNeeded();
await page.keyboard.press('Control+A');
await page.mouse.click(100, 200);

// reading values
const text = await locator.textContent();
const inner = await locator.innerText();
const all = await page.locator('.inventory_item_name').allTextContents();
const value = await page.getByLabel('Email').inputValue();
const href = await page.getByRole('link').first().getAttribute('href');
const visible = await locator.isVisible();
const count = await page.locator('.inventory_item').count();
```

## 4.7 Auto-waiting and assertions

**Auto-waiting:** before `click()`, Playwright waits until the element is attached, visible, stable (not animating), enabled and not covered. You almost never need manual waits.

**Web-first assertions** retry until true (default 5 s):

```typescript
await expect(page).toHaveURL(/inventory/);
await expect(page).toHaveTitle('Swag Labs');
await expect(locator).toBeVisible();
await expect(locator).toBeHidden();
await expect(locator).toBeEnabled();
await expect(locator).toBeDisabled();
await expect(locator).toBeChecked();
await expect(locator).toHaveText('Products');           // exact (or regex)
await expect(locator).toContainText('required');
await expect(locator).toHaveValue('standard_user');
await expect(locator).toHaveAttribute('href', /cart/);
await expect(locator).toHaveClass(/error/);
await expect(locator).toHaveCount(6);
await expect(locator).toHaveCSS('color', 'rgb(226, 35, 26)');
await expect(locator).not.toBeVisible();                 // negate any assertion

// soft assertion: records failure but continues the test
await expect.soft(locator).toHaveText('Products');

// generic (non-retrying) assertions on plain values
expect(prices).toEqual([...prices].sort((a, b) => a - b));
expect(total).toBeCloseTo(53.97, 2);
expect(list).toContain('Backpack');
expect(obj).toMatchObject({ status: 'ok' });
expect(n).toBeGreaterThan(0);

// custom timeout and message
await expect(locator, 'cart badge should show 2').toHaveText('2', { timeout: 10_000 });
```

**Avoid:** `await page.waitForTimeout(3000)` – it makes tests slow and still flaky. Wait for a condition instead: an assertion, `page.waitForURL()`, or `page.waitForResponse()`.

## 4.8 Test structure: describe, hooks, annotations

```typescript
import { test, expect } from '@playwright/test';

test.describe('Login', () => {
  test.beforeAll(async () => { /* once before all tests in this file/group */ });
  test.beforeEach(async ({ page }) => { await page.goto('https://www.saucedemo.com/'); });
  test.afterEach(async ({ page }, testInfo) => {
    if (testInfo.status !== testInfo.expectedStatus) console.log(`failed: ${testInfo.title}`);
  });

  test('valid user @smoke', async ({ page }) => { /* ... */ });
  test.skip('not ready yet', async () => {});
  test.fixme('known broken', async () => {});
  test('known product bug', async ({ page }) => {
    test.fail(true, 'BUG-12: badge does not reset');   // passes while the bug exists
  });
  test.only('focus on this one', async () => {});      // never commit test.only!
});

// tags (newer syntax)
test('checkout', { tag: ['@regression', '@payments'] }, async ({ page }) => {});
```

## 4.9 Sample program – login tests with data-driven cases

```typescript
import { test, expect } from '@playwright/test';

const invalidLogins = [
  { name: 'empty form',     user: '',              pass: '',             error: 'Username is required' },
  { name: 'no password',    user: 'standard_user', pass: '',             error: 'Password is required' },
  { name: 'wrong password', user: 'standard_user', pass: 'wrong',        error: 'do not match' },
  { name: 'locked out',     user: 'locked_out_user', pass: 'secret_sauce', error: 'locked out' },
];

test.describe('Login validation', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('https://www.saucedemo.com/');
  });

  for (const c of invalidLogins) {
    test(`rejects ${c.name}`, async ({ page }) => {
      await page.getByPlaceholder('Username').fill(c.user);
      await page.getByPlaceholder('Password').fill(c.pass);
      await page.getByRole('button', { name: 'Login' }).click();
      await expect(page.locator('[data-test="error"]')).toContainText(c.error);
    });
  }
});
```

## 4.10 Page Object Model (POM)

**Why:** locators live in one place; tests read like steps; a UI change means one fix, not fifty.

```typescript
// pages/LoginPage.ts
import { type Page, type Locator, expect } from '@playwright/test';

export class LoginPage {
  readonly username: Locator;
  readonly password: Locator;
  readonly loginButton: Locator;
  readonly error: Locator;

  constructor(private readonly page: Page) {
    this.username = page.getByPlaceholder('Username');
    this.password = page.getByPlaceholder('Password');
    this.loginButton = page.getByRole('button', { name: 'Login' });
    this.error = page.locator('[data-test="error"]');
  }

  async goto() {
    await this.page.goto('/');
  }

  async login(user: string, pass: string) {
    await this.username.fill(user);
    await this.password.fill(pass);
    await this.loginButton.click();
  }

  async expectError(text: string) {
    await expect(this.error).toContainText(text);
  }
}
```

```typescript
// pages/InventoryPage.ts
import { type Page, type Locator, expect } from '@playwright/test';

export class InventoryPage {
  readonly items: Locator;
  readonly cartBadge: Locator;
  readonly sort: Locator;

  constructor(private readonly page: Page) {
    this.items = page.locator('.inventory_item');
    this.cartBadge = page.locator('.shopping_cart_badge');
    this.sort = page.locator('[data-test="product-sort-container"]');
  }

  async addToCart(productName: string) {
    await this.items.filter({ hasText: productName })
      .getByRole('button', { name: 'Add to cart' }).click();
  }

  async prices(): Promise<number[]> {
    const texts = await this.page.locator('.inventory_item_price').allTextContents();
    return texts.map(t => Number(t.replace('$', '')));
  }

  async sortBy(value: 'az' | 'za' | 'lohi' | 'hilo') {
    await this.sort.selectOption(value);
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/inventory/);
  }
}
```

```typescript
// tests/inventory.spec.ts
import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
import { InventoryPage } from '../pages/InventoryPage';

test('prices sort low to high', async ({ page }) => {
  const login = new LoginPage(page);
  const inventory = new InventoryPage(page);
  await login.goto();
  await login.login('standard_user', 'secret_sauce');
  await inventory.sortBy('lohi');
  const prices = await inventory.prices();
  expect(prices).toEqual([...prices].sort((a, b) => a - b));
});
```

## 4.11 Custom fixtures (cleaner tests)

A fixture is set-up that a test receives as a parameter. Playwright builds it before the test and tears it down after.

```typescript
// fixtures/test.ts
import { test as base } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
import { InventoryPage } from '../pages/InventoryPage';

type Pages = { loginPage: LoginPage; inventoryPage: InventoryPage; loggedIn: void };

export const test = base.extend<Pages>({
  loginPage: async ({ page }, use) => {
    await use(new LoginPage(page));          // value given to the test
  },
  inventoryPage: async ({ page }, use) => {
    await use(new InventoryPage(page));
  },
  loggedIn: async ({ loginPage }, use) => {  // set-up before, clean-up after use()
    await loginPage.goto();
    await loginPage.login('standard_user', 'secret_sauce');
    await use();
  },
});
export { expect } from '@playwright/test';
```

```typescript
// tests/cart.spec.ts
import { test, expect } from '../fixtures/test';

test('badge counts items', async ({ loggedIn, inventoryPage }) => {
  await inventoryPage.addToCart('Sauce Labs Backpack');
  await inventoryPage.addToCart('Sauce Labs Bike Light');
  await expect(inventoryPage.cartBadge).toHaveText('2');
});
```

Built-in fixtures: `page`, `context`, `browser`, `browserName`, `request`.

## 4.12 Configuration – playwright.config.ts explained

```typescript
import { defineConfig, devices } from '@playwright/test';
import 'dotenv/config';                         // npm i -D dotenv; reads .env file

export default defineConfig({
  testDir: './tests',
  fullyParallel: true,                         // tests in a file also run in parallel
  forbidOnly: !!process.env.CI,                // fail CI if test.only was committed
  retries: process.env.CI ? 2 : 0,             // retry only in CI
  workers: process.env.CI ? 2 : undefined,
  timeout: 30_000,                             // per test
  expect: { timeout: 5_000 },                  // per assertion
  reporter: [['html', { open: 'never' }], ['list'], ['junit', { outputFile: 'results.xml' }]],
  use: {
    baseURL: process.env.BASE_URL ?? 'https://www.saucedemo.com',  // page.goto('/') uses it
    testIdAttribute: 'data-test',
    trace: 'on-first-retry',                   // or 'retain-on-failure'
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
    headless: true,
    viewport: { width: 1280, height: 720 },
    actionTimeout: 10_000,
  },
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    { name: 'chromium', use: { ...devices['Desktop Chrome'], storageState: '.auth/user.json' }, dependencies: ['setup'] },
    { name: 'webkit',   use: { ...devices['Desktop Safari'], storageState: '.auth/user.json' }, dependencies: ['setup'] },
    { name: 'mobile',   use: { ...devices['Pixel 7'] } },
    { name: 'api', testMatch: /api\/.*\.spec\.ts/, use: { baseURL: 'https://restful-booker.herokuapp.com' } },
  ],
});
```

`.env` file (never commit real secrets; add `.env` to `.gitignore`):

```text
BASE_URL=https://www.saucedemo.com
APP_USER=standard_user
APP_PASS=secret_sauce
```

## 4.13 Log in once, reuse the session (storageState)

```typescript
// tests/auth.setup.ts
import { test as setup, expect } from '@playwright/test';

setup('authenticate', async ({ page }) => {
  await page.goto('/');
  await page.getByPlaceholder('Username').fill(process.env.APP_USER!);
  await page.getByPlaceholder('Password').fill(process.env.APP_PASS!);
  await page.getByRole('button', { name: 'Login' }).click();
  await expect(page).toHaveURL(/inventory/);
  await page.context().storageState({ path: '.auth/user.json' });   // save cookies + localStorage
});
```

Projects with `storageState: '.auth/user.json'` start every test already logged in. Tests that must start logged out use `test.use({ storageState: { cookies: [], origins: [] } });`.

## 4.14 Test data management

```typescript
// data/users.ts
export const USERS = {
  standard: { user: 'standard_user', pass: 'secret_sauce' },
  locked:   { user: 'locked_out_user', pass: 'secret_sauce' },
} as const;

// unique data per test (avoids clashes in parallel runs)
export const uniqueEmail = () => `qa_${Date.now()}_${Math.floor(Math.random() * 1000)}@example.com`;

// reading JSON / CSV data
import data from '../data/products.json';    // needs "resolveJsonModule": true in tsconfig
```

Rules: each test creates its own data, never depends on another test, and cleans up if it created something permanent.

## 4.15 Sample program – end-to-end checkout with maths check

```typescript
import { test, expect } from '../fixtures/test';

test('checkout totals add up', async ({ loggedIn, page, inventoryPage }) => {
  await inventoryPage.addToCart('Sauce Labs Backpack');
  await inventoryPage.addToCart('Sauce Labs Fleece Jacket');
  await page.locator('.shopping_cart_link').click();
  await page.getByRole('button', { name: 'Checkout' }).click();
  await page.getByPlaceholder('First Name').fill('Asha');
  await page.getByPlaceholder('Last Name').fill('Rao');
  await page.getByPlaceholder('Zip/Postal Code').fill('560001');
  await page.getByRole('button', { name: 'Continue' }).click();

  const money = async (sel: string) =>
    Number((await page.locator(sel).textContent())!.replace(/[^0-9.]/g, ''));
  const subtotal = await money('.summary_subtotal_label');
  const tax = await money('.summary_tax_label');
  const total = await money('.summary_total_label');

  expect(tax).toBeCloseTo(Math.round(subtotal * 0.08 * 100) / 100, 2);
  expect(total).toBeCloseTo(subtotal + tax, 2);

  await page.getByRole('button', { name: 'Finish' }).click();
  await expect(page.getByRole('heading', { name: 'Thank you for your order!' })).toBeVisible();
});
```

## 4.16 API testing with Playwright

```typescript
import { test, expect } from '@playwright/test';

test.use({ baseURL: 'https://restful-booker.herokuapp.com' });

const newBooking = () => ({
  firstname: `QA${Date.now()}`, lastname: 'Auto', totalprice: 150, depositpaid: true,
  bookingdates: { checkin: '2026-12-01', checkout: '2026-12-05' }, additionalneeds: 'Breakfast',
});

test('booking CRUD', async ({ request }) => {
  // CREATE
  const created = await request.post('/booking', { data: newBooking() });
  expect(created.status()).toBe(200);
  const { bookingid, booking } = await created.json();
  expect(booking.lastname).toBe('Auto');

  // READ
  const read = await request.get(`/booking/${bookingid}`);
  expect(read.ok()).toBeTruthy();
  expect(await read.json()).toMatchObject({ lastname: 'Auto', totalprice: 150 });

  // AUTH (token)
  const auth = await request.post('/auth', { data: { username: 'admin', password: 'password123' } });
  const { token } = await auth.json();

  // UPDATE (PUT replaces, PATCH changes part)
  const patched = await request.patch(`/booking/${bookingid}`, {
    data: { totalprice: 999 }, headers: { Cookie: `token=${token}` },
  });
  expect((await patched.json()).totalprice).toBe(999);

  // DELETE then confirm gone
  const del = await request.delete(`/booking/${bookingid}`, { headers: { Cookie: `token=${token}` } });
  expect(del.status()).toBe(201);
  expect((await request.get(`/booking/${bookingid}`)).status()).toBe(404);
});

test('update without token is forbidden', async ({ request }) => {
  const { bookingid } = await (await request.post('/booking', { data: newBooking() })).json();
  const res = await request.put(`/booking/${bookingid}`, { data: newBooking() });
  expect(res.status()).toBe(403);
});
```

| Response method | Returns |
|---|---|
| `res.status()` | number, e.g. 200 |
| `res.ok()` | true for 200–299 |
| `res.json()` | parsed body |
| `res.text()` | raw body |
| `res.headers()` | header object |

**What to check in an API test:** status code, body fields and types, error messages, headers (content-type, security headers), that the data really changed (read it back), and negative cases (no auth, wrong auth, bad input, missing fields, wrong types, huge values).

## 4.17 Combining API and UI

```typescript
test('item created by API appears in UI', async ({ page, request }) => {
  const res = await request.post('https://api.example.com/items', { data: { name: 'Pen' } });
  const { id } = await res.json();
  await page.goto(`/items/${id}`);
  await expect(page.getByRole('heading')).toHaveText('Pen');
});
```

Use the API for fast set-up (create users, data), the UI only for what you are actually testing.

## 4.18 Network: wait, mock and block

```typescript
// wait for a specific API response triggered by a click
const [response] = await Promise.all([
  page.waitForResponse(r => r.url().includes('/api/cart') && r.status() === 200),
  page.getByRole('button', { name: 'Add to cart' }).click(),
]);
console.log(await response.json());

// mock an API (test the UI without the real backend)
await page.route('**/api/products', route =>
  route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify([{ id: 1, name: 'Mock' }]) }));

// simulate a server error
await page.route('**/api/products', route => route.fulfill({ status: 500, body: 'boom' }));

// block images to speed up
await page.route('**/*.{png,jpg,jpeg}', route => route.abort());

// listen to console errors and failed requests
page.on('console', msg => { if (msg.type() === 'error') console.log('console error:', msg.text()); });
page.on('requestfailed', req => console.log('failed:', req.url()));
```

## 4.19 Frames, dialogs, tabs, downloads

```typescript
// iframe
const frame = page.frameLocator('#mce_0_ifr');
await frame.locator('body').fill('Hello inside iframe');

// JS alert / confirm / prompt: register the handler BEFORE the click
page.once('dialog', async dialog => {
  console.log(dialog.message());
  await dialog.accept();          // or dialog.dismiss()
});
await page.getByRole('button', { name: 'Click for JS Alert' }).click();

// new tab / popup
const [newPage] = await Promise.all([
  page.context().waitForEvent('page'),
  page.getByRole('link', { name: 'Click Here' }).click(),
]);
await newPage.waitForLoadState();
await expect(newPage).toHaveTitle(/New Window/);

// download
const [download] = await Promise.all([
  page.waitForEvent('download'),
  page.getByRole('link', { name: 'some-file.txt' }).click(),
]);
await download.saveAs('downloads/' + download.suggestedFilename());

// upload
await page.locator('#file-upload').setInputFiles('data/sample.txt');
```

## 4.20 Screenshots, video, trace, visual comparison

```typescript
await page.screenshot({ path: 'shots/home.png', fullPage: true });
await page.locator('.inventory_list').screenshot({ path: 'shots/list.png' });

// visual regression: first run saves a baseline, later runs compare
await expect(page).toHaveScreenshot('inventory.png', { maxDiffPixelRatio: 0.01 });
// update baselines on purpose: npx playwright test --update-snapshots
```

**Trace viewer** records every action with DOM snapshots, network and console. Set `trace: 'retain-on-failure'` and open with `npx playwright show-trace test-results/.../trace.zip`. This is the first thing to open when a CI test fails.

## 4.21 Accessibility check (axe)

```typescript
import AxeBuilder from '@axe-core/playwright';   // npm i -D @axe-core/playwright

test('home page has no serious a11y issues', async ({ page }) => {
  await page.goto('/');
  const results = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa']).analyze();
  const serious = results.violations.filter(v => ['critical', 'serious'].includes(v.impact ?? ''));
  expect(serious).toEqual([]);
});
```

## 4.22 Parallel runs, retries, flaky tests

- Tests run in parallel **workers**; each test must be independent.
- `test.describe.configure({ mode: 'serial' })` runs tests in a group in order (use rarely).
- Retries hide flakiness; use them in CI only and still fix the root cause.

| Flaky cause | Fix |
|---|---|
| `waitForTimeout` | Web-first assertion or `waitForResponse` |
| Shared data between tests | Unique data per test |
| Test depends on another test's result | Each test sets up its own state |
| Reading a list while it re-renders | Assert the expected count/text first |
| Animations | Assertions auto-wait; or `reducedMotion: 'reduce'` |
| Third-party site slow/down | Mock it with `page.route`; retries in CI |
| Hard-coded IDs | Create data via API and use the returned ID |

## 4.23 Debugging a failing test – step by step

1. Read the error message and the line number.
2. Run just that test headed: `npx playwright test -g "name" --headed`.
3. Open the trace or run `--ui`; look at the DOM at the failing step.
4. Check the locator in the Playwright inspector (Pick locator).
5. Check the network tab in the trace: did the API fail?
6. Add `await page.pause()` to stop at a point and inspect.
7. Fix the cause (locator, wait, data), not the symptom (adding a sleep).

## 4.24 Reports and CI

```yaml
# .github/workflows/playwright.yml
name: Playwright Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-node@v5
        with: { node-version: 24 }
      - run: npm ci
      - run: npx playwright install --with-deps
      - run: npx playwright test
        env:
          APP_USER: ${{ secrets.APP_USER }}
          APP_PASS: ${{ secrets.APP_PASS }}
      - uses: actions/upload-artifact@v6
        if: ${{ !cancelled() }}
        with: { name: playwright-report, path: playwright-report/, retention-days: 14 }
```

Other reporters: `allure-playwright` (rich reports), `junit` (for Jenkins), `blob` + `merge-reports` (sharded runs). Sharding: `npx playwright test --shard=1/4`.

## 4.25 A complete framework layout (build this yourself in Week 7)

```text
pw-framework/
  .github/workflows/tests.yml
  .env.example                 sample variables (no secrets)
  playwright.config.ts
  package.json                 scripts: test, test:smoke, test:api, report
  tsconfig.json
  pages/                       BasePage.ts, LoginPage.ts, InventoryPage.ts, CartPage.ts, CheckoutPage.ts
  fixtures/test.ts             page-object fixtures, loggedIn fixture
  api/BookingClient.ts         typed API helper
  data/users.ts, data/factories.ts
  utils/money.ts, utils/env.ts
  tests/
    auth.setup.ts
    ui/login.spec.ts, inventory.spec.ts, checkout.spec.ts
    api/booking.spec.ts
  README.md                    how to run, what is covered, design decisions
```

`package.json` scripts:

```json
{
  "scripts": {
    "test": "playwright test",
    "test:smoke": "playwright test --grep @smoke",
    "test:api": "playwright test --project=api",
    "report": "playwright show-report"
  }
}
```

## 4.26 Playwright best practices (say these in interviews)

1. Prefer user-facing locators (`getByRole`, `getByLabel`) over CSS/XPath.
2. Never use fixed sleeps; rely on auto-waiting and web-first assertions.
3. Keep tests independent; create data per test.
4. Use the API for set-up and the UI for what you are testing.
5. Use page objects/fixtures to avoid duplicated locators.
6. Log in once with `storageState`.
7. Keep secrets in environment variables / CI secrets.
8. Turn on trace on failure; read traces before guessing.
9. Tag tests (`@smoke`, `@regression`) and run smoke on every PR.
10. Treat flaky tests as bugs: find the root cause.

## 4.27 Playwright vs Selenium vs Cypress

| | Playwright | Selenium | Cypress |
|---|---|---|---|
| Waiting | Automatic | Manual explicit waits | Automatic |
| Browsers | Chromium, Firefox, WebKit | All via drivers | Chromium, Firefox (WebKit experimental) |
| Languages | TS/JS, Python, Java, .NET | Java, Python, C#, JS, Ruby | JS/TS only |
| Multiple tabs / origins | Yes | Yes | Limited |
| API testing | Built in | Needs RestAssured etc. | `cy.request` |
| Speed / flakiness | Fast, low flakiness | Slower, flakier without good waits | Fast |
| Debugging | Trace viewer, UI mode | Logs, screenshots | Time-travel runner |
| Parallel | Built in, free | Grid | Paid dashboard for some features |

## 4.28 Phase 2 check

- [ ] From an empty folder, no AI, in under 2 hours: LoginPage + 3 login tests + 1 API test, all green
- [ ] Explain auto-waiting, fixtures, storageState, projects in your own words
- [ ] Open a failed test's trace and explain the cause
- [ ] Explain why `getByRole` is preferred over XPath
- [ ] Your rebuilt framework runs in GitHub Actions with a green badge
