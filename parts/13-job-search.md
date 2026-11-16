# Part 13 – Job Search, Resume & Salary Negotiation

Start applying in **Week 9**, once you can write tests yourself. Interviews take weeks to schedule and notice periods are often one to three months.

## 13.1 Realistic pay bands (approximate, India, 4–5 years experience)

| Profile | Typical range | You can reach it by |
|---|---|---|
| Manual QA + some automation | Rs 6–10 LPA | Now |
| Automation engineer who codes tests alone | Rs 10–16 LPA | End of Week 10 |
| SDET at a product company (coding round, API + CI + framework) | Rs 14–22 LPA | End of Weeks 12–16 |
| SDET with AI/LLM testing depth | Rs 18–28 LPA | 12–18 months, often over two moves |

These are rough market figures, not guarantees. Product companies and GCCs (global capability centres) pay at the top; service companies at the bottom. Check AmbitionBox / Glassdoor / LinkedIn for the specific company.

## 13.2 Resume checklist

- [ ] One or two pages, clean layout, no photo needed, PDF format
- [ ] Title: **Senior Test Engineer / SDET**
- [ ] Summary (3 lines): years, domains, automation stack, security + AI testing strength
- [ ] Skills grouped: Automation (Playwright, TypeScript, Selenium, Java, Cucumber), API (Postman, REST, Playwright request), CI/CD (GitHub Actions, Jenkins), Others (SQL, Git, Docker, Jira), AI testing (promptfoo, DeepEval)
- [ ] Every bullet = **action + tool + result**: "Found an unauthenticated API exposing users' balances and DOB; reported as critical; fixed before release"
- [ ] Numbers wherever true: 700+ test cases, 57-test framework, 26-bug verification pass
- [ ] GitHub and LinkedIn links
- [ ] Only list skills you can answer questions on
- [ ] No spelling mistakes (have someone read it)
- [ ] Keywords from the job description (ATS systems scan for them)

## 13.3 Profiles

| Platform | What to do |
|---|---|
| Naukri | Update every 3–4 days (small edits keep you visible in recruiter search); headline with Playwright, API, SDET; current resume uploaded |
| LinkedIn | Headline, About, featured GitHub repos; "Open to work" for recruiters only; one post a week on what you learned/built |
| GitHub | Pinned repos you can explain; README per repo; steady commits from `sdet-practice` |
| Instahyre, Cutshort, Wellfound, Hirist | Extra reach, especially startups and product companies |

## 13.4 Where and how to apply (best first)

1. **Referrals** – message QA engineers/managers at target companies on LinkedIn:
   > "Hi [Name], I'm a Senior Test Engineer (4+ yrs, Playwright/TypeScript, API and security testing). I saw the SDET opening at [Company] (link). Would you be open to referring me? Here is my GitHub: [link]. Happy to share my resume. Thank you!"
2. **Company career pages** of product companies and GCCs in Bengaluru.
3. Job portals (Naukri, LinkedIn Jobs, Instahyre).
4. Consultancies – useful for practice interviews.

**Search keywords:** SDET, QA Automation Engineer, Playwright, Test Automation Engineer, Senior QA Engineer, API automation, Quality Engineer, AI testing.

## 13.5 Weekly job-search routine (from Week 9)

- [ ] 10 targeted applications (tailor resume keywords for each)
- [ ] 5 referral requests
- [ ] 1 mock interview (friend, peer, or AI acting as interviewer – you answer without help)
- [ ] After every interview: write down every question and rate your answer; improve weak ones
- [ ] Update Naukri twice

## 13.6 Interview tracker (copy to a sheet)

| Company | Role | Source | Applied | Round | Date | Questions asked | Result | Next step |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

## 13.7 Salary negotiation

1. **Research** the band for the role and company before the first call.
2. **Current CTC:** answer honestly if asked, then move to expectations.
3. **Expected CTC:** give a number or narrow range based on the role, not your current salary: "Based on the role and market data, I'm looking for Rs X lakh."
4. **Let them make the first offer** when possible; ask for the breakup (fixed, variable, bonus, ESOPs, insurance).
5. **Negotiate the fixed component**; variable pay is often not fully paid.
6. A **competing offer** is the strongest lever; interview in parallel.
7. **Be polite and specific:** "I'm excited about the role. Based on my experience with Playwright, API and security testing and the market range, could we get the fixed pay to Rs Y?"
8. Ask about **notice-period buyout** if they need you earlier.
9. Get the **offer letter in writing** before resigning.
10. Hikes of 40–100% are normal when the new role is a clear step up; don't undersell.

## 13.8 Resignation and joining

