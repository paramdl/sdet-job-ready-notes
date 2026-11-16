# Part 6B – Jenkins & CI/CD in Depth (Week 8)

Many Indian companies still run their test automation on **Jenkins**. Expect questions like "How do your tests run in Jenkins?", "What is a Jenkinsfile?", "How do you trigger tests after a deployment?"

## 6B.1 Where tests run in a CI/CD pipeline

```text
Developer pushes code / opens PR
        |
        v
[Build] compile, install dependencies
        |
        v
[Unit tests] fast, run by developers' suite
        |
        v
[Static checks] lint, type-check, SonarQube code quality, dependency scan
        |
        v
[Deploy to QA / staging]
        |
        v
[API tests] -> [UI smoke tests]        <- automation runs here on every merge
        |
        v
[Full regression]  nightly or before release
        |
        v
[Manual approval / release gate]
        |
        v
[Deploy to production] -> [Production smoke (read-only checks)] -> [Monitoring]
```

| Term | Meaning |
|---|---|
| Continuous Integration | Merge often; every change is built and tested automatically |
| Continuous Delivery | Every passing build is ready to release; release is a button click |
| Continuous Deployment | Every passing build goes to production automatically |
| Pipeline | The sequence of automated stages |
| Quality gate | A rule that stops the pipeline (e.g. tests fail, coverage < 80%, critical bug) |
| Artifact | A file produced by the pipeline (build, report, screenshots) |
| Environment | dev, QA, staging/UAT, production |

## 6B.2 Jenkins concepts

