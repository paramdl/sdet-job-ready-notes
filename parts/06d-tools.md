# Part 6D – Other Tools Every SDET Should Know (Week 8)

## 6D.1 Tool map: must-know vs good-to-know

| Area | Must know (interviews expect it) | Good to know |
|---|---|---|
| UI automation | Playwright, Selenium WebDriver | Cypress, WebdriverIO |
| Language/runner | TypeScript + Playwright Test; Java + TestNG | JUnit 5, pytest |
| BDD | Cucumber (Gherkin) | SpecFlow, Behave |
| API | Postman, Playwright API, RestAssured | Newman, Insomnia, SoapUI, Karate |
| Mobile | Appium, adb | Espresso, XCUITest, Detox |
| CI/CD | Jenkins, GitHub Actions | GitLab CI, Azure DevOps, CircleCI |
| Containers | Docker, Docker Compose | Kubernetes (awareness) |
| Version control | Git, GitHub/GitLab, pull requests | Bitbucket |
| Reporting | Playwright HTML, JUnit XML, Allure, Extent | ReportPortal |
| Test management | Jira, Xray/Zephyr or TestRail | qTest, Azure Test Plans |
| Performance | JMeter or k6, Lighthouse | Gatling, Locust |
| Security | Browser DevTools, OWASP ZAP basics | Burp Suite, Snyk |
| Accessibility | axe (DevTools + @axe-core/playwright), Lighthouse | WAVE, NVDA screen reader |
| Cross-browser cloud | BrowserStack or LambdaTest | Sauce Labs |
| Debugging network | Chrome DevTools Network, HAR files | Charles Proxy, Fiddler |
| Mocking | Playwright `page.route`, WireMock | Mockoon, MSW |
| Test data | Faker, API set-up, SQL | Test data factories |
| Code quality | ESLint, Prettier, SonarQube | Husky pre-commit hooks |
| Logs/monitoring | Reading server logs, Kibana or Grafana dashboards | Sentry, Datadog |
| Visual testing | Playwright `toHaveScreenshot` | Percy, Applitools |
| Collaboration | Confluence, Slack/Teams | Miro |

## 6D.2 Allure reports (very common in Indian companies)

**Playwright:**

```bash
npm i -D allure-playwright allure-commandline
```

```typescript
// playwright.config.ts
reporter: [['html'], ['allure-playwright', { resultsDir: 'allure-results' }]],
```

```bash
npx playwright test
npx allure generate allure-results --clean -o allure-report
npx allure open allure-report
```

**Java (TestNG/Cucumber):** add the `allure-testng` or `allure-cucumber7-jvm` dependency; results go to `target/allure-results`; Jenkins Allure plugin shows the report per build.

**What Allure shows:** pass/fail trends, steps, attachments (screenshots, logs), categories of failures, retries/flaky marks, execution timeline, environment info.

## 6D.3 Postman + Newman in CI

```bash
npm i -g newman newman-reporter-htmlextra
newman run Shop.postman_collection.json -e qa.postman_environment.json \
  -r cli,htmlextra,junit --reporter-junit-export results/newman.xml
```

Jenkins/GitHub Actions run this command and publish `newman.xml` as test results. Export collections and environments from Postman and keep them in Git (no real secrets in the environment file – use CI variables).

## 6D.4 Browser DevTools – a tester's best friend

| Tab | Use |
|---|---|
| Elements | Inspect locators, attributes, hidden elements, shadow DOM |
| Console | JavaScript errors, `console.log` from the app; run JS |
| Network | Requests/responses, status codes, payloads, headers, timings; copy as cURL; **save HAR** for bug reports |
| Application | Cookies (HttpOnly/Secure flags), localStorage, sessionStorage, service workers |
| Lighthouse | Performance, accessibility, SEO, best-practice scores |
| Performance | Recording of page load / interaction; long tasks |
| Device toolbar | Mobile viewports, throttling (slow 3G), offline |

**HAR in Playwright:** record network for debugging, or replay it to mock:

```typescript
const context = await browser.newContext({ recordHar: { path: 'network.har' } });
// replay recorded responses instead of hitting the server:
await page.routeFromHAR('network.har', { url: '**/api/**', update: false });
```

## 6D.5 Proxies: Charles / Fiddler

