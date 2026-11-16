# Part 4B – Advanced Playwright & Tricky Interview Topics (Week 7)

## 4B.1 Readable reports with test.step and attachments

```typescript
test('checkout', async ({ page }, testInfo) => {
  await test.step('log in', async () => {
    await page.goto('/');
    await page.getByPlaceholder('Username').fill('standard_user');
    await page.getByPlaceholder('Password').fill('secret_sauce');
    await page.getByRole('button', { name: 'Login' }).click();
  });

  await test.step('add backpack to cart', async () => {
    await page.getByRole('button', { name: 'Add to cart' }).first().click();
  });

  // attach anything to the HTML report
  await testInfo.attach('cart-screenshot', { body: await page.screenshot(), contentType: 'image/png' });
  await testInfo.attach('order-data', { body: JSON.stringify({ items: 1 }), contentType: 'application/json' });
});
```

Steps appear as collapsible sections in the HTML report and trace, so a failure says *which business step* broke.

## 4B.2 Timeouts – all the levels

| Timeout | Default | Change it |
|---|---|---|
| Test timeout | 30 s | `timeout` in config, or `test.setTimeout(60_000)` inside a test |
| Slow test | – | `test.slow()` triples the timeout for that test |
| Assertion (`expect`) | 5 s | `expect: { timeout }` in config, or `{ timeout }` per assertion |
| Action (click, fill) | none (uses test timeout) | `use: { actionTimeout }` |
| Navigation (`goto`) | none (uses test timeout) | `use: { navigationTimeout }` |
| Global run | none | `globalTimeout` in config |

## 4B.3 Waiting helpers (when auto-wait isn't enough)

```typescript
await page.waitForURL('**/inventory.html');                   // after a redirect
await page.waitForLoadState('networkidle');                   // 'load' | 'domcontentloaded' | 'networkidle' (use sparingly)
await page.waitForResponse(r => r.url().includes('/api/orders') && r.ok());
await page.waitForRequest('**/api/track');
await page.getByText('Saved').waitFor({ state: 'visible' });  // 'attached' | 'detached' | 'visible' | 'hidden'
await page.waitForFunction(() => document.querySelectorAll('.row').length >= 10);
await expect.poll(async () => (await request.get('/api/job/1').then(r => r.json())).status,
  { timeout: 30_000 }).toBe('done');                           // poll a non-UI condition
```

## 4B.4 Global setup and teardown

```typescript
// global-setup.ts – runs once before all tests (e.g. seed data, health check)
import { request, type FullConfig } from '@playwright/test';

export default async function globalSetup(config: FullConfig) {
  const api = await request.newContext({ baseURL: process.env.API_URL });
  const res = await api.get('/health');
  if (!res.ok()) throw new Error(`Environment is down: ${res.status()}`);
  await api.dispose();
}
// playwright.config.ts:  globalSetup: require.resolve('./global-setup'), globalTeardown: require.resolve('./global-teardown')
```

Modern alternative: a `setup` **project** with `dependencies` (shows in the report and supports traces) – preferred for login.

## 4B.5 Worker-scoped fixtures and automatic fixtures

```typescript
export const test = base.extend<{}, { apiToken: string }>({
  // created once per worker process, shared by its tests (expensive set-up)
  apiToken: [async ({}, use) => {
    const ctx = await request.newContext({ baseURL: 'https://restful-booker.herokuapp.com' });
    const { token } = await (await ctx.post('/auth', { data: { username: 'admin', password: 'password123' } })).json();
    await use(token);
    await ctx.dispose();
  }, { scope: 'worker' }],
});

// auto fixture: runs for every test without being requested
export const test2 = base.extend<{ consoleErrors: void }>({
  consoleErrors: [async ({ page }, use) => {
    const errors: string[] = [];
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    await use();
    expect(errors, 'browser console errors').toEqual([]);
  }, { auto: true }],
});
```

## 4B.6 Login through the API, then reuse the session

Faster than logging in through the UI:

