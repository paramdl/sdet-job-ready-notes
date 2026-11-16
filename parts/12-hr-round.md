# Part 12 – HR & Behavioural Round: Questions and Model Answers

**How to use:** read each model answer, then write your own version in your words. Answers should be 45–90 seconds. Be honest, positive, specific. Never criticise your current employer.

## 12.1 The STAR method (for "tell me about a time…" questions)

| Letter | Meaning | Share of answer |
|---|---|---|
| S – Situation | Context in one or two sentences | 15% |
| T – Task | What you had to achieve | 10% |
| A – Action | What **you** did (use "I", not "we") | 60% |
| R – Result | Outcome, with a number if possible + what you learned | 15% |

## 12.2 Four example stories (replace with your own) (use in many questions)

1. **Critical security bug:** unauthenticated API exposing user balances and dates of birth.
2. **Fix verification:** retest showed only 1 of 26 "fixed" bugs actually fixed – release stopped.
3. **Root cause:** a page crashed with 500 because a CMS field stored curly quotes and broke JSON parsing.
4. **Automation initiative:** built a reusable Playwright framework and build-verification checks that sped up testing of new installs.

## 12.3 Questions and model answers

> The four stories in 12.2 are examples of the kind of story that works. Replace them, and the other examples below (a missed bug, a disagreement, a process change, feedback) are templates: replace them with real events from your own experience. Never tell an invented story – interviewers ask follow-up questions.

**1. Tell me about yourself.**
> "I'm a Senior Test Engineer with over four years of experience. I started with software testing training and an internship where I worked on testing and DevOps basics, then joined my current company as a QA Engineer and was promoted to Senior Test Engineer this year. I test web platforms, admin panels, APIs and Android apps for creator, marketplace and e-learning products. My strengths are finding high-impact bugs, especially security and data issues, and building automation with Playwright and TypeScript. I'm now looking for an SDET role where automation and product quality are central."

**2. Why are you looking for a change?**
> "I've learned a lot in my current role and grew into a senior position. I now want to work more deeply on test automation and engineering for one product, at a scale where quality engineering is a core part of how the team works. This role matches that direction."

**3. Why do you want to join our company?**
> "I looked at your product and [mention something specific – a feature, scale, engineering blog]. You're investing in [automation / quality / AI], and the role asks for Playwright, API testing and CI, which is exactly what I want to grow in. I think my bug-finding experience and automation skills can add value quickly."
**Tip:** Always research the company first: product, customers, recent news, tech stack from job post.
**4. What are your strengths?**
> "First, finding bugs that matter – I look beyond the happy path, at security, data and edge cases; for example I found an API leaking users' personal data without login. Second, clear communication – my bug reports have exact steps, evidence and impact so developers fix them fast. Third, I learn quickly – I moved from manual testing into Playwright and API automation and now AI testing."

**5. What is your weakness?**
> "Earlier in my career I relied a lot on tools and AI assistants to write automation code, and I realised I needed stronger coding fundamentals of my own. For the last few months I've been practising TypeScript daily and rebuilding frameworks from scratch myself, and I can now write and debug tests independently. I'm continuing with problem-solving practice."
**Tip:** A real weakness + what you are doing about it. Never say "I'm a perfectionist".
**6. Where do you see yourself in 5 years?**
> "I see myself as a senior SDET or quality engineering lead – owning test strategy and automation for a product, mentoring juniors, and specialising in areas like API, security and AI testing."

**7. Tell me about a challenging bug you found.**
> STAR with story 1: "On a creator platform's mobile app (S), I was testing the API behind profiles (T). I noticed a profile endpoint returned data without a login token, so I tested it with different IDs and found it returned wallet balances and dates of birth of any user (A). I documented exact requests, responses and impact and marked it critical. It was fixed before release, and we added an auth check to our regression suite (R)."

**8. Tell me about a time you disagreed with a developer.**
> "A developer closed a bug as 'cannot reproduce'. Instead of arguing, I recorded a video, attached the API request/response and the exact data needed, and offered to reproduce it together. We found it only happened with a specific account type. It was fixed, and we agreed to include test data details in future bug reports. I learned that evidence resolves disagreements faster than opinions."

**9. Tell me about a time you missed a bug / made a mistake.**
> "Once a bug in a less-used admin report reached production because I'd prioritised main user flows and didn't cover that report in regression. I owned it, helped reproduce and verify the fix quickly, and then added that area to our regression checklist and a smoke check for reports. Since then I review changed areas with developers before deciding regression scope."

**10. How do you handle tight deadlines / pressure?**
> "I prioritise by risk: critical user journeys and changed areas first, then the rest. I communicate early about what will and won't be covered, so stakeholders can decide. For example, when a release was pulled in by two days, I focused on payment and login flows, automated a smoke run, and listed the untested areas clearly in the sign-off."

**11. Describe a time you showed ownership / went beyond your role.**
> STAR with story 2: "During a fix-verification pass, I didn't just check the items developers marked fixed; I retested each one thoroughly. Only 1 of 26 was actually fixed. I shared a clear table with evidence, which stopped a release that would have shipped known issues, and the team added verification steps before marking bugs fixed."

