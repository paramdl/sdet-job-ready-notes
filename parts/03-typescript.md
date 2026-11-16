# Part 3 – TypeScript From Zero (Weeks 1–4)

TypeScript (TS) is JavaScript plus **types**. Types let the editor catch mistakes before you run the code. Every Playwright test is just TypeScript, so this part is the foundation for everything else.

**How to study each section:** read it, type every example into a file in `sdet-practice/typescript/`, run it with `npx tsx file.ts`, then change something and *predict* the output before running again.

## 3.1 Variables

```typescript
let count = 1;          // can change later
count = 2;

const url = "https://www.saucedemo.com";  // cannot be re-assigned
// url = "x";  -> error: Cannot assign to 'url' because it is a constant

// var  -> old style, do not use
```

**Rule:** use `const` by default; use `let` only when the value must change.

## 3.2 Basic types

```typescript
const user: string = "standard_user";
const price: number = 29.99;          // integers and decimals are both "number"
const isLoggedIn: boolean = false;
let nothing: null = null;             // intentionally empty
let notSet: undefined = undefined;    // not assigned yet
const tags: string[] = ["smoke", "login"];
const scores: Array<number> = [90, 75];
const anything: unknown = JSON.parse('{"a":1}');   // safer than "any"
```

**Type inference:** `const total = 10;` – TS already knows it is a number; you don't always need to write the type.

| Type | Example | Notes |
|---|---|---|
| string | `"hello"`, `'hi'`, `` `Hi ${name}` `` | Backticks allow `${}` |
| number | `42`, `3.14`, `-1` | No separate int/float |
| boolean | `true`, `false` | |
| array | `number[]` | Ordered list |
| tuple | `[string, number]` | Fixed length and types |
| any | avoid | Turns off type checking |
| unknown | `unknown` | Must check type before using |
| void | function returns nothing | |
| never | function never returns (throws) | |

## 3.3 Operators

```typescript
console.log(10 + 3, 10 - 3, 10 * 3, 10 / 3, 10 % 3, 2 ** 3); // 13 7 30 3.33 1 8

console.log(5 === 5);      // true  (strict equal: value AND type)
console.log(5 === "5");    // false
console.log(5 == "5");     // true  (loose equal - avoid!)
console.log(5 !== 4);      // true

// logical
const isAdmin = true, isActive = false;
console.log(isAdmin && isActive);  // false (AND)
console.log(isAdmin || isActive);  // true  (OR)
console.log(!isAdmin);             // false (NOT)

// nullish coalescing and optional chaining
const env = process.env.BASE_URL ?? "https://example.com";  // default if null/undefined
const city = user2?.address?.city;   // undefined instead of crashing if a part is missing
```

**Common trap:** `"5" + 1` gives `"51"` (string joining). Convert first: `Number("5") + 1` gives `6`.

## 3.4 Strings

```typescript
const msg = "  Epic sadface: Username is required  ";
console.log(msg.trim());                         // remove spaces at both ends
console.log(msg.toLowerCase());
console.log(msg.includes("required"));           // true
console.log(msg.trim().startsWith("Epic"));      // true
console.log(msg.split(":"));                     // ["  Epic sadface", " Username is required  "]
console.log("abc".length);                       // 3
console.log("Total: $79.98".replace("Total: $", ""));   // "79.98"
console.log("a-b-c".replaceAll("-", "/"));       // "a/b/c"
console.log("hello".slice(1, 3));                // "el"
console.log("ab".repeat(3));                     // "ababab"
console.log("5".padStart(3, "0"));               // "005"
const price = parseFloat("$29.99".replace("$", ""));     // 29.99
```

Testers use string methods all the time: cleaning prices, checking error messages, building URLs.

## 3.5 Decisions and loops

```typescript
const status = 404;

if (status === 200) {
  console.log("OK");
} else if (status >= 400 && status < 500) {
  console.log("Client error");
} else {
  console.log("Other");
}

switch (status) {
  case 200: console.log("OK"); break;
  case 404: console.log("Not found"); break;
  default:  console.log("Unexpected");
}

const label = status === 200 ? "pass" : "fail";   // ternary

for (let i = 1; i <= 3; i++) console.log(`attempt ${i}`);

const browsers = ["chromium", "firefox", "webkit"];
for (const b of browsers) console.log(b);        // values
for (const i in browsers) console.log(i);        // indexes "0","1","2" (rarely needed)

let retries = 0;
while (retries < 3) { retries++; }

for (const n of [1, 2, 3, 4, 5]) {
  if (n === 2) continue;   // skip 2
  if (n === 4) break;      // stop at 4
  console.log(n);          // 1 3
}
```

