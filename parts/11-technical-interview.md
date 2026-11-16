# Part 11 – Technical Interview Questions & Answers

Practise each answer **aloud in 60–90 seconds**. Put the answers in your own words; don't memorise word for word.

## 11.1 Typical interview rounds

| Round | What they test | How to prepare |
|---|---|---|
| Recruiter screen | Experience, notice period, salary, communication | Part 12 answers, 1-minute intro |
| Technical 1 | QA theory, test design, automation concepts | Parts 8, 4, this part |
| Technical 2 / live coding | Write a test or a function, no AI | Parts 3, 4, 9 – practise timed |
| Framework / design | "Explain your framework", "design automation for X" | 11.6, your GitHub (Part 14) |
| Manager | Ownership, conflicts, prioritisation | Part 12 STAR stories |
| HR | Motivation, salary, joining | Part 12 |

## 11.2 Introduce yourself (technical version, 90 seconds)

> "I'm a Senior Test Engineer with over four years of experience testing web platforms, admin panels, REST APIs and Android apps for marketplace, creator-economy and e-learning products. I work across manual, API and automation testing. In automation I build Playwright with TypeScript frameworks using page objects, fixtures, API set-up and CI in GitHub Actions, and I also have a Java Selenium Cucumber framework. I'm especially strong at finding high-impact bugs – for example I found an unauthenticated API that exposed users' balances and dates of birth, and CORS and rate-limiting issues on login. Recently I've been testing AI features, using golden datasets and prompt-injection tests. I'm looking for an SDET role where I can own automation and quality for a product."

## 11.3 QA fundamentals

| Question | Answer |
|---|---|
| What is software testing? | Checking that software meets requirements and finding defects before users do, to reduce risk. |
| Verification vs validation? | Verification: are we building it right (reviews, specs). Validation: are we building the right thing (testing against user needs). |
| Error vs defect vs failure? | Error = human mistake; defect = the flaw in code; failure = wrong behaviour seen when it runs. |
| Severity vs priority? | Severity = impact; priority = urgency. Logo typo: low severity, high priority. |
| Smoke vs sanity? | Smoke: broad, shallow check of a new build. Sanity: narrow check of a specific fix. |
| Regression vs retesting? | Retesting checks the fixed bug; regression checks nothing else broke. |
| Test plan vs test strategy? | Strategy is organisation-level approach; plan is release-level scope, schedule, risks, criteria. |
| Entry/exit criteria? | Conditions to start testing (build deployed, smoke passed) and to finish (critical cases run, no open blockers). |
| What is RTM? | Requirement Traceability Matrix – maps requirements to test cases to make sure everything is covered. |
| Boundary value analysis? | Test at edges: for 18–60, test 17, 18, 19, 59, 60, 61. |
| Equivalence partitioning? | Group inputs that behave the same; test one value per group. |
| Bug life cycle? | New → Assigned → Open → Fixed → Retest → Verified → Closed; plus Rejected, Duplicate, Deferred, Reopened. |
| What makes a good bug report? | Clear title, environment, steps, expected vs actual, severity, evidence (screenshots, logs, request/response). |
| What is exploratory testing? | Learning, designing and executing tests at the same time, guided by risk and charters. |
| How do you test without requirements? | Ask stakeholders, use similar products, explore the app, write assumptions down and confirm them. |
| What is the test pyramid? | Many unit tests, fewer API tests, fewest UI tests – UI tests are slow and fragile. |
| Shift-left testing? | Testing earlier: review requirements, test APIs before UI, run tests in CI on every PR. |

## 11.4 Test design scenarios (very common)

**"Write test cases for a login page."**
- Positive: valid credentials; remember me; login with Enter key
- Negative: wrong password; unknown user; empty fields; only spaces; SQL/XSS input
- Messages: same message for wrong user and wrong password (no enumeration)
- Security: rate limiting after N attempts, password masked, HTTPS, session cookie flags, logout invalidates session, back button after logout
- Usability/accessibility: labels, tab order, error read by screen reader
- Compatibility: browsers, mobile
- Boundaries: max length of fields, special characters, Unicode

