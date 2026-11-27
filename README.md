# SDET Job-Ready Notes

A printable study book for manual / AI-assisted testers who want to become SDETs who can write and own test automation themselves: a **16-week roadmap**, notes with runnable sample programs, and interview preparation.

**[Download the PDF](SDET-JobReady-Notes.pdf)** (A4, about 118 pages): print it, practise, tick the boxes.

## What's inside

| Part | Topic |
|---|---|
| 1 | 16-week roadmap with week-by-week checklists and phase checks |
| 2 | Setting up your machine (Node, VS Code, Git, Java, Maven) |
| 3, 3B | TypeScript from zero, plus npm, tsconfig, regex, debugging, ESLint |
| 4, 4B | Playwright + TypeScript: locators, assertions, page objects, fixtures, API testing, mocking, traces, auth, advanced patterns |
| 5, 5B | HTTP and REST; API testing manual (Swagger, Postman, curl, test cases) and automated (Playwright framework, zod schemas, RestAssured, GraphQL, contract testing, security and performance checks) |
| 6, 6B, 6C, 6D | Git, CI/CD with GitHub Actions and Jenkins, Docker use cases for testers, tool map (Allure, Newman, DevTools, ZAP, SonarQube, WireMock) |
| 7, 7B | Java + Selenium + TestNG + Cucumber, mobile testing with Appium and adb |
| 8 | QA theory: test design techniques, test plans, bug life cycle, Jira, performance basics |
| 9 | Coding problems for SDET interviews (30 problems, solutions in the appendix) |
| 10 | Testing AI/LLM features: golden datasets, promptfoo, DeepEval, prompt injection |
| 11, 12 | Technical interview Q&A and HR / behavioural round with model answers |
| 13, 14 | Job search plan, resume template, LinkedIn templates, learning resources |
| Appendix | Solutions, cheat sheets, progress trackers |

## Build it yourself

The book is written as Markdown in [`parts/`](parts). `build.py` joins the parts, checks every table and renders the PDF with ReportLab.

```bash
pip install -r requirements.txt
python build.py
```

GitHub Actions rebuilds the PDF on every change to `parts/` and attaches it as a build artifact.

## How to use it

1. Follow the roadmap in Part 1, one week at a time.
2. Type every sample program yourself; don't copy-paste.
3. Use AI as a tutor (ask for hints and reviews), not as a typist.
4. Publish what you build on GitHub as you go.

## Licence

Text and code are released under the [MIT Licence](LICENSE). Corrections are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).