**Sample program – FizzBuzz (classic interview warm-up):**

```typescript
for (let i = 1; i <= 15; i++) {
  if (i % 15 === 0) console.log("FizzBuzz");
  else if (i % 3 === 0) console.log("Fizz");
  else if (i % 5 === 0) console.log("Buzz");
  else console.log(i);
}
```

## 3.6 Functions

```typescript
// classic function with typed parameters and return type
function add(a: number, b: number): number {
  return a + b;
}

// default and optional parameters
function greet(name: string, greeting = "Hello", punctuation?: string): string {
  return `${greeting} ${name}${punctuation ?? "!"}`;
}

// arrow function
const multiply = (a: number, b: number): number => a * b;

// function that returns nothing
function log(message: string): void {
  console.log(`[LOG] ${message}`);
}

// rest parameters
function sum(...nums: number[]): number {
  return nums.reduce((total, n) => total + n, 0);
}

console.log(add(2, 3), greet("Asha"), multiply(4, 5), sum(1, 2, 3, 4));
```

**Scope:** a variable declared inside `{ }` only exists inside those braces.

**Callback:** a function passed to another function, e.g. `[1,2].forEach(n => console.log(n))`.

## 3.7 Arrays and array methods (very important)

```typescript
const prices = [29.99, 9.99, 15.99, 49.99];

prices.push(7.99);                 // add to end
prices.pop();                      // remove from end
prices.unshift(1);                 // add to start
prices.shift();                    // remove from start
console.log(prices.length);        // 4
console.log(prices.indexOf(9.99)); // 1
console.log(prices.includes(15.99)); // true

const doubled = prices.map(p => p * 2);                // transform each
const cheap = prices.filter(p => p < 20);               // keep some
const firstCheap = prices.find(p => p < 20);            // first match (or undefined)
const anyExpensive = prices.some(p => p > 40);          // at least one?
const allPositive = prices.every(p => p > 0);           // all?
const total = prices.reduce((sum, p) => sum + p, 0);    // combine into one value
const lowToHigh = [...prices].sort((a, b) => a - b);    // copy, then sort numbers
const highToLow = [...prices].sort((a, b) => b - a);
const names = ["b", "a", "c"].sort();                   // strings sort alphabetically
const joined = ["a", "b"].join(", ");                   // "a, b"
const firstTwo = prices.slice(0, 2);                    // copy part of array
prices.forEach((p, i) => console.log(i, p));            // loop with index
```

**Warning:** `[10, 9, 1].sort()` gives `[1, 10, 9]` because default sort compares as text. Always pass `(a, b) => a - b` for numbers.

**Sample program – check a list is sorted (used in sort tests):**

```typescript
function isSortedAsc(values: number[]): boolean {
  for (let i = 1; i < values.length; i++) {
    if (values[i] < values[i - 1]) return false;
  }
  return true;
}
console.log(isSortedAsc([1, 2, 2, 5]));  // true
console.log(isSortedAsc([3, 1]));        // false
```

## 3.8 Objects, interfaces and types

```typescript
interface User {
  id: number;
  username: string;
  email?: string;            // optional
  readonly createdAt: string; // cannot be changed after creation
}

const u: User = { id: 1, username: "asha", createdAt: "2026-11-10" };
console.log(u.username, u["id"]);

type Role = "admin" | "editor" | "viewer";   // union of literal values
type Credentials = { username: string; password: string };

// destructuring
const { username, id } = u;

// spread: copy and override
const updated = { ...u, email: "asha@example.com" };

// loop over object
for (const [key, value] of Object.entries(updated)) console.log(key, value);
console.log(Object.keys(updated), Object.values(updated));

// array of objects
const products = [
  { name: "Backpack", price: 29.99 },
  { name: "Bike Light", price: 9.99 },
];
const productNames = products.map(p => p.name);
```

**interface vs type:** both describe shapes. Use `interface` for objects (can be extended), `type` for unions and combinations. Either is fine in interviews if you explain.

## 3.9 Sample program – shopping cart