**"How would you test a pen / lift / ATM?"** – Structure: functional, boundary, negative, performance, usability, safety/security, compatibility. Ask clarifying questions first (who uses it, constraints).

**"Test a search box":** exact/partial match, case, spaces, special characters, no results, very long input, pagination, sorting, performance, injection, empty search.

**"Test a payment form":** valid/expired/declined cards (gateway test cards), amount boundaries, currency, double-submit, network failure mid-payment, refund, receipt email, PCI (no full card number stored/shown).

**"Test an API endpoint POST /users":** 201 + body; required fields missing → 400/422; duplicate email → 409; wrong types; no token → 401; non-admin → 403; huge payload; SQL/script in fields; read back with GET; response time.

**"Test a file upload":** allowed/disallowed types, size limits, zero-byte file, renamed extension (exe as jpg), special characters in name, multiple files, interrupted upload, virus scan, the file can be downloaded back correctly.

## 11.5 Automation and Playwright questions

| Question | Answer |
|---|---|
| Why Playwright? | Auto-waiting, web-first assertions, isolated contexts, multi-browser incl. WebKit, built-in API testing, trace viewer, parallel by default. |
| How does auto-waiting work? | Before actions it waits for the element to be attached, visible, stable, enabled and not covered; assertions retry until timeout. |
| Locator strategy? | User-facing first (`getByRole`, `getByLabel`), then test IDs, CSS last; avoid brittle XPath. |
| What is a fixture? | Set-up provided to a test as a parameter (page, request, custom page objects), with automatic teardown. |
| What is storageState? | Saved cookies/localStorage; log in once in a setup project and reuse it so tests start logged in. |
| How do you handle flaky tests? | Reproduce with `--repeat-each`, read the trace, fix root cause (waits, shared data, order), quarantine temporarily, retries only in CI. |
| How do you run tests in parallel safely? | Independent tests, unique data per test, no shared state, workers configured in config. |
| How do you handle multiple environments? | `baseURL` and credentials from environment variables/.env; projects or config per env. |
| How do you test APIs in Playwright? | `request` fixture: call endpoints, check status, body, headers; use API for set-up of UI tests. |
| How do you mock a response? | `page.route('**/api/x', r => r.fulfill({...}))`. |
| How do you handle iframes, alerts, new tabs? | `frameLocator`, `page.once('dialog')` before the click, `context.waitForEvent('page')`. |
| What reports do you use? | HTML report with traces/screenshots/videos on failure; JUnit for CI; Allure optionally. |
| How do tests run in CI? | GitHub Actions on push/PR: install, run, upload report artifact; smoke on PR, full regression nightly. |
| Hard vs soft assertion? | Hard stops the test on failure; soft records it and continues (`expect.soft`). |
| `page.waitForTimeout` – good or bad? | Bad: slow and still flaky. Wait for a condition instead. |
| What is POM and why? | One class per page with its locators and actions; reuse, readability, one place to fix. |
| How do you handle test data? | Create via API per test, unique values, clean up, never depend on fixed IDs. |
| How do you manage secrets? | Environment variables and CI secrets; never commit them; `.env` in `.gitignore`. |
| Visual testing? | `toHaveScreenshot()` compares to a baseline; update baselines intentionally. |
| What do you automate first? | Smoke of critical journeys (login, checkout), high-risk APIs, repetitive regression. |

## 11.6 "Explain your framework" (prepare this answer with your own repo)

> "It's Playwright with TypeScript. Tests live in `tests/` split into UI and API. Page objects in `pages/` hold locators and actions; a fixtures file gives tests ready-made page objects and a logged-in state. A setup project logs in once and saves storageState. Config has projects for Chromium, WebKit and API, with baseURL and secrets from environment variables. Test data is generated per test so parallel runs don't clash; the API is used for fast set-up. Tags separate smoke and regression. On failure we keep traces, screenshots and videos. GitHub Actions runs smoke on every PR and the full suite nightly, uploading the HTML report as an artifact. One thing I'm proud of is…" (give a real example, e.g. the known-defects test with `test.fail()` or the table-count wait that fixed a race).