Sit between the app (browser or **mobile app**) and the server to: view HTTPS traffic from phones, edit requests/responses on the fly (map local/rewrite), throttle bandwidth, simulate errors. Set the phone's Wi-Fi proxy to your PC and install the proxy's certificate on the device.

## 6D.6 Security testing tools

| Tool | Use |
|---|---|
| OWASP ZAP | Free scanner: passive scan while you browse, active scan, baseline scan in CI |
| Burp Suite (Community) | Intercept and modify requests manually (IDOR, auth tests) |
| Snyk / npm audit / OWASP Dependency-Check | Find vulnerable libraries |
| securityheaders.com / Mozilla Observatory | Check security headers quickly |

ZAP baseline scan in CI (only against systems you are allowed to scan):

```bash
docker run --rm -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://qa.example.com -r zap-report.html
```

## 6D.7 Code quality: SonarQube and pre-commit hooks

- **SonarQube** scans code for bugs, code smells, duplication, security hotspots and test coverage; a **quality gate** can fail the pipeline. Test code can be scanned too.
- **Husky + lint-staged** run ESLint/Prettier automatically before each commit:

```bash
npm i -D husky lint-staged
npx husky init
echo "npx lint-staged" > .husky/pre-commit
```

```json
"lint-staged": { "*.ts": ["eslint --fix", "prettier --write"] }
```

## 6D.8 Test data generation with Faker

```typescript
import { faker } from '@faker-js/faker';     // npm i -D @faker-js/faker

const user = {
  firstName: faker.person.firstName(),
  lastName: faker.person.lastName(),
  email: faker.internet.email({ provider: 'example.com' }),
  phone: faker.phone.number(),
  address: faker.location.streetAddress(),
  zip: faker.location.zipCode(),
  company: faker.company.name(),
  password: faker.internet.password({ length: 12 }),
};
faker.seed(42);   // same "random" data every run – reproducible failures
```

## 6D.9 Mock servers

| Tool | When |
|---|---|
| Playwright `page.route` | Mock APIs for a single UI test (Part 4.18) |
| WireMock | Shared mock server for many tests/teams; stub files in Git; runs in Docker |
| Mockoon | GUI to design mocks quickly; CLI for CI |
| MSW (Mock Service Worker) | Front-end developers' mocks in the browser |

```json
// WireMock stub: mappings/payment-declined.json
{
  "request":  { "method": "POST", "url": "/payments" },
  "response": { "status": 402, "jsonBody": { "error": "card_declined" } }
}
```

## 6D.10 Logs and monitoring for root-cause analysis

- **Server logs:** ask for access to the app logs (Kibana/ELK, Grafana Loki, CloudWatch). Search by time, request ID or user ID when a test fails – find the real exception.
- **Error tracking:** Sentry/Crashlytics show front-end/mobile crashes with stack traces and affected users.
- **Dashboards:** Grafana/Datadog show response times and error rates – useful during performance tests.
- In bug reports, include the **request ID / correlation ID** from response headers so developers find the log line instantly.

## 6D.11 Node version management and package hygiene

- **nvm-windows / nvm / fnm**: switch Node versions per project (`nvm use 24`).
- `npm outdated` – which packages have updates; `npm audit` – known vulnerabilities.
- Pin Playwright version in CI image and `package.json` together.

## 6D.12 Tool interview questions

| Question | Answer |
|---|---|
| Which reporting do you use? | Playwright HTML for debugging (traces), JUnit XML for CI trends, Allure for stakeholders. |
| How do you run Postman collections in CI? | Newman with an environment file and JUnit/HTML reporters; secrets from CI variables. |
| How do you capture network traffic from a mobile app? | Charles/Fiddler proxy with the device's Wi-Fi proxy and installed certificate. |
| What is a HAR file? | A JSON log of all network requests/responses in a session; attach to bugs or replay to mock. |
| How do you check for vulnerable dependencies? | `npm audit`, Snyk, OWASP Dependency-Check in CI. |
| What is SonarQube used for? | Static analysis and quality gates: bugs, code smells, coverage, security hotspots. |
| How do you generate realistic test data? | Faker with a seed for reproducibility, API set-up for state, SQL for verification. |
| When would you use WireMock instead of page.route? | When many tests/teams need the same stable mock, or when the backend (not the browser) calls the third party. |
| How do you find the root cause of a 500 error? | Note time and request ID, search server logs (Kibana/Grafana), read the stack trace, reproduce with the same payload. |