```typescript
// auth.setup.ts
setup('api login', async ({ request }) => {
  const res = await request.post('https://app.example.com/api/login', {
    data: { email: process.env.APP_USER, password: process.env.APP_PASS },
  });
  expect(res.ok()).toBeTruthy();
  await request.storageState({ path: '.auth/user.json' });   // cookies set by the API response
});
```

If the app uses a token in localStorage instead of a cookie, add it to the context:

```typescript
await context.addInitScript(token => localStorage.setItem('authToken', token), token);
```

## 4B.7 Cookies, localStorage, sessionStorage

```typescript
await context.addCookies([{ name: 'consent', value: 'accepted', domain: 'www.example.com', path: '/' }]);
const cookies = await context.cookies();
await context.clearCookies();

await page.evaluate(() => localStorage.setItem('theme', 'dark'));
const theme = await page.evaluate(() => localStorage.getItem('theme'));
await page.evaluate(() => sessionStorage.clear());
```

Security checks you can automate: session cookie has `httpOnly`, `secure`, `sameSite` set; logout removes/invalidates it.

```typescript
const session = (await context.cookies()).find(c => c.name === 'session');
expect(session?.httpOnly).toBe(true);
expect(session?.secure).toBe(true);
```

## 4B.8 Browser context options: permissions, geolocation, locale, devices

```typescript
test.use({
  geolocation: { latitude: 12.9716, longitude: 77.5946 },   // Bengaluru
  permissions: ['geolocation', 'notifications'],
  locale: 'fr-FR',
  timezoneId: 'Asia/Kolkata',
  colorScheme: 'dark',
  viewport: { width: 390, height: 844 },
  userAgent: 'custom-agent',
  offline: false,
  httpCredentials: { username: 'staging', password: process.env.BASIC_PASS! },  // basic-auth staging
});

// mobile emulation
import { devices } from '@playwright/test';
test.use({ ...devices['iPhone 14'] });

// go offline mid-test
await context.setOffline(true);
```

## 4B.9 Tricky UI elements

**Web tables:**

```typescript
const rows = page.locator('table#users tbody tr');
await expect(rows).toHaveCount(10);
const row = rows.filter({ hasText: 'asha@example.com' });
await expect(row.locator('td').nth(2)).toHaveText('Admin');
const emails = await rows.locator('td:nth-child(1)').allTextContents();
expect(emails).toEqual([...emails].sort());          // column sorted
await row.getByRole('button', { name: 'Edit' }).click();
```

**Date pickers:** prefer filling the input directly (`await page.getByLabel('Date').fill('2026-12-01')`); if read-only, click the calendar and select `getByRole('gridcell', { name: '15' })` after moving to the right month.

**Dropdowns that are not `<select>`:** click the control, then the option: `await page.getByRole('combobox').click(); await page.getByRole('option', { name: 'India' }).click();`

**Shadow DOM:** Playwright locators pierce open shadow roots automatically (`page.locator('my-widget button')` works). XPath does not pierce shadow DOM.

**Hover menus:** `await page.getByText('Account').hover(); await page.getByRole('menuitem', { name: 'Logout' }).click();`

**Infinite scroll:**

```typescript
let previous = 0;
while (true) {
  const count = await page.locator('.card').count();
  if (count === previous) break;
  previous = count;
  await page.mouse.wheel(0, 3000);
  await page.waitForTimeout(500);   // acceptable here: waiting for lazy loading, with a stop condition
}
```

**Keyboard shortcuts:** `await page.keyboard.press('Control+K');`  **Clipboard:** grant `clipboard-read` permission, then `page.evaluate(() => navigator.clipboard.readText())`.

**Toasts that disappear:** assert immediately after the action: `await expect(page.getByRole('status')).toHaveText('Saved')`.

## 4B.10 OTP, email verification and CAPTCHA (very common interview questions)