## 11.7 TypeScript / JavaScript questions

| Question | Answer |
|---|---|
| `let` vs `const` vs `var`? | `const` can't be reassigned, `let` can; both block-scoped. `var` is function-scoped and hoisted – avoid. |
| `==` vs `===`? | `===` compares value and type; `==` converts types first. Always use `===`. |
| What is a Promise? | An object for a future value: pending, fulfilled or rejected. |
| async/await? | Syntax to wait for Promises in a readable way; `await` pauses only that async function. |
| What happens if you forget `await`? | The next line runs before the action finishes – flaky or wrong results. |
| `Promise.all`? | Runs promises in parallel and waits for all; rejects if any fails. |
| `map` vs `forEach`? | `map` returns a new array; `forEach` returns nothing. |
| `null` vs `undefined`? | `undefined`: not assigned; `null`: intentionally empty. |
| interface vs type? | Both describe shapes; interfaces can be extended/merged; types handle unions. |
| `any` vs `unknown`? | `any` turns off checks; `unknown` forces you to check the type first. |
| What is a closure? | A function that remembers variables from where it was created. |
| Arrow vs normal function? | Arrow functions are shorter and don't have their own `this`. |
| Spread / destructuring? | `{...obj}` copies; `const { a } = obj` extracts. |
| What are generics? | Type placeholders: `function first<T>(a: T[]): T` works for any type safely. |

## 11.8 API, HTTP, SQL, Git, CI quick answers

| Question | Answer |
|---|---|
| 401 vs 403? | 401 not authenticated; 403 authenticated but not allowed. |
| PUT vs PATCH? | PUT replaces the whole resource; PATCH changes part. |
| POST vs PUT? | POST creates (not idempotent); PUT replaces at a known URL (idempotent). |
| What is idempotent? | Same result whether called once or many times. |
| REST vs GraphQL? | REST many endpoints, fixed responses; GraphQL one endpoint, client picks fields. |
| What is CORS? | Browser rule that blocks reading cross-site responses unless the server allows the origin. |
| Cookie vs JWT? | Cookie session: server stores state; JWT: signed token carries claims, stateless. |
| What do you validate in an API response? | Status, body fields/types, schema, headers, data really changed, errors, response time. |
| INNER vs LEFT JOIN? | INNER returns matches only; LEFT returns all left rows plus matches. |
| WHERE vs HAVING? | WHERE filters rows before grouping; HAVING filters groups. |
| Second highest salary? | `SELECT MAX(salary) FROM emp WHERE salary < (SELECT MAX(salary) FROM emp);` |
| Merge vs rebase? | Merge keeps history with a merge commit; rebase rewrites for a linear history. |
| How do you resolve a conflict? | Open the file, choose the right code, remove markers, add and commit. |
| What is CI/CD? | CI: build and test on every change. CD: automatically deliver/deploy passing builds. |

## 11.9 Live coding – what to expect and how to behave

- Common asks: reverse a string, palindrome, duplicates, character count, two sum, sort check, a Playwright login test, an API test.
- **Think aloud.** Silence is worse than a slow correct approach.
- Start with a simple working version, then improve.
- Test your own code with 2–3 inputs before saying "done".
- If stuck, say what you are trying; interviewers often give hints.
- If you use AI at work, say so honestly – but in the interview you must code yourself.

## 11.10 Scenario questions

