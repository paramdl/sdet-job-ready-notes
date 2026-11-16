# Appendix A – Solutions to the 30 Practice Problems (Part 3.18)

**Use these only after you have tried for at least 20 minutes yourself.** If your solution works and is different, that is fine – compare the approaches.

```typescript
// 1. FizzBuzz 1..100
for (let i = 1; i <= 100; i++) {
  console.log(i % 15 === 0 ? "FizzBuzz" : i % 3 === 0 ? "Fizz" : i % 5 === 0 ? "Buzz" : i);
}

// 2. Reverse a string
const reverse = (s: string): string => s.split("").reverse().join("");
// without built-ins:
function reverseLoop(s: string): string {
  let out = "";
  for (let i = s.length - 1; i >= 0; i--) out += s[i];
  return out;
}

// 3. Palindrome (ignore case)
const isPalindrome = (s: string): boolean => {
  const t = s.toLowerCase();
  return t === t.split("").reverse().join("");
};

// 4. Count vowels
const countVowels = (s: string): number => [...s.toLowerCase()].filter(c => "aeiou".includes(c)).length;

// 5. Largest number without Math.max
function largest(nums: number[]): number {
  let max = nums[0];
  for (const n of nums) if (n > max) max = n;
  return max;
}

// 6. Sum of even numbers
const sumEven = (nums: number[]): number => nums.filter(n => n % 2 === 0).reduce((a, b) => a + b, 0);

// 7. Remove duplicates
const unique = <T>(arr: T[]): T[] => [...new Set(arr)];

// 8. Word frequency
function wordCount(text: string): Record<string, number> {
  const counts: Record<string, number> = {};
  for (const w of text.toLowerCase().split(/\s+/).filter(Boolean)) counts[w] = (counts[w] ?? 0) + 1;
  return counts;
}

// 9. Capitalise each word
const titleCase = (s: string): string =>
  s.split(" ").map(w => (w ? w[0].toUpperCase() + w.slice(1).toLowerCase() : w)).join(" ");

// 10. Second largest
function secondLargest(nums: number[]): number | undefined {
  const sorted = [...new Set(nums)].sort((a, b) => b - a);
  return sorted[1];
}

// 11. Swap without a third variable
let a = 1, b = 2;
[a, b] = [b, a];

// 12. Anagram
const isAnagram = (x: string, y: string): boolean =>
  x.toLowerCase().split("").sort().join("") === y.toLowerCase().split("").sort().join("");
```

```typescript
// 13. Names of products under 20, sorted A-Z
interface Product { name: string; price: number }
const cheapNames = (products: Product[], limit = 20): string[] =>
  products.filter(p => p.price < limit).map(p => p.name).sort((x, y) => x.localeCompare(y));

// 14. Group users by role
interface User { name: string; role: string }
function groupByRole(users: User[]): Record<string, User[]> {
  const groups: Record<string, User[]> = {};
  for (const u of users) (groups[u.role] ??= []).push(u);
  return groups;
}

// 15. Flatten nested array
function flatten(arr: unknown[]): unknown[] {
  const out: unknown[] = [];
  for (const x of arr) Array.isArray(x) ? out.push(...flatten(x)) : out.push(x);
  return out;
}   // or: arr.flat(Infinity)

// 16. Missing number in 1..n
function missing(nums: number[]): number {
  const n = nums.length + 1;
  return (n * (n + 1)) / 2 - nums.reduce((s, x) => s + x, 0);
}

// 17. Merge two sorted arrays
function mergeSorted(x: number[], y: number[]): number[] {
  const out: number[] = [];
  let i = 0, j = 0;
  while (i < x.length && j < y.length) out.push(x[i] <= y[j] ? x[i++] : y[j++]);
  return [...out, ...x.slice(i), ...y.slice(j)];
}

// 18. Character count
function charCount(s: string): Record<string, number> {
  const m: Record<string, number> = {};
  for (const c of s) m[c] = (m[c] ?? 0) + 1;
  return m;
}

// 19. Stack class
class Stack<T> {
  private items: T[] = [];
  push(x: T) { this.items.push(x); }
  pop(): T | undefined { return this.items.pop(); }
  peek(): T | undefined { return this.items[this.items.length - 1]; }
  isEmpty(): boolean { return this.items.length === 0; }
  size(): number { return this.items.length; }
}

// 20. BankAccount
class BankAccount {
  private balance = 0;
  deposit(amount: number) {
    if (amount <= 0) throw new Error("Deposit must be positive");
    this.balance += amount;
  }
  withdraw(amount: number) {
    if (amount > this.balance) throw new Error("Insufficient funds");
    this.balance -= amount;
  }
  getBalance() { return this.balance; }
}
```