| Challenge | Good answers |
|---|---|
| **SMS / email OTP** | Ask developers for a **test mode** (fixed OTP like 123456 on staging); read the OTP from a **test email inbox API** (Mailosaur, MailSlurp, Mailinator, or a self-hosted Mailpit/MailHog); read it from the **database** or a test-only API endpoint; for authenticator apps, generate TOTP codes from the shared secret with a library (e.g. `otpauth`). Never disable OTP in production. |
| **Email verification links** | Use a test inbox API: create a unique address per test, trigger the email, poll the inbox API, extract the link with a regex, open it with `page.goto(link)`. |
| **CAPTCHA** | You should NOT automate solving CAPTCHA – it exists to stop bots. Ask for CAPTCHA to be **disabled on test environments**, a **test key** (Google reCAPTCHA has official test keys that always pass), or an allow-listed IP/header for the test runner. Test the CAPTCHA itself manually. |
| **Third-party payment pages** | Use the gateway's **sandbox mode** and published **test cards** (e.g. Stripe 4242 4242 4242 4242); mock the gateway API for UI edge cases. |

```typescript
// Pattern: email verification with an inbox API (pseudo-client)
const email = `qa_${Date.now()}@test-inbox.example`;
await page.getByLabel('Email').fill(email);
await page.getByRole('button', { name: 'Sign up' }).click();

const message = await expect.poll(async () => inbox.latest(email), { timeout: 60_000 }).toBeTruthy();
const link = (await inbox.latest(email)).html.match(/https:\/\/\S+verify\S+/)![0];
await page.goto(link);
await expect(page.getByText('Email verified')).toBeVisible();
```

## 4B.11 Running on cloud browsers (BrowserStack, LambdaTest, Sauce Labs)

- Why: real devices/OS versions you don't have (old Safari, Android phones), parallel scale.
- How (Playwright): connect to the provider's CDP/WebSocket endpoint, or use their SDK (`npx browserstack-node-sdk playwright test`) with capabilities in a YAML file; credentials from environment variables.
- Interview answer: "Locally and in CI we run Chromium/WebKit; for device coverage we run a smoke subset on a cloud grid nightly."

## 4B.12 Component testing and other features (know they exist)

| Feature | One line |
|---|---|
| Component testing | Mount React/Vue/Svelte components in a real browser (`@playwright/experimental-ct-react`) |
| `test.describe.configure({ retries: 2 })` | Retries for one group |
| `--last-failed` | Re-run only tests that failed last time |
| `--only-changed` | Run tests related to changed files |
| `test.info().annotations` | Add notes (issue links) to the report |
| `page.clock` | Control time (fake dates, fast-forward timers) |
| `page.addLocatorHandler()` | Auto-dismiss pop-ups (cookie banners) that appear at random |
| `toMatchAriaSnapshot()` | Compare the accessibility tree structure |
| `request.newContext()` | Separate API client with its own base URL/headers |

## 4B.13 Lint rules for Playwright tests

`eslint-plugin-playwright` catches: missing `await` on expect, `test.only` committed, `page.waitForTimeout`, conditional logic in tests, `force: true` clicks. Add it to CI.

## 4B.14 Advanced Playwright interview questions

| Question | Short answer |
|---|---|
| How do you handle OTP in automation? | Test-mode OTP, inbox/SMS API, DB/test endpoint, or TOTP from secret; never disable in prod. |
| How do you handle CAPTCHA? | Don't solve it; disable on test env or use official test keys; test manually. |
| How do you speed up login for 500 tests? | Log in once (setup project, API login), save storageState, reuse. |
| How do you share expensive set-up across tests? | Worker-scoped fixture or setup project. |
| How do you test a feature that depends on today's date? | `page.clock` to fix time, or seed data relative to now. |
| How do you test on mobile? | Device emulation for layout; real devices via cloud grid or Appium for native apps. |
| How do you handle random pop-ups? | `page.addLocatorHandler()` or close the banner in a fixture via cookie. |
| How do you test file downloads' content? | Wait for `download`, save it, read it with `fs`, assert content. |
| How do you make reports useful? | `test.step`, attachments, traces/screenshots/videos on failure, tags, issue annotations. |
| How do you run only failed tests? | `npx playwright test --last-failed`. |