| Question | Answer approach |
|---|---|
| A test passes locally but fails in CI. | Compare environment (browser version, screen size, data, timing), read CI trace/logs, check secrets/env vars, run headless locally, check parallelism. |
| Release tomorrow, not enough time to test everything. | Risk-based: critical journeys and changed areas first, smoke + targeted regression, communicate what's untested and the risk. |
| Developer says "it's not a bug". | Show evidence (steps, video, logs, requirement), discuss impact on users, involve PO if needed, stay factual. |
| You find a critical bug just before release. | Report immediately with evidence and impact, suggest options (fix, feature flag, known issue), let stakeholders decide. |
| How do you decide what to automate? | Frequency, risk, stability, effort vs value; start with smoke and critical regression. |
| Automation suite takes 2 hours. | Parallelise/shard, move checks down to API level, remove duplicates, run smoke on PR and full nightly. |
| 30% of tests are flaky. | Measure which, quarantine, fix root causes by category, add good waits and data isolation, make flakiness visible. |

## 11.11 Selenium interview questions

| Question | Answer |
|---|---|
| What is Selenium and its components? | Open-source browser automation: WebDriver (drives browsers), Grid (parallel/remote runs), IDE (record/playback). |
| WebDriver architecture (Selenium 4)? | Client library sends W3C WebDriver commands over HTTP to the browser driver (chromedriver), which controls the browser. |
| `findElement` vs `findElements`? | `findElement` returns the first match or throws NoSuchElementException; `findElements` returns a list (empty if none). |
| `driver.close()` vs `driver.quit()`? | close() closes the current window; quit() closes all windows and ends the session. |
| `get()` vs `navigate().to()`? | Both open a URL; navigate() also offers back(), forward(), refresh(). |
| Implicit vs explicit vs fluent wait? | Implicit is global for finding elements; explicit waits for a specific condition; fluent is explicit with custom polling and ignored exceptions. Don't mix implicit with explicit. |
| How do you handle dropdowns? | `Select` class for `<select>` (byVisibleText/Value/Index); click-based for custom dropdowns. |
| How do you handle alerts, frames, windows? | `switchTo().alert()`, `switchTo().frame()`, `switchTo().window(handle)` using `getWindowHandles()`. |
| How do you handle StaleElementReferenceException? | Re-locate the element after the DOM changes; wait for the refresh; avoid storing elements for long. |
| How do you take a screenshot? | Cast driver to `TakesScreenshot` and call `getScreenshotAs(OutputType.FILE)`; take it in a listener/hook on failure. |
| How do you upload a file? | `sendKeys` the absolute file path to the `<input type="file">`. |
| What is Page Object Model / PageFactory? | One class per page with locators and actions; PageFactory initialises `@FindBy` fields lazily (older pattern). |
| XPath vs CSS? | CSS is faster and simpler; XPath can go to parents/ancestors and match text. |
| Absolute vs relative XPath? | Absolute starts from `/html` and breaks easily; relative starts with `//` and targets attributes/text. |
| How do you run tests in parallel? | TestNG `parallel` in testng.xml with ThreadLocal WebDriver, or Selenium Grid / cloud grid. |
| What is a ThreadLocal driver? | Gives each thread its own WebDriver instance so parallel tests don't share a browser. |
| How do you handle SSL/certificate errors? | `ChromeOptions.setAcceptInsecureCerts(true)` on test environments. |
| How do you run headless? | `ChromeOptions.addArguments("--headless=new")`. |
| How do you handle dynamic elements? | Stable attributes, `contains()`/`starts-with()` in XPath, waits for the right condition. |
| What is Selenium Manager? | Built into Selenium 4.6+, downloads the matching browser driver automatically. |
| What's new in Selenium 4? | W3C protocol, relative locators (`above`, `near`), new window/tab API, Chrome DevTools access, improved Grid. |
| TestNG vs JUnit? | TestNG has data providers, groups, dependencies, parallel suites via XML; JUnit 5 has similar features with different annotations. |
| Hard vs soft assert? | Hard (`Assert`) stops the test; soft (`SoftAssert`) collects failures and reports at `assertAll()`. |
| How do you retry failed tests? | TestNG `IRetryAnalyzer`, or re-run failed tests from `testng-failed.xml`. |
| How do you generate reports? | Extent Reports or Allure, with screenshots attached on failure via listeners. |
| Explain BDD/Cucumber. | Behaviour written in Gherkin (Given/When/Then) in feature files, mapped to Java step definitions; Scenario Outline + Examples for data. |