| Term | Meaning |
|---|---|
| Jenkins controller (master) | The server with the web UI that schedules jobs |
| Agent (node/slave) | A machine that actually runs the builds (Linux, Windows, Docker) |
| Executor | A slot on an agent to run one build at a time |
| Job / project | A configured task |
| Freestyle job | Configured with UI forms – simple, not version-controlled |
| Pipeline job | Defined as code in a `Jenkinsfile` – **preferred** |
| Multibranch pipeline | Auto-creates a pipeline for every branch/PR that has a Jenkinsfile |
| Build | One run of a job, with a number (#42) and console log |
| Workspace | Folder on the agent where the code is checked out |
| Plugin | Adds features (Git, HTML Publisher, JUnit, Allure, Slack, Docker) |
| Credentials | Stored secrets (passwords, tokens, SSH keys) used by jobs safely |
| Trigger | What starts a build: webhook, cron schedule, upstream job, manual |
| Parameters | Inputs when starting a build (environment, browser, tags) |

## 6B.3 Install Jenkins quickly (with Docker)

```bash
docker run -d --name jenkins -p 8080:8080 -p 50000:50000 -v jenkins_home:/var/jenkins_home jenkins/jenkins:lts
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword   # first-login password
# open http://localhost:8080 -> install suggested plugins -> create admin user
```

Plugins to add: **Pipeline**, **Git**, **NodeJS**, **HTML Publisher**, **JUnit**, **Allure**, **Email Extension**, **Slack Notification**, **Docker Pipeline**, **Credentials Binding**.

## 6B.4 Declarative Jenkinsfile for Playwright (explained line by line)

```groovy
pipeline {
    agent any                                   // run on any available agent

    parameters {                                // inputs shown on "Build with Parameters"
        choice(name: 'ENV', choices: ['qa', 'staging'], description: 'Target environment')
        choice(name: 'SUITE', choices: ['@smoke', '@regression'], description: 'Test tag')
        string(name: 'WORKERS', defaultValue: '4', description: 'Parallel workers')
    }

    triggers {
        cron('H 2 * * 1-5')                     // nightly on weekdays (~2 AM)
        // githubPush()                         // or run on every push via webhook
    }

    options {
        timeout(time: 60, unit: 'MINUTES')      // kill hung builds
        buildDiscarder(logRotator(numToKeepStr: '20'))
        disableConcurrentBuilds()
    }

    environment {
        BASE_URL = "https://${params.ENV}.example.com"
        APP_CREDS = credentials('app-test-user')   // creates APP_CREDS_USR and APP_CREDS_PSW (masked in logs)
        CI = 'true'
    }
    // ...continued below: stages and post actions
```

The second half of the same Jenkinsfile:

```groovy
    stages {
        stage('Checkout') {
            steps { checkout scm }               // code from the repo that holds this Jenkinsfile
        }
        stage('Install') {
            steps {
                sh 'npm ci'
                sh 'npx playwright install --with-deps chromium'
            }
        }
        stage('API tests') {
            steps { sh 'npx playwright test --project=api --reporter=junit,html' }
        }
        stage('UI tests') {
            steps {
                sh "npx playwright test --project=chromium --grep '${params.SUITE}' --workers=${params.WORKERS}"
            }
        }
    }

    post {                                       // runs after all stages
        always {
            junit 'results.xml'                  // test trend graphs in Jenkins
            publishHTML(target: [reportDir: 'playwright-report', reportFiles: 'index.html',
                                 reportName: 'Playwright Report', keepAll: true, alwaysLinkToLastBuild: true])
            archiveArtifacts artifacts: 'test-results/**', allowEmptyArchive: true   // traces, screenshots
        }
        failure {
            emailext subject: "FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                     body: "Report: ${env.BUILD_URL}Playwright_20Report/", to: 'qa-team@example.com'
            // slackSend channel: '#qa-alerts', message: "Tests failed: ${env.BUILD_URL}"
        }
        success { echo 'All tests passed' }
    }
}
```

For the JUnit file, set in `playwright.config.ts`: `reporter: [['html'], ['junit', { outputFile: 'results.xml' }]]`.

## 6B.5 Jenkinsfile for Java Selenium (Maven + TestNG/Cucumber)

```groovy
pipeline {
    agent { label 'linux' }
    tools { maven 'Maven-3.9'; jdk 'JDK-21' }      // names configured in Manage Jenkins -> Tools
    parameters {
        choice(name: 'BROWSER', choices: ['chrome', 'firefox', 'edge'])
        string(name: 'TAGS', defaultValue: '@smoke')
    }
    stages {
        stage('Test') {
            steps {
                sh "mvn clean test -Dbrowser=${params.BROWSER} -Dheadless=true -Dcucumber.filter.tags='${params.TAGS}'"
            }
        }
    }
    post {
        always {
            junit 'target/surefire-reports/*.xml'
            allure includeProperties: false, results: [[path: 'target/allure-results']]
        }
    }
}
```

## 6B.6 Parallel stages and matrix (cross-browser)

```groovy
stage('Cross-browser') {
    parallel {
        stage('Chromium') { steps { sh 'npx playwright test --project=chromium' } }
        stage('WebKit')   { steps { sh 'npx playwright test --project=webkit' } }
        stage('API')      { steps { sh 'npx playwright test --project=api' } }
    }
}

// or a matrix
matrix {
    axes { axis { name 'BROWSER'; values 'chromium', 'firefox', 'webkit' } }
    stages { stage('Run') { steps { sh "npx playwright test --project=${BROWSER}" } } }
}
```

## 6B.7 Running tests inside a Docker agent (clean, same every time)

```groovy
pipeline {
    agent {
        docker {
            image 'mcr.microsoft.com/playwright:v1.64.1-noble'   // browsers + dependencies pre-installed
            args '--ipc=host'
        }
    }
    stages {
        stage('Test') { steps { sh 'npm ci && npx playwright test' } }
    }
}
```

Why: no need to install browsers on the Jenkins machine; every run uses the exact same environment.

## 6B.8 Triggers – how tests start

| Trigger | How |
|---|---|
| On every push / PR | GitHub/GitLab **webhook** → Jenkins (`githubPush()` or multibranch pipeline) |
| Nightly regression | `cron('H 2 * * *')` |
| After deployment | Deploy job calls the test job: `build job: 'ui-tests', parameters: [string(name: 'ENV', value: 'staging')]` |
| Manual | "Build with Parameters" button |
| Poll SCM | `pollSCM('H/5 * * * *')` – checks repo every 5 min (webhooks are better) |

**Cron format:** `MINUTE HOUR DAY-OF-MONTH MONTH DAY-OF-WEEK`; `H` lets Jenkins spread load. `H 2 * * 1-5` = around 2 AM Monday–Friday.

## 6B.9 Credentials and secrets

- Store in **Manage Jenkins → Credentials** (username/password, secret text, SSH key, secret file).
- Use with `credentials('id')` in `environment` or `withCredentials([...]) { }` – values are masked in logs.
- Never echo secrets, never put them in the Jenkinsfile or repo.

```groovy
withCredentials([string(credentialsId: 'api-token', variable: 'API_TOKEN')]) {
    sh 'npx playwright test --project=api'      // tests read process.env.API_TOKEN
}
```

## 6B.10 Freestyle job (older style, still common)

1. New Item → Freestyle project.
2. Source Code Management → Git → repo URL + credentials + branch.
3. Build Triggers → "Build periodically" (cron) or "GitHub hook trigger".
4. Build Environment → "Delete workspace before build starts".
5. Build Steps → "Execute shell" / "Execute Windows batch command": `npm ci && npx playwright test`.
6. Post-build Actions → Publish JUnit test result report, Publish HTML reports, E-mail notification.

**Freestyle vs Pipeline:** freestyle is clicked together in the UI (hard to review and version); pipeline is code in Git (reviewable, reusable, supports stages, parallel, Docker).

## 6B.11 Other CI tools – same ideas, different syntax

**GitLab CI (`.gitlab-ci.yml`):**

```yaml
stages: [test]
ui_tests:
  stage: test
  image: mcr.microsoft.com/playwright:v1.64.1-noble
  script:
    - npm ci
    - npx playwright test
  artifacts:
    when: always
    paths: [playwright-report/]
    reports: { junit: results.xml }
```

**Azure DevOps (`azure-pipelines.yml`):** `trigger`, `pool: vmImage: ubuntu-latest`, `steps: - script: npm ci`, `PublishTestResults@2` task for JUnit.

**GitHub Actions:** covered in Part 6.3 and Part 4.24.

| | Jenkins | GitHub Actions | GitLab CI |
|---|---|---|---|
| Hosting | Self-hosted server | GitHub-hosted runners (or self-hosted) | GitLab runners |
| Config | Jenkinsfile (Groovy) | YAML in `.github/workflows` | `.gitlab-ci.yml` |
| Plugins | 1,800+ plugins | Marketplace actions | Built-in features |
| Best for | Complex enterprise pipelines, on-premise | Projects on GitHub | Projects on GitLab |

## 6B.12 Debugging a failed Jenkins build

1. Open the build → **Console Output**; search for the first error (`FAIL`, `Error:`).
2. Open the **Test Result** (JUnit) page – which tests failed, history across builds (flaky?).
3. Open the **Playwright/Allure report** and the archived traces/screenshots.
4. Check whether it's environment (site down, wrong URL, expired credentials), data, or a real bug.
5. Re-run with parameters (single test, headed agent) or reproduce locally with the same `BASE_URL`.
6. If the agent is the problem (disk full, missing browser), use a Docker agent.

## 6B.13 Jenkins / CI interview questions

| Question | Answer |
|---|---|
| What is Jenkins? | Open-source automation server for building, testing and deploying software via jobs/pipelines. |
| What is a Jenkinsfile? | Pipeline-as-code file in the repo defining stages, steps, triggers and post actions. |
| Declarative vs scripted pipeline? | Declarative has a fixed, readable structure (`pipeline { stages { } }`); scripted is flexible Groovy (`node { }`). Declarative is preferred. |
| How do you trigger tests after deployment? | The deploy pipeline calls the test job (`build job:`) with the environment parameter, or a webhook. |
| How do you run tests in parallel in Jenkins? | `parallel` stages / `matrix`, multiple agents, plus framework-level workers or sharding. |
| How do you store secrets? | Jenkins Credentials, injected with `credentials()` / `withCredentials`; masked in logs. |
| How do you publish reports? | JUnit plugin for trends, HTML Publisher for Playwright report, Allure plugin; archive screenshots/traces. |
| What is a webhook? | The repo sends an HTTP call to Jenkins on push/PR so the build starts immediately. |
| Master vs agent? | Controller schedules and shows the UI; agents execute builds. |
| What is `post` in a pipeline? | Actions after stages: `always`, `success`, `failure`, `unstable`, `changed`. |
| How do you notify the team? | Email Extension or Slack plugin in `post { failure { } }`. |
| What is a multibranch pipeline? | Jenkins scans the repo and creates a pipeline for each branch/PR with a Jenkinsfile. |
| Build vs release vs deploy? | Build creates artifacts; release marks a version ready; deploy installs it to an environment. |
| How do you handle flaky tests in CI? | Retries in CI only, track flaky history in JUnit trends, quarantine with tags, fix root causes. |