```typescript
interface CartItem { name: string; price: number; qty: number }

class Cart {
  private items: CartItem[] = [];

  add(item: CartItem): void {
    const existing = this.items.find(i => i.name === item.name);
    if (existing) existing.qty += item.qty;
    else this.items.push({ ...item });
  }

  remove(name: string): void {
    this.items = this.items.filter(i => i.name !== name);
  }

  subtotal(): number {
    return this.items.reduce((sum, i) => sum + i.price * i.qty, 0);
  }

  total(taxRate = 0.08): number {
    return Math.round(this.subtotal() * (1 + taxRate) * 100) / 100;
  }
}

const cart = new Cart();
cart.add({ name: "Backpack", price: 29.99, qty: 1 });
cart.add({ name: "Bike Light", price: 9.99, qty: 2 });
console.log(cart.subtotal(), cart.total());   // 49.97 53.97
```

## 3.10 Classes

```typescript
class Employee {
  // shorthand: parameter properties create and assign fields
  constructor(public name: string, private salary: number, readonly id: number) {}

  getSalary(): number { return this.salary; }

  raise(percent: number): void {
    if (percent <= 0) throw new Error("Raise must be positive");
    this.salary = this.salary * (1 + percent / 100);
  }

  static company = "Acme";              // belongs to the class, not the object
}

const e = new Employee("Asha", 50000, 1);
e.raise(10);
console.log(e.name, e.getSalary(), Employee.company);
```

| Modifier | Who can access |
|---|---|
| `public` (default) | Anyone |
| `private` | Only inside this class |
| `protected` | This class and child classes |
| `readonly` | Can be read, never changed after construction |
| `static` | Belongs to the class itself |

## 3.11 The four pillars of OOP (asked in almost every interview)

| Pillar | Meaning | Test automation example |
|---|---|---|
| Encapsulation | Keep data private, expose methods | Page object hides locators, exposes `login()` |
| Inheritance | A class reuses another class | `LoginPage extends BasePage` |
| Polymorphism | Same method name, different behaviour | `open()` behaves differently per page; method overriding |
| Abstraction | Show what, hide how | `abstract class BasePage` with abstract `isLoaded()` |

```typescript
abstract class BasePage {
  constructor(protected baseUrl: string) {}
  abstract path(): string;                       // each page must define this
  url(): string { return this.baseUrl + this.path(); }
}

class LoginPage extends BasePage {
  path() { return "/"; }
}

class CartPage extends BasePage {
  path() { return "/cart.html"; }
  override url(): string { return super.url() + "?from=test"; }   // polymorphism by overriding
}

const pages: BasePage[] = [new LoginPage("https://x.com"), new CartPage("https://x.com")];
pages.forEach(p => console.log(p.url()));
```

**Interface vs abstract class:** an interface only describes a shape (no code); an abstract class can contain shared code and cannot be created directly.

## 3.12 Modules

```typescript
// file: utils/math.ts
export function round2(n: number): number { return Math.round(n * 100) / 100; }
export const TAX = 0.08;
export default class Calculator {}

// file: main.ts
import Calculator, { round2, TAX } from "./utils/math";
console.log(round2(10.456), TAX);
```

## 3.13 Error handling

```typescript
function withdraw(balance: number, amount: number): number {
  if (amount > balance) throw new Error(`Insufficient funds: ${amount} > ${balance}`);
  return balance - amount;
}

try {
  withdraw(100, 500);
} catch (err) {
  if (err instanceof Error) console.log("Caught:", err.message);
} finally {
  console.log("always runs - good for cleanup");
}

// custom error type
class ApiError extends Error {
  constructor(public status: number, message: string) {
    super(message);
    this.name = "ApiError";
  }
}
```

## 3.14 Asynchronous code (the most important topic for Playwright)

Browsers and servers are slow. JavaScript does not stop and wait; it starts the work and continues. A **Promise** is an object representing a value that will arrive later.

```typescript
function wait(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

async function demo() {
  console.log("1. start");
  await wait(1000);              // pause THIS function until the promise finishes
  console.log("2. after 1 second");
}
demo();
console.log("3. this prints before 2!");   // the outer code did not wait
```

**Output order:** 1, 3, 2. That is why every Playwright action needs `await`.

```typescript
// The "forgot await" bug
async function badTest(page: any) {
  page.click("#login");        // missing await: the test moves on before the click finishes
  await page.fill("#user", "x");
}
```

```typescript
// run things in parallel and wait for all
const [a, b] = await Promise.all([fetch("https://reqres.in/api/users/1"), fetch("https://reqres.in/api/users/2")]);

// handle errors in async code
async function getJson(url: string) {
  try {
    const res = await fetch(url);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  } catch (err) {
    console.log("request failed:", (err as Error).message);
    return null;
  }
}
```

