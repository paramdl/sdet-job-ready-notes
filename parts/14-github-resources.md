# Part 14 – Make Your GitHub Yours & Learning Resources

## 14.1 Why this matters

Interviewers open your GitHub and ask "walk me through this". Your repos were built with AI help; that is acceptable **only if you understand every line**. Study them alongside the matching phase.

## 14.2 Study method (per file)

1. Read the file top to bottom; write one comment per block in your own words (in a local copy).
2. Predict what happens if you change or delete a line; try it; run the tests.
3. Explain the file aloud in 2 minutes; record yourself.
4. Add one thing yourself (a test, a check, a fix) and commit it with your own message.

## 14.3 Repo study plan

| Order | Repo | Study in | Questions you must answer | Add yourself |
|---|---|---|---|---|
| 1 | playwright-ts-qa-framework | Week 7 | Why storageState? How does `test.fail()` track known defects? Why `testIdAttribute: 'data-test'`? | Sort-by-price test with your own page method |
| 2 | authenticated-load-tester | Week 8 | What does `percentile()` do and why nearest-rank? Why are 401s failures? What does `--max-error-rate` do? | A p99 metric with a unit test |
| 3 | qa-bug-logger | Week 8 | How does retest decide Pass/Fail? Why is Drive sharing opt-in? What does query escaping prevent? | A `close` command (Won't Fix) |
| 4 | selenium-cucumber-bdd-framework | Week 10 | Why implicit wait 0? What race did the row-count wait fix? Why reload the login page once? | One new scenario |
| 5 | qa-framework-template | Week 8 | What is capability-gated build verification? How are security headers checked? | One new header check |
| 6 | appium-android-crawler | Later | How does page fingerprinting avoid loops? | Optional |
| 7 | sdet-ai-learning-notes | Week 13 | Your own notes | Add notes as you learn |

**New repos you build alone:** `sdet-practice` (daily work from Day 1) and `llm-eval-suite` (Week 16).

**Honest framing:** "I use AI tools to move faster, like most engineers now. I designed these, made the decisions, and I can walk you through any part." Then be able to.

## 14.4 Official documentation and free resources

| Topic | Resource |
|---|---|
| TypeScript | typescriptlang.org/docs/handbook |
| JavaScript | developer.mozilla.org – JavaScript Guide |
| TS practice | exercism.org/tracks/typescript |
| Playwright | playwright.dev/docs |
| HTTP | developer.mozilla.org – HTTP |
| API practice | restful-booker.herokuapp.com, reqres.in |
| UI practice | saucedemo.com, opensource-demo.orangehrmlive.com, the-internet.herokuapp.com |
| Git | git-scm.com/book (chapters 1–3) |
| GitHub Actions | docs.github.com/actions |
| Docker | docs.docker.com/get-started |
| SQL | sqlbolt.com, hackerrank.com/domains/sql |
| Java | dev.java/learn |
| Selenium | selenium.dev/documentation |
| Cucumber | cucumber.io/docs |
| RestAssured | rest-assured.io |
| DSA | leetcode.com, neetcode.io/roadmap |
| LLM testing | promptfoo.dev/docs, docs.confident-ai.com (DeepEval) |
| AI security | genai.owasp.org (OWASP Top 10 for LLM Applications) |
| Web security | owasp.org Top 10 |
| Salary research | ambitionbox.com, glassdoor.co.in |

## 14.5 The final goal

> When you finish this book, you should be able to sit at a blank screen with no AI, build a small working test framework, explain every choice, and debug it when it fails. That is the job.
