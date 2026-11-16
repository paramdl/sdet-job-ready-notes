# Part 8 – QA Fundamentals (Week 11)

Interviewers always check theory, even for automation roles. Know each term with one example.

## 8.1 SDLC and models

**SDLC (Software Development Life Cycle):** Requirements → Design → Development → Testing → Deployment → Maintenance.

| Model | Idea | Testing happens |
|---|---|---|
| Waterfall | One phase after another | At the end |
| V-Model | Each dev phase has a matching test phase | Planned from the start |
| Agile (Scrum) | Short sprints, working software each sprint | Every sprint, continuously |
| DevOps | Dev + Ops together, automation, CI/CD | Continuously in the pipeline |

## 8.2 STLC (Software Testing Life Cycle)

| Phase | Output |
|---|---|
| Requirement analysis | Questions, testable requirements, RTM start |
| Test planning | Test plan: scope, approach, resources, schedule, risks, entry/exit criteria |
| Test case design | Test cases, test data |
| Environment setup | Test environment ready, smoke test |
| Test execution | Results, defects logged |
| Test closure | Summary report, metrics, lessons learned |

## 8.3 Levels and types of testing

| Level | Who | What |
|---|---|---|
| Unit | Developers | One function/class |
| Integration | Dev/QA | Modules/services working together |
| System | QA | Whole application end to end |
| Acceptance (UAT) | Business/users | Meets business needs |

| Type | Meaning |
|---|---|
| Functional | Does it do what it should? |
| Non-functional | Performance, security, usability, accessibility, compatibility |
| Smoke | Quick broad check that the build is stable enough to test |
| Sanity | Quick narrow check that a specific fix/feature works |
| Regression | Existing features still work after changes |
| Retesting | Re-run the failed case after a fix |
| Exploratory | Simultaneous learning, test design and execution |
| Ad hoc | Informal testing without planning |
| Black box | Without knowing the code |
| White box | With knowledge of the code (coverage, paths) |
| Grey box | Partial knowledge (e.g. knows the API/DB) |
| Performance: load / stress / spike / soak | Normal load / beyond limits / sudden bursts / long duration |
| Security | Auth, injection, data exposure, OWASP Top 10 |
| Compatibility | Browsers, devices, OS |
| Usability / Accessibility | Easy to use / usable by people with disabilities (WCAG) |
| Localization | Language/format correct for a region |
| A/B testing | Compare two versions with real users |

**Smoke vs sanity:** smoke is wide and shallow on a new build; sanity is narrow and deep on one changed area.
**Retesting vs regression:** retesting checks the bug is fixed; regression checks nothing else broke.

## 8.4 Test design techniques

| Technique | Idea | Example (age field accepts 18–60) |
|---|---|---|
| Equivalence partitioning | One value per group that behaves the same | 10 (invalid low), 30 (valid), 70 (invalid high) |
| Boundary value analysis | Test edges | 17, 18, 19, 59, 60, 61 |
| Decision table | Combinations of conditions → actions | Discount: member? coupon? cart > 1000? |
| State transition | Valid/invalid moves between states | Order: placed → paid → shipped; can't ship unpaid |
| Use case / scenario | Real user flows | Guest checks out with a coupon |
| Error guessing | Experience-based likely failures | Empty input, special characters, double click submit |
| Pairwise | Cover all pairs of parameters with fewer tests | Browser × OS × language |

## 8.5 Writing good test cases

| Field | Example |
|---|---|
| ID | TC_LOGIN_003 |
| Title | Locked-out user sees an error |
| Preconditions | User `locked_out_user` exists |
| Steps | 1. Open login 2. Enter user/pass 3. Click Login |
| Test data | locked_out_user / secret_sauce |
| Expected result | Error "Sorry, this user has been locked out." and stays on login page |
| Priority | High |

Good test cases are clear, independent, have one expected result per check, and are traceable to a requirement (RTM – Requirement Traceability Matrix).

## 8.6 Bug life cycle and reporting

New → Assigned → Open → Fixed → Retest → Verified → Closed. Side paths: Rejected, Duplicate, Deferred, Not a bug, Reopened.

**A good bug report:** title (what + where), environment (build, browser, OS), steps to reproduce, expected vs actual, severity/priority, evidence (screenshot, video, logs, HAR, request/response), frequency.

| Severity (impact) \ Priority (urgency) | High priority | Low priority |
|---|---|---|
| High severity | Checkout crashes for everyone | Crash in a rarely used admin report |
| Low severity | Company name misspelt on homepage | Typo deep in a help page |

## 8.7 Test plan and strategy

- **Test strategy:** organisation-level approach (what levels, tools, automation goals, environments). Rarely changes.
- **Test plan:** project/release-level document – scope (in/out), approach, resources, schedule, entry/exit criteria, risks and mitigations, deliverables.
- **Entry criteria:** build deployed, smoke passed, test data ready. **Exit criteria:** all critical cases executed, no open critical/high bugs, pass rate ≥ agreed %.

## 8.8 Test automation strategy

- **Test pyramid:** many unit tests, fewer API/integration tests, few UI end-to-end tests.
- **What to automate:** stable, repetitive, high-risk, data-driven, regression, smoke.
- **What not to automate:** one-off checks, features changing daily, usability/look-and-feel, very complex CAPTCHAs.
- **Frameworks:** linear, modular, data-driven, keyword-driven, BDD, hybrid (most real frameworks).
- **Good framework qualities:** readable tests, reusable page objects/helpers, config per environment, independent tests, reporting, CI integration, easy to debug.
- **Metrics:** automation coverage, pass rate, flaky rate, execution time, defects found by automation, defect leakage to production.