| Promise state | Meaning |
|---|---|
| pending | still running |
| fulfilled | finished with a value (`resolve`) |
| rejected | failed with an error (`reject`) – catch it with `try/catch` |

## 3.15 Sample program – call a real API

```typescript
interface Booking {
  firstname: string;
  lastname: string;
  totalprice: number;
}

async function main() {
  const res = await fetch("https://restful-booker.herokuapp.com/booking/1");
  console.log("status:", res.status);
  if (res.status !== 200) throw new Error("Expected 200");
  const booking = (await res.json()) as Booking;
  console.log(`${booking.firstname} ${booking.lastname} paid ${booking.totalprice}`);
}

main();
```

## 3.16 Generics, enums and utility types

```typescript
// generic: works for any type, keeps the type information
function first<T>(items: T[]): T | undefined {
  return items[0];
}
const n = first([1, 2, 3]);        // number | undefined
const s = first(["a", "b"]);       // string | undefined

// enum
enum Env { Dev = "dev", Staging = "staging", Prod = "prod" }
const current: Env = Env.Staging;

// utility types
interface Product { id: number; name: string; price: number }
type ProductUpdate = Partial<Product>;          // all fields optional
type ProductPreview = Pick<Product, "name">;    // only name
type NoId = Omit<Product, "id">;                // everything except id
type Prices = Record<string, number>;           // { [key: string]: number }
```

## 3.17 JSON, dates and environment variables

```typescript
const text = '{"user":"asha","roles":["admin"]}';
const obj = JSON.parse(text);              // string -> object
const back = JSON.stringify(obj, null, 2); // object -> pretty string

const now = new Date();
console.log(now.toISOString());            // 2026-11-10T09:00:00.000Z
const tomorrow = new Date(now.getTime() + 24 * 60 * 60 * 1000);
const unique = `user_${Date.now()}`;       // unique test data

const baseUrl = process.env.BASE_URL ?? "http://localhost:3000";
```

## 3.18 Practice problems (do WITHOUT AI; solutions in Appendix A)

**Week 1–2 (basics):**
1. Print numbers 1–100; for multiples of 3 print "Fizz", 5 "Buzz", both "FizzBuzz".
2. Reverse a string ("hello" → "olleh").
3. Check if a string is a palindrome (ignore case).
4. Count vowels in a sentence.
5. Find the largest number in an array without `Math.max`.
6. Sum all even numbers in an array.
7. Remove duplicates from an array.
8. Count how many times each word appears in a sentence.
9. Capitalise the first letter of every word.
10. Find the second largest number in an array.
11. Swap two variables without a third variable.
12. Check if two strings are anagrams ("listen", "silent").

**Week 2–3 (arrays/objects/classes):**
13. Given products `{name, price}`, return names of items under 20, sorted A–Z.
14. Group an array of users by their role → `{ admin: [...], viewer: [...] }`.
15. Flatten `[1, [2, [3, 4]], 5]` → `[1, 2, 3, 4, 5]`.
16. Find the missing number in `[1, 2, 4, 5]` (1 to n).
17. Merge two sorted arrays into one sorted array.
18. Count characters → `{ h: 1, e: 1, l: 2, o: 1 }` for "hello".
19. Build a `Stack` class with `push`, `pop`, `peek`, `isEmpty`.
20. Build a `BankAccount` class that throws on overdraft.

**Week 4 (async/real-world tester tasks):**
21. Write `retry(fn, times)` that retries an async function up to N times.
22. Fetch 3 API URLs in parallel and print their status codes.
23. Validate that every object in a JSON array has `id` (number) and `email` (contains "@").
24. Compare two objects and list keys whose values differ.
25. Parse a query string `"a=1&b=2"` into `{ a: "1", b: "2" }`.
26. From a list of URLs, return the ones that do not return 200 (broken links).
27. Return the top 3 most frequent words in a text.
28. Check if a price list is sorted high-to-low.
29. Mask an email: `asha@example.com` → `a***@example.com`.
30. Convert `"Total: $1,249.50"` to the number `1249.5`.

## 3.19 Phase 1 check

- [ ] From a blank file, without AI, solve problem 13 in under 20 minutes
- [ ] Explain `map` vs `filter` vs `reduce` aloud
- [ ] Explain what happens when you forget `await`
- [ ] Write a class with a private field and a method that throws, and call it inside `try/catch`
- [ ] Explain the 4 OOP pillars with a page-object example