**12. How do you prioritise your work?**
> "By impact and urgency: blockers and critical bugs first, then features in the current sprint, then automation and improvements. I keep the team updated in stand-up and ask the product owner when priorities conflict."

**13. How do you keep your skills up to date?**
> "I follow a structured learning plan: daily coding practice in TypeScript, Playwright documentation and release notes, and hands-on projects I publish on GitHub. Recently I've been learning LLM testing with tools like promptfoo and DeepEval."

**14. Do you work better alone or in a team?**
> "Both. I'm comfortable owning a module independently, but I get the best results working closely with developers and product – clarifying requirements early and pairing on tricky bugs."

**15. How do you handle feedback / criticism?**
> "I see it as useful information. When my lead said my early bug reports were too long, I started using a fixed template with a one-line summary and impact first. Developers found them faster to act on."

**16. What is your biggest achievement?**
> "Building a reusable automation framework with build-verification checks that let us validate each new client installation quickly and consistently, instead of repeating manual checks every time. It reduced repeated effort and caught setup issues early."

**17. Why should we hire you?**
> "I bring four years of hands-on QA across web, API and mobile, a proven record of finding serious bugs before release, and automation skills in Playwright, TypeScript and Selenium. I'm also building strength in AI testing, which is becoming important. I learn fast and take ownership, so I can contribute quickly and grow with the team."

**18. What is your current CTC / expected CTC?**
> Current: state it honestly if asked. Expected: "Based on the role, my skills and market research, I'm looking for around Rs X lakh. I'm open to discussing the overall package."
**Tip:** Research the band first. Don't anchor only on your current salary. See Part 13.
**19. What is your notice period? Can you join early?**
> "My notice period is [X] months. I'll try to get an early release and can discuss buyout if needed."

**20. Do you have other offers?**
> "I'm in process with a couple of companies, but this role is my preference because of [reason]." *(Be honest; never invent offers.)*

**21. Are you open to relocation / work from office / shifts?**
> Answer honestly with your preference; show flexibility where you can.

**22. Tell me about a time you learned something quickly.**
> "When I needed to test an AI chatbot feature, I had no LLM testing experience. In two weeks I learned the concepts – hallucination, prompt injection, golden datasets – built a small evaluation set and found that the bot could be tricked into revealing its instructions. That became a regular check."

**23. How do you handle repetitive work?**
> "I look for ways to automate it. For example, repeated install checks became an automated build-verification suite, which freed time for exploratory testing."

**24. Describe your ideal manager / team.**
> "A team that values quality as everyone's responsibility, gives clear priorities and honest feedback, and encourages learning and automation."

**25. What do you do if you can't finish a task on time?**
> "I flag it early, explain why and what's done, propose options – reduce scope, get help, or move the date – and agree on the plan with my lead."

**26. Tell me about a time you improved a process.**
> "Bug reports from our team varied a lot, so I proposed a template: title, environment, steps, expected/actual, evidence, impact. Developer back-and-forth dropped noticeably and reports became faster to triage."

**27. How do you use AI tools in your work?**
> "I use AI to learn faster, explore test ideas, and review code, and I always verify and understand the output – I'm responsible for the quality of my work. I also test AI features themselves, which needs different techniques like golden datasets and injection testing."

**28. Any gaps or concerns in your profile? (e.g. a non-computer-science degree)**
> "My degree is in [your field]. I moved into software testing through structured training and have built [N] years of hands-on QA experience since. The analytical, systematic thinking from engineering helps me design thorough tests."

**29. Do you have any questions for us?** (Always ask 2–3)
- "What does a typical sprint look like for QA here?"
- "How is automation run today – in CI on every PR, nightly?"
- "What would success look like in this role in the first 90 days?"
- "What are the biggest quality challenges the team faces right now?"
- "How do QA engineers grow here – SDET, lead, specialist paths?"

## 12.4 Do's and don'ts

| Do | Don't |
|---|---|
| Keep answers 45–90 seconds | Ramble for 5 minutes |
| Use specific examples and numbers | Speak only in generalities |
| Say "I" for your actions | Say "we" for everything |
| Be honest about gaps + what you're doing | Lie or exaggerate skills |
| Research the company | Ask "what does your company do?" |
| Stay positive about your employer | Criticise your manager or company |
| Prepare questions to ask | Say "No questions" |
| Join video calls 5 minutes early, test audio | Take calls in noisy places |

## 12.5 Last-day checklist before an interview

- [ ] Re-read the job description; match 3 of your stories to its requirements
- [ ] Practise intro (technical + HR versions) aloud twice
- [ ] Review your GitHub repo you will discuss; run it once
- [ ] Solve 2 easy coding problems to warm up
- [ ] Prepare salary range and notice period answer
- [ ] Prepare 3 questions to ask
- [ ] Laptop charged, good internet, quiet room, water