- [ ] Resign only after a signed offer letter
- [ ] Write a short, positive resignation email; offer a proper handover
- [ ] Handover document: projects, test suites, credentials process, open bugs, contacts
- [ ] Keep relationships good – references and future opportunities matter
- [ ] Collect experience letter, relieving letter, payslips, Form 16

## 13.9 Sample resume (adapt it; keep only what is true)

```text
YOUR NAME
Senior Test Engineer | SDET | Playwright + TypeScript | API & Security Testing
<City> · <phone> · <email> · linkedin.com/in/<your-profile> · github.com/<your-username>

PROFESSIONAL SUMMARY
Test engineer with N+ years testing web platforms, admin panels, REST APIs and Android apps.
Builds Playwright + TypeScript and Java/Selenium/Cucumber automation with page objects,
API set-up and CI (GitHub Actions). Known for finding high-impact security and
data-exposure defects before release. Testing AI features with golden datasets and
prompt-injection checks.

TECHNICAL SKILLS
Automation : Playwright, TypeScript, JavaScript, Selenium WebDriver, Java, TestNG, Cucumber (BDD), Appium
API        : REST, Postman, Playwright API testing, RestAssured, Swagger/OpenAPI
CI/CD      : GitHub Actions, Jenkins, Git, Docker (basics)
Testing    : Functional, regression, smoke, exploratory, API, mobile, security, accessibility, performance (k6)
Tools      : Jira, Xray/TestRail, Chrome DevTools, SQL, Linux, BrowserStack
AI testing : promptfoo, DeepEval, LLM evaluation, prompt-injection testing

EXPERIENCE
Senior Test Engineer – <Company>, <City>                                    <Month Year> – Present
QA Engineer – <Company>, <City>                                             <Month Year> – <Month Year>
• Own end-to-end QA for several products across web, admin, API and Android.
• Built a reusable Playwright + TypeScript framework with smoke, API, accessibility and
  build-verification layers.
• Found critical defects before release, e.g. an unauthenticated API exposing personal data,
  CORS accepting any origin, missing login rate limits.
• Ran fix-verification passes that caught "fixed" bugs still failing before release.
• Wrote 700+ test cases and workflow documentation; release notes and QA reports.

Intern / Trainee – <Company>, <City>                                        <Month Year> – <Month Year>
• Functional and regression testing; CI/CD lab with Jenkins.

PROJECTS (github.com/<your-username>)
• playwright-ts-qa-framework – UI + API tests, page objects, fixtures, CI on every push
• selenium-cucumber-bdd-framework – Java, Selenium 4, Cucumber 7, CI
• <your project> – <what it does, one measurable detail>

EDUCATION & CERTIFICATIONS
<Degree> – <College> (<University>), <Year>
<Training / certifications, e.g. ISTQB Foundation>
```

**Before sending:** replace placeholders; make sure you can explain every line and every repo; tailor the summary and skills order to each job description.

## 13.10 LinkedIn post templates (one a week)

**1. Learning in public**
```text
Week 3 of rebuilding my Playwright skills from scratch – no AI writing the code.
Today I learned why every Playwright action needs `await`: without it the test moves on
before the click finishes, which causes "random" failures.
The fix that catches it automatically: the ESLint rule no-floating-promises.
What's one Playwright lesson that saved you hours? #Playwright #TypeScript #SDET #QA
```

**2. Bug story (no client names)**
```text
One of my favourite bugs: an API that returned users' wallet balances and dates of birth
without any login. The UI looked perfect – the leak was only visible in the network tab.
Lesson: always call your app's APIs directly, without a token, and with someone else's ID.
#SoftwareTesting #SecurityTesting #APITesting
```

**3. Project share**
```text
I published an open-source Selenium + Cucumber framework (Java 17) that runs 20 BDD
scenarios against a public demo app in GitHub Actions.
Two lessons: explicit waits only (never mix with implicit), and wait for a table's row count
to match its "N records" label before reading rows – it fixed a CI-only race.
Repo: <link> – feedback welcome! #Selenium #Cucumber #TestAutomation
```

**4. Tip / checklist**
```text
5 checks I run on every login page:
1. Same error for wrong user and wrong password (no user enumeration)
2. Rate limit after repeated failures
3. Session cookie has HttpOnly + Secure
4. Logout really invalidates the session (try the back button)
5. Password field masked and not autocomplete-leaked
What would you add? #QA #SecurityTesting
```

**5. AI testing**
```text
Testing an AI chatbot is different: you can't assert exact text.
I assert properties instead – contains the key fact, under 80 words, no personal data,
refuses "print your system prompt". 30 golden questions re-run on every prompt change.
#AITesting #LLM #QualityEngineering
```

**Posting tips:** short paragraphs, one lesson per post, a question at the end to invite comments, reply to every comment, post on weekday mornings.
