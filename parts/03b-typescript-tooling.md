# Part 3B – Node.js & TypeScript Tooling (Week 4)

Interviewers often ask "what is in your package.json?" or "how do you read test data from a file?". This part covers the tooling around the language.

## 3B.1 npm, package.json and node_modules

| Item | What it is |
|---|---|
| `package.json` | Project manifest: name, scripts, dependencies |
| `dependencies` | Needed when the app runs |
| `devDependencies` | Needed only for development/testing (Playwright, TypeScript) – most test projects use only these |
| `node_modules/` | Installed packages; never commit it (`.gitignore`) |
| `package-lock.json` | Exact versions installed; **commit it** so everyone gets the same versions |
| `npm install` / `npm i` | Install everything from package.json |
| `npm ci` | Clean install exactly from the lock file – use in CI |
| `npm i -D pkg` | Add a dev dependency |
| `npm run test` | Run a script from `scripts` |
| `npx tool` | Run a package's command without installing it globally |
| Version `^1.4.2` | Allows 1.x.x updates (minor/patch); `~1.4.2` allows 1.4.x only |

```json
{
  "name": "pw-framework",
  "version": "1.0.0",
  "scripts": {
    "test": "playwright test",
    "test:smoke": "playwright test --grep @smoke",
    "lint": "eslint .",
    "typecheck": "tsc --noEmit"
  },
  "devDependencies": {
    "@playwright/test": "^1.64.1",
    "typescript": "^5.6.0",
    "dotenv": "^16.4.0"
  }
}
```

## 3B.2 tsconfig.json – the important options

```json
{
  "compilerOptions": {
    "target": "ES2022",              // which JavaScript version to output
    "module": "commonjs",            // module system
    "strict": true,                  // all strict type checks on (keep it on)
    "esModuleInterop": true,         // easier imports of older packages
    "resolveJsonModule": true,       // allow import data from './x.json'
    "baseUrl": ".",
    "paths": { "@pages/*": ["pages/*"] },   // import { LoginPage } from '@pages/LoginPage'
    "outDir": "dist",
    "skipLibCheck": true
  },
  "include": ["**/*.ts"]
}
```

`npx tsc --noEmit` type-checks the whole project without producing files – a good CI step.

## 3B.3 Reading and writing files (fs, path)

```typescript
import fs from 'fs';
import path from 'path';

// paths that work on Windows and Linux
const dataFile = path.join(__dirname, '..', 'data', 'users.json');

// read JSON test data
const users = JSON.parse(fs.readFileSync(dataFile, 'utf-8'));

// read a CSV file (simple, no quotes inside values)
const csv = fs.readFileSync(path.join(__dirname, 'data.csv'), 'utf-8');
const [header, ...rows] = csv.trim().split('\n');
const columns = header.split(',');
const records = rows.map(line => Object.fromEntries(line.split(',').map((v, i) => [columns[i], v])));

// write a file
fs.mkdirSync('output', { recursive: true });
fs.writeFileSync('output/result.json', JSON.stringify(records, null, 2));

// check existence, list files
if (fs.existsSync('output')) console.log(fs.readdirSync('output'));

// async version
const text = await fs.promises.readFile(dataFile, 'utf-8');
```

**Data-driven Playwright test from a CSV:**

```typescript
import { test, expect } from '@playwright/test';
import fs from 'fs';

const rows = fs.readFileSync('data/logins.csv', 'utf-8').trim().split('\n').slice(1)
  .map(l => { const [user, pass, error] = l.split(','); return { user, pass, error }; });

for (const r of rows) {
  test(`login ${r.user || '(empty)'}`, async ({ page }) => {
    await page.goto('/');
    await page.getByPlaceholder('Username').fill(r.user);
    await page.getByPlaceholder('Password').fill(r.pass);
    await page.getByRole('button', { name: 'Login' }).click();
    await expect(page.locator('[data-test="error"]')).toContainText(r.error);
  });
}
```

## 3B.4 Regular expressions (regex) for testers

| Pattern | Matches |
|---|---|
| `\d` | a digit |
| `\w` | letter, digit or _ |
| `\s` | whitespace |
| `.` | any character |
| `+` / `*` / `?` | one or more / zero or more / optional |
| `{3}` / `{2,4}` | exactly 3 / 2 to 4 times |
| `[a-z]` / `[^0-9]` | a range / anything except digits |
| `^` / `$` | start / end of text |
| `( )` | capture group |
| `i` flag / `g` flag | ignore case / all matches |

```typescript
/^\S+@\S+\.\S+$/.test('asha@example.com');         // true – simple email check
'Total: $1,249.50'.replace(/[^0-9.]/g, '');         // "1249.50"
const m = 'Order #A-1234 placed'.match(/#([A-Z]-\d+)/);
console.log(m?.[1]);                                 // "A-1234"
'Item total: $49.97'.match(/\d+\.\d{2}/)?.[0];       // "49.97"
await expect(page).toHaveURL(/\/inventory\.html$/);  // regex in assertions
await expect(page.getByText(/thank you/i)).toBeVisible();
```

## 3B.5 More TypeScript you will meet in real frameworks

```typescript
// interface extension
interface Person { name: string }
interface Employee extends Person { id: number }

// type narrowing (type guards)
function printId(id: string | number) {
  if (typeof id === 'string') console.log(id.toUpperCase());   // TS knows it's a string here
  else console.log(id.toFixed(0));
}
function isError(x: unknown): x is Error { return x instanceof Error; }

// getters and setters
class Temperature {
  private celsius = 0;
  get fahrenheit(): number { return this.celsius * 9 / 5 + 32; }
  set value(c: number) {
    if (c < -273.15) throw new Error('Below absolute zero');
    this.celsius = c;
  }
}
const t = new Temperature();
t.value = 25;
console.log(t.fahrenheit);   // 77

// non-null assertion (use carefully) and "as const"
const el = document.querySelector('#x')!;
const ROLES = ['admin', 'viewer'] as const;          // readonly tuple of literal types
type RoleName = typeof ROLES[number];                 // 'admin' | 'viewer'

// optional properties and index signatures
interface Config { baseUrl: string; retries?: number; [key: string]: unknown }

// async function types
type Loader = () => Promise<string[]>;
```

## 3B.6 Debugging TypeScript and tests in VS Code

1. Click left of a line number to set a **breakpoint** (red dot).
2. For a script: Run and Debug → "JavaScript Debug Terminal", then run `npx tsx file.ts` in that terminal; it stops at breakpoints.
3. For Playwright: with the Playwright extension, right-click the green triangle next to a test → **Debug Test**.
4. While paused: hover variables, use the **Watch** panel, step over (F10), step into (F11), continue (F5).
5. `console.log` is fine for quick checks; remove noisy logs before committing.
6. In Playwright, `await page.pause()` opens the inspector at that point.

## 3B.7 ESLint and Prettier

- **ESLint** finds bugs and bad patterns (unused variables, missing `await` with `@typescript-eslint/no-floating-promises`, `test.only` left in with `eslint-plugin-playwright`).
- **Prettier** formats code consistently (spaces, quotes, line length).

```bash
npm i -D eslint @eslint/js typescript-eslint eslint-plugin-playwright prettier
npx eslint .            # report problems
npx prettier --write .  # format all files
```

The `no-floating-promises` rule catches the "forgot await" bug automatically – mention this in interviews.