## 11.12 Java interview questions for testers

| Question | Answer |
|---|---|
| JDK vs JRE vs JVM? | JVM runs bytecode; JRE = JVM + libraries to run apps; JDK = JRE + compiler and tools to develop. |
| Why is String immutable? | Security, caching (string pool), thread safety; changing it creates a new object. |
| String vs StringBuilder vs StringBuffer? | String immutable; StringBuilder mutable and fast (not thread-safe); StringBuffer mutable and thread-safe (slower). |
| `==` vs `.equals()`? | `==` compares references (or primitive values); `.equals()` compares content. |
| ArrayList vs LinkedList? | ArrayList: fast index access; LinkedList: faster insert/delete in the middle. |
| HashMap vs HashTable vs ConcurrentHashMap? | HashMap not synchronized, allows one null key; Hashtable synchronized (legacy); ConcurrentHashMap thread-safe and efficient. |
| HashSet vs TreeSet? | HashSet unordered, fast; TreeSet sorted. |
| Checked vs unchecked exceptions? | Checked must be handled/declared (IOException); unchecked are RuntimeExceptions (NullPointerException). |
| `final` vs `finally` vs `finalize`? | final: constant/no override/no extend; finally: block that always runs; finalize: deprecated GC hook. |
| Overloading vs overriding? | Overloading: same name, different parameters (compile time); overriding: child redefines parent method (run time). |
| Abstract class vs interface? | Abstract class can have state and constructors, single inheritance; interface is a contract, a class can implement many (default methods allowed). |
| What is `static`? | Belongs to the class; shared by all objects; called without an instance. |
| Can we override a static or private method? | No – static methods are hidden, private methods aren't inherited. |
| What is a constructor? Can it be private? | Special method run on object creation; private constructors are used in Singleton and utility classes. |
| What is the Singleton pattern and where is it used in automation? | One instance per class; often used for a driver manager or config reader. |
| What is `this` vs `super`? | `this` = current object; `super` = parent class members/constructor. |
| What are access modifiers? | public, protected, default (package), private. |
| What is autoboxing? | Automatic conversion between primitives and wrappers (int ↔ Integer). |
| What are Java 8 streams and lambdas? | Functional operations on collections: `list.stream().filter(x -> x > 5).map(...).collect(...)`. |

## 11.13 Common Java coding programs (practise all in Java)

- [ ] Reverse a string (with and without StringBuilder)
- [ ] Palindrome string and number
- [ ] Count occurrences of each character / word (HashMap)
- [ ] Find duplicate characters / elements
- [ ] Remove duplicates from an array (LinkedHashSet)
- [ ] Second largest number in an array
- [ ] Swap two numbers without a third variable
- [ ] Fibonacci series, factorial (loop and recursion)
- [ ] Prime number check, primes up to N
- [ ] Armstrong number
- [ ] Sort an array without `Arrays.sort` (bubble sort)
- [ ] Anagram check
- [ ] Count vowels and consonants
- [ ] Reverse words in a sentence
- [ ] Find missing number in an array
- [ ] Find the first non-repeating character
- [ ] Read data from Excel with Apache POI (common in Selenium frameworks)

```java
// Count each character – a favourite
public static Map<Character, Integer> count(String s) {
    Map<Character, Integer> map = new LinkedHashMap<>();
    for (char c : s.toCharArray()) {
        if (c != ' ') map.put(c, map.getOrDefault(c, 0) + 1);
    }
    return map;
}

// Bubble sort
public static void bubbleSort(int[] a) {
    for (int i = 0; i < a.length - 1; i++)
        for (int j = 0; j < a.length - 1 - i; j++)
            if (a[j] > a[j + 1]) { int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t; }
}

// Prime check
public static boolean isPrime(int n) {
    if (n < 2) return false;
    for (int i = 2; i * i <= n; i++) if (n % i == 0) return false;
    return true;
}
```