```typescript
// 21. Retry an async function
async function retry<T>(fn: () => Promise<T>, times: number, delayMs = 500): Promise<T> {
  let lastError: unknown;
  for (let attempt = 1; attempt <= times; attempt++) {
    try {
      return await fn();
    } catch (err) {
      lastError = err;
      console.log(`attempt ${attempt} failed`);
      if (attempt < times) await new Promise(r => setTimeout(r, delayMs));
    }
  }
  throw lastError;
}

// 22. Fetch 3 URLs in parallel
async function statuses(urls: string[]): Promise<void> {
  const responses = await Promise.all(urls.map(u => fetch(u)));
  responses.forEach((r, i) => console.log(urls[i], r.status));
}

// 23. Validate JSON rows
interface Row { id: unknown; email: unknown }
function invalidRows(rows: Row[]): number[] {
  return rows
    .map((r, i) => ({ r, i }))
    .filter(({ r }) => typeof r.id !== "number" || typeof r.email !== "string" || !r.email.includes("@"))
    .map(({ i }) => i);
}

// 24. Compare two objects
function diffKeys(a: Record<string, unknown>, b: Record<string, unknown>): string[] {
  const keys = new Set([...Object.keys(a), ...Object.keys(b)]);
  return [...keys].filter(k => JSON.stringify(a[k]) !== JSON.stringify(b[k]));
}

// 25. Parse a query string
function parseQuery(q: string): Record<string, string> {
  const out: Record<string, string> = {};
  for (const pair of q.replace(/^\?/, "").split("&").filter(Boolean)) {
    const [k, v = ""] = pair.split("=");
    out[decodeURIComponent(k)] = decodeURIComponent(v);
  }
  return out;
}   // or: Object.fromEntries(new URLSearchParams(q))

// 26. Broken links
async function brokenLinks(urls: string[]): Promise<string[]> {
  const results = await Promise.all(urls.map(async u => {
    try { return { u, ok: (await fetch(u, { method: "HEAD" })).status === 200 }; }
    catch { return { u, ok: false }; }
  }));
  return results.filter(r => !r.ok).map(r => r.u);
}

// 27. Top 3 frequent words
function top3(text: string): string[] {
  const counts = new Map<string, number>();
  for (const w of text.toLowerCase().match(/[a-z']+/g) ?? []) counts.set(w, (counts.get(w) ?? 0) + 1);
  return [...counts].sort((x, y) => y[1] - x[1]).slice(0, 3).map(([w]) => w);
}

// 28. Sorted high-to-low?
const isSortedDesc = (nums: number[]): boolean => nums.every((n, i) => i === 0 || nums[i - 1] >= n);

// 29. Mask email
function maskEmail(email: string): string {
  const [user, domain] = email.split("@");
  return `${user[0]}${"*".repeat(Math.max(user.length - 1, 3))}@${domain}`;
}

// 30. "Total: $1,249.50" -> 1249.5
const toNumber = (s: string): number => Number(s.replace(/[^0-9.]/g, ""));
```

# Appendix B – Cheat Sheets & Trackers

## B.1 Playwright one-page cheat sheet

```typescript
// locators
page.getByRole('button', { name: 'Login' })      page.getByLabel('Email')
page.getByPlaceholder('Username')                page.getByText('Products')
page.getByTestId('login-button')                 page.locator('#id .class [attr=v]')
locator.filter({ hasText: 'x' }).first().nth(1)  page.frameLocator('#frame').locator('body')

// actions
await l.click(); await l.fill('x'); await l.press('Enter'); await l.check();
await l.selectOption('v'); await l.hover(); await l.setInputFiles('f.png');

// assertions (auto-retry)
await expect(page).toHaveURL(/x/);    await expect(page).toHaveTitle('T');
await expect(l).toBeVisible();        await expect(l).toHaveText('t');
await expect(l).toContainText('t');   await expect(l).toHaveCount(3);
await expect(l).toHaveValue('v');     await expect(l).toBeEnabled();
await expect.soft(l).toBeChecked();   await expect(page).toHaveScreenshot();

// API
const res = await request.post('/x', { data: {...}, headers: {...} });
expect(res.status()).toBe(201); const body = await res.json();

// network
await page.route('**/api/x', r => r.fulfill({ status: 200, body: '[]' }));
const [resp] = await Promise.all([page.waitForResponse('**/api/x'), btn.click()]);

// events
page.once('dialog', d => d.accept());
const [popup] = await Promise.all([page.context().waitForEvent('page'), link.click()]);
const [dl] = await Promise.all([page.waitForEvent('download'), link.click()]);

// structure
test.describe / test.beforeEach / test.afterEach / test.skip / test.fail / test.only
test.use({ storageState: '.auth/user.json' })
// CLI: --headed --ui --debug -g "name" --grep @smoke --project=chromium --repeat-each=5
```

## B.2 Git one-page cheat sheet

```bash
git status | git diff | git add . | git commit -m "msg" | git push
git switch -c feature/x | git switch main | git pull
git merge main | git rebase main | git stash | git stash pop
git log --oneline --graph | git restore file | git revert <sha>
```

## B.3 Phase completion tracker

| Phase | Planned weeks | Started | Phase check passed | Notes |
|---|---|---|---|---|
| 0 Setup | Days 1–3 | | | |
| 1 TypeScript | 1–4 | | | |
| 2 Playwright | 5–7 | | | |
| 3 Engineering basics | 8 | | | |
| 4 Java + Selenium | 9–10 | | | |
| 5 QA theory + DSA | 11–12 | | | |
| 6 AI testing + project | 13–16 | | | |

## B.4 Weekly tracker (print one per week)

| Day | Topic studied | Programs written (count) | Problems solved without AI | Explained aloud? | Commit ID |
|---|---|---|---|---|---|
| Mon | | | | | |
| Tue | | | | | |
| Wed | | | | | |
| Thu | | | | | |
| Fri | | | | | |
| Sat | | | | | |
| Sun | | | | | |

## B.5 Problem log (print several)

| # | Problem | Pattern | Time taken | Solved alone? | Re-solve date |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |
