# Part 1 – How to Use These Notes & The 16-Week Roadmap

## 1.1 What this book is for

These notes take you from **"I use AI to write code"** to **"I can write, explain and debug test code myself"**, and then into an SDET / QA Automation job with better pay.

Technical interviews for automation roles test three things that AI cannot do for you in the room:

- **Live coding** – write a small function or a test on a shared screen, with no AI.
- **Explain your code** – "Walk me through this file in your GitHub repo."
- **Debug** – "This test is failing. Find out why."

Everything in this book is ordered to build those three abilities.

## 1.2 The five rules (read these every Monday)

1. **AI is your tutor, not your typist.** Ask AI to *explain*, *give a hint*, *review* or *quiz you*. Never ask it to write the code you are learning. Type every line yourself.
2. **Explain before you move on.** If you cannot explain a line out loud in plain words, you have not learned it. Record a 2-minute voice note explaining what you built today.
3. **Small daily beats big weekly.** 2–2.5 hours every weekday. A missed day is repaid on the weekend.
4. **Struggle for 20 minutes first.** Stuck? Try for 20 minutes, then ask AI for a hint (not the answer), then try again.
5. **Commit what you build.** Every program goes into one GitHub repo called `sdet-practice`, committed by you, with your own commit messages.

## 1.3 Daily routine (weekdays)

| Time | Activity | Example |
|---|---|---|
| 30 min | Read one topic from this book | Part 3, section on arrays |
| 60 min | Type the examples, run them, change them | Change the input, predict the output, then run |
| 30 min | 1–2 practice problems without AI | One problem from Part 3 practice list |
| 15 min | Explain aloud / write in your learning log | 5 lines: what I learned, what confused me |
| 15 min | Commit and tick the tracker | `git commit -m "day 12: array methods"` |

**Weekends (3–4 hours):** one mini-project that uses the week's topics + catch-up + revision of the week's notes.

## 1.4 How to ask AI the right way

| Do NOT ask | Ask instead |
|---|---|
| "Write a Playwright test for login" | "What steps should a login test check? Don't write code." |
| "Fix my code" | "What does this error mean? Give me a hint, not the fix." |
| "Write a function to reverse a string" | "I wrote this function. Review it. What inputs could break it?" |
| "Explain this file" | "I think this file does X because Y. Am I right? What did I miss?" |
| "Give me the answer" | "Quiz me with 5 questions on async/await and check my answers." |

## 1.5 Where you stand and where you are going

| Skill | Today (0–4) | Target | Priority |
|---|---|---|---|
| Finding bugs, exploratory testing | 3 | 4 | Keep – your biggest strength |
| Test design (cases, boundaries, risks) | 3 | 4 | Keep |
| Security-minded testing | 3 | 3 | Keep – rare, a differentiator |
| Writing TypeScript yourself | 1 | 3 | **Highest** |
| Playwright framework yourself | 1 | 3 | **Highest** |
| Explaining your own GitHub code | 0 | 3 | **Highest** |
| API testing in code | 1 | 3 | High |
| Problem solving (easy DSA) | 0 | 2 | High |
| Git beyond push | 1 | 3 | High |
| HTTP, REST, auth | 2 | 3 | High |
| Java + Selenium | 1 | 2 | Medium |
| CI/CD | 1 | 2 | Medium |
| SQL | 1 | 2 | Medium |
| AI / LLM testing | 1 | 2 | Medium – for higher-paying roles |
| Docker | 0 | 1 | Low |

Scale: 0 = none, 1 = can follow along, 2 = can do with help, 3 = can do alone, 4 = can teach it.

## 1.6 The roadmap at a glance

| Phase | Weeks | Topic | Book part | Phase check (must pass) |
|---|---|---|---|---|
| 0 | Days 1–3 | Setup | Part 2 | Repo created, first commit pushed by you |
| 1 | 1–4 | TypeScript foundations + tooling | Parts 3, 3B | Write a small program from a blank file, no AI |
| 2 | 5–7 | Playwright + TypeScript (basic + advanced) | Parts 4, 4B | Page object + 3 UI tests + 1 API test in 2 hours |
| 3 | 8 | API (manual + automation), HTTP, Git, Jenkins/CI, Docker, SQL, tools | Parts 5, 5B, 6, 6B, 6C, 6D | Your own CI workflow runs green |
| 4 | 9–10 | Java + Selenium refresh, mobile basics | Parts 7, 7B | Explain waits, fix a stale element |
| 5 | 11–12 | QA theory + DSA + interview prep | Parts 8, 9, 11 | 3 easy problems, 30 min each, explained aloud |
| 6 | 13–16 | AI / LLM testing + job search | Parts 10, 12, 13 | Demo your LLM test project in 5 minutes |