## 8.9 Agile and Scrum

| Term | Meaning |
|---|---|
| Sprint | Fixed 1–4 week cycle |
| Product backlog | Ordered list of all work |
| Sprint backlog | Work chosen for this sprint |
| User story | "As a [user], I want [goal], so that [reason]" + acceptance criteria |
| Story points | Relative effort estimate |
| Daily stand-up | What I did, what I'll do, blockers |
| Sprint review / retrospective | Demo work / improve the process |
| Definition of Done | Agreed checklist before a story is "done" (tested, reviewed, merged) |
| Velocity | Points completed per sprint |
| Roles | Product Owner, Scrum Master, Development team (incl. QA) |

**QA in Agile:** join refinement to clarify acceptance criteria, test early (shift-left), automate regression within the sprint, pair with developers, test in CI.

## 8.10 Security testing basics (your strength)

OWASP Top 10 themes to know: broken access control (IDOR), cryptographic failures, injection (SQL, XSS), insecure design, security misconfiguration (missing headers, open CORS), vulnerable components, auth failures (no rate limit, weak passwords, enumeration), integrity failures, logging/monitoring gaps, SSRF.

Quick checks you can do as a tester: change an ID in a URL or API call (IDOR), call APIs without a token, try `<script>alert(1)</script>` in inputs (XSS), `' OR 1=1 --` in search/login (SQL injection), check security headers, check login rate limiting, compare error messages for user enumeration.

## 8.11 Performance testing basics

| Term | Meaning |
|---|---|
| Response time | Time to get a response |
| Throughput | Requests per second |
| Latency p50/p95/p99 | 50%/95%/99% of requests faster than this |
| Error rate | % failed requests |
| Concurrent users | Users active at the same time |

Tools: JMeter, k6, Gatling, Locust; Lighthouse for page load performance.

## 8.12 Test management and defect tools

| Tool | What it is | What to know |
|---|---|---|
| Jira | Issue tracker for stories, tasks and bugs | Workflows, boards (Scrum/Kanban), JQL search, linking bugs to stories |
| Xray / Zephyr (Jira apps) | Test management inside Jira | Test cases, test plans, test executions linked to stories; import automation results (JUnit XML) |
| TestRail | Standalone test management | Test suites/cases, runs, milestones, reports; API to push automation results |
| Azure DevOps Test Plans | Microsoft's equivalent | Test plans, suites, cases linked to work items |
| Confluence | Team wiki | Test strategy, test plans, release notes |

**Jira bug workflow (typical):** Open → In Progress → In Review → Ready for QA → (QA verifies) → Done / Reopened.

**JQL examples (Jira Query Language):**

```text
project = SHOP AND type = Bug AND status != Done ORDER BY priority DESC
project = SHOP AND type = Bug AND created >= -7d AND labels = regression
assignee = currentUser() AND status = "Ready for QA"
fixVersion = "v2.4" AND type = Bug AND priority in (Highest, High)
```

**Traceability:** Requirement/story → test cases → test executions → defects. In Xray/Zephyr each test is linked to a story, each execution to a release, each failed test to a bug – this gives coverage reports per release.

**Pushing automation results:** Playwright/TestNG produce JUnit XML → CI uploads it to Xray/TestRail via their API so automated runs appear next to manual runs.

## 8.13 Performance testing in practice (k6 example)

k6 scripts are JavaScript; results print in the terminal.

```javascript
// load-test.js  ->  run: k6 run load-test.js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 20 },   // ramp up to 20 virtual users
    { duration: '1m',  target: 20 },   // stay at 20
    { duration: '30s', target: 0 },    // ramp down
  ],
  thresholds: {
    http_req_duration: ['p(95)<800'],  // 95% of requests under 800 ms
    http_req_failed: ['rate<0.01'],    // under 1% errors
  },
};

export default function () {
  const res = http.get('https://test.k6.io/');
  check(res, { 'status is 200': r => r.status === 200 });
  sleep(1);
}
```

**Reading the result:** look at `http_req_duration` (avg, p(90), p(95), max), `http_req_failed` (error rate), `http_reqs` (throughput per second), and whether thresholds passed (green tick) or failed. If p95 grows as users increase while CPU/DB is saturated, you have found a bottleneck.

**JMeter in one paragraph:** GUI tool; a Test Plan contains Thread Groups (users, ramp-up, loops), Samplers (HTTP requests), Config Elements (CSV data, headers), Assertions, Timers and Listeners (Summary Report, Aggregate Report). Run large tests in non-GUI mode: `jmeter -n -t plan.jmx -l results.jtl -e -o report/`.

**Performance test types:** load (expected traffic), stress (beyond limits to find the breaking point), spike (sudden burst), soak/endurance (hours, finds memory leaks), scalability (add resources, measure gain).

**Only load-test systems you own or have permission to test** – a load test against someone else's site is an attack.

**Front-end performance:** Lighthouse (Chrome DevTools → Lighthouse) – LCP (largest contentful paint), CLS (layout shift), INP (interaction delay), TTFB (time to first byte); aim for green scores.