**Job search starts in Week 9** and runs alongside Phases 4–6 (Part 13).

## 1.7 Week-by-week plan

### Phase 0 – Setup (Days 1–3)
- [ ] Day 1: Install VS Code + extensions (Part 2). Check Node, Git, Java versions.
- [ ] Day 2: Create GitHub repo `sdet-practice` with folders `typescript/ playwright/ dsa/ sql/ java/` and `LEARNING-LOG.md`.
- [ ] Day 3: Clone it, run your first `hello.ts` with `npx tsx hello.ts`, commit and push by hand.

### Week 1 – Values, types, decisions, loops (Part 3.1–3.5)
- [ ] Mon: variables (`let`, `const`), basic types, `console.log`
- [ ] Tue: operators, `===`, string methods, template strings
- [ ] Wed: `if / else`, `switch`, ternary
- [ ] Thu: `for`, `for...of`, `while`, `break`, `continue`
- [ ] Fri: practice problems P1–P5
- [ ] Weekend: project – grade calculator + FizzBuzz; revise week; commit

### Week 2 – Functions, arrays, objects (Part 3.6–3.9)
- [ ] Mon: functions, parameters, return types, default values
- [ ] Tue: arrow functions, scope, callbacks
- [ ] Wed: arrays and array methods (`map`, `filter`, `find`, `reduce`, `sort`)
- [ ] Thu: objects, `interface`, `type`, destructuring, spread
- [ ] Fri: practice problems P6–P12
- [ ] Weekend: project – shopping cart module (add, remove, total with tax)

### Week 3 – Classes, OOP, modules, errors (Part 3.10–3.13)
- [ ] Mon: classes, constructor, properties, methods
- [ ] Tue: access modifiers (`public`, `private`, `readonly`), inheritance
- [ ] Wed: 4 pillars of OOP with examples; interfaces vs abstract classes
- [ ] Thu: modules (`export` / `import`), error handling (`try/catch/finally`)
- [ ] Fri: practice problems P13–P20
- [ ] Weekend: project – `BankAccount` class with tests that call it

### Week 4 – Async JavaScript, generics, JSON (Part 3.14–3.17)
- [ ] Mon: what a Promise is; `async` / `await`
- [ ] Tue: `Promise.all`, error handling in async code, the "forgot await" bug
- [ ] Wed: `fetch` an API, parse JSON, check status codes
- [ ] Thu: generics, enums, union types, utility types; package.json, tsconfig, fs/path, regex (Part 3B)
- [ ] Fri: practice problems P21–P30 + **Phase 1 check**
- [ ] Weekend: project – script that calls restful-booker and validates the response

### Week 5 – Playwright basics (Part 4.1–4.7)
- [ ] Mon: install Playwright, read every generated file, run the example
- [ ] Tue: locators (`getByRole`, `getByLabel`, `getByTestId`…)
- [ ] Wed: actions (click, fill, select, check, upload) and auto-waiting
- [ ] Thu: assertions (`expect` web-first), soft assertions
- [ ] Fri: write saucedemo login tests (valid, locked-out, wrong password)
- [ ] Weekend: debug tools – UI mode, `--debug`, trace viewer, codegen

### Week 6 – Framework structure (Part 4.8–4.15)
- [ ] Mon: hooks (`beforeEach` etc.), `test.describe`, tags
- [ ] Tue: Page Object Model – LoginPage, InventoryPage, CartPage
- [ ] Wed: custom fixtures
- [ ] Thu: `playwright.config.ts`, projects, environments, `.env`
- [ ] Fri: login once with `storageState`; data-driven tests
- [ ] Weekend: checkout test that checks subtotal + tax = total

### Week 7 – API testing + advanced Playwright (Part 4.16–4.25)
- [ ] Mon: API testing with `request` – GET, POST; build the API framework – client, data factory, fixtures, zod schema (Part 5B.8–5B.10)
- [ ] Tue: PUT, PATCH, DELETE, auth tokens, negative tests; GraphQL + API security checks (Part 5B.13–5B.15)
- [ ] Wed: network mocking (`page.route`), waiting for responses
- [ ] Thu: frames, dialogs, new tabs, file upload/download
- [ ] Fri: screenshots, video, trace, retries, parallel; advanced topics – test.step, timeouts, cookies, OTP/CAPTCHA handling (Part 4B); **Phase 2 check**
- [ ] Weekend: rebuild your `playwright-ts-qa-framework` repo by hand

### Week 8 – Engineering basics (Parts 5 and 6)
- [ ] Mon: HTTP deep dive – methods, status codes, headers, cookies, JWT, CORS; manual API testing – Swagger, Postman collection with chaining, test cases, curl (Part 5B.1–5B.7); RestAssured (5B.11)
- [ ] Tue: Git – branches, merge, rebase, conflicts, pull requests
- [ ] Wed: CI/CD – GitHub Actions workflow + Jenkins concepts and Jenkinsfile (Part 6B)
- [ ] Thu: SQL – SELECT, WHERE, JOIN, GROUP BY, classic queries
- [ ] Fri: Docker use cases – tests in the Playwright image, Compose, Selenium Grid (Part 6C) + Linux commands; **Phase 3 check**
- [ ] Weekend: run Jenkins in Docker, create a pipeline job for `sdet-practice` that publishes the HTML report; CI badge green on GitHub Actions; skim the tool map (Part 6D) and set up Allure + Newman once

### Week 9 – Java refresh (Part 7.1–7.6) + start job search
- [ ] Mon–Tue: Java syntax, types, collections
- [ ] Wed–Thu: OOP in Java, exceptions, streams
- [ ] Fri: rewrite 10 TypeScript practice programs in Java
- [ ] Job search: build your resume from the sample (Part 13.9), update Naukri, 10 applications, 5 referral requests, first LinkedIn post (13.10)

### Week 10 – Selenium refresh (Part 7.7–7.14)
- [ ] Mon: WebDriver, locators, waits
- [ ] Tue: POM, TestNG, data providers
- [ ] Wed: Cucumber BDD – feature files, step definitions
- [ ] Thu: RestAssured basics
- [ ] Fri: run and extend your Selenium repo; **Phase 4 check**
- [ ] Weekend: mobile testing – adb commands, Appium basics, mobile checklist (Part 7B)
- [ ] Job search: 10 applications, 5 referrals, 1 mock interview

### Week 11 – QA theory + DSA (Parts 8 and 9)
- [ ] Mon–Tue: QA theory – SDLC, STLC, techniques, bug life cycle, Agile, Jira/Xray/TestRail, k6 performance basics (Part 8)
- [ ] Wed–Fri: DSA patterns – hash map, two pointers, sliding window (2–3 problems/day)
- [ ] Job search routine continues

### Week 12 – DSA + interview drills (Parts 9 and 11)
- [ ] Mon–Wed: stack, sorting, recursion problems; timed (25 min each)
- [ ] Thu: technical interview Q&A incl. Selenium and Java questions (11.11–11.13) – practise aloud
- [ ] Fri: **Phase 5 check** + one full mock interview
- [ ] Job search routine continues

### Weeks 13–15 – AI / LLM testing (Part 10)
- [ ] Week 13: LLM concepts, risks, how AI testing differs
- [ ] Week 14: promptfoo – golden dataset, assertions, red-team cases
- [ ] Week 15: DeepEval (Python) basics; Playwright test of a chat UI
- [ ] Job search routine continues; HR round practice (Part 12)

### Week 16 – Project + final interview readiness
- [ ] Finish `llm-eval-suite` repo with CI and README
- [ ] **Phase 6 check**: demo it in 5 minutes
- [ ] Revise all "Phase check" lists; full mock interview; negotiate offers (Part 13)

## 1.8 Learning log template (copy into LEARNING-LOG.md)

```text
## 2026-11-10 (Week 1, Mon)
Learned:   let vs const, number/string/boolean types
Built:     typescript/01-variables.ts
Confused:  why "5" + 1 gives "51"
Explained aloud? yes (voice note 2 min)
Commit:    a1b2c3d
```

## 1.9 Weekly self-review (every Sunday)

- [ ] Did I type every line myself this week?
- [ ] Can I explain everything I committed this week without notes?
- [ ] Which topic is still weak? (Repeat it next Monday.)
- [ ] How many practice problems did I solve without help? ____
- [ ] Did I do the job-search routine? (from Week 9)
