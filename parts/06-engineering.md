# Part 6 – Git, CI/CD, Docker, SQL, Linux (Week 8)

## 6.1 Git – concepts

| Term | Meaning |
|---|---|
| Repository | Project folder tracked by Git |
| Commit | A saved snapshot with a message |
| Branch | An independent line of work |
| Remote | Copy on GitHub (`origin`) |
| Clone | Copy a remote repo to your PC |
| Pull request (PR) | Ask to merge your branch; teammates review it |
| Merge | Combine branches, keeping both histories |
| Rebase | Replay your commits on top of another branch (linear history) |
| Conflict | Two changes to the same lines; you decide the result |
| HEAD | The commit you are currently on |
| Staging area | Changes chosen for the next commit (`git add`) |

## 6.2 Git – commands you must know

| Command | What it does |
|---|---|
| `git status` | What changed? |
| `git diff` | Show changes line by line |
| `git add file` / `git add .` | Stage changes |
| `git commit -m "message"` | Save a snapshot |
| `git log --oneline --graph` | History |
| `git switch -c feature/login` | Create and move to a branch |
| `git switch main` | Move to main |
| `git pull` | Get latest from GitHub |
| `git push -u origin feature/login` | Upload your branch |
| `git merge main` | Bring main's changes into your branch |
| `git rebase main` | Replay your commits on top of main |
| `git stash` / `git stash pop` | Park unfinished work / bring it back |
| `git restore file` | Discard local changes to a file |
| `git restore --staged file` | Unstage |
| `git revert <sha>` | Undo a commit with a new commit (safe on shared branches) |
| `git reset --soft HEAD~1` | Undo last commit, keep changes |
| `git cherry-pick <sha>` | Copy one commit to the current branch |
| `git tag v1.0` | Mark a release |
| `git blame file` | Who changed each line |
| `git clone <url>` | Copy a repo |

**Team workflow:** pull main → create a branch → commit small changes → push → open a PR → CI runs tests → review → merge.

**Resolving a conflict:** Git marks the file:

```text
<<<<<<< HEAD
const timeout = 5000;
=======
const timeout = 10000;
>>>>>>> feature/slow-network
```

Edit the file to keep the right version, delete the markers, `git add file`, then `git commit` (or `git rebase --continue`).

**Interview Q – merge vs rebase:** merge keeps the full history with a merge commit; rebase makes history linear by rewriting your commits. Never rebase a shared branch others are using.

## 6.3 CI/CD

- **CI (Continuous Integration):** every push/PR automatically builds the code and runs tests.
- **CD (Continuous Delivery/Deployment):** passing builds are automatically deployed to staging or production.
- **Where tests fit:** unit tests on every commit → API tests → UI smoke tests on every PR → full regression nightly → smoke after deployment.

**GitHub Actions – parts of a workflow:**

| Part | Meaning |
|---|---|
| `on` | When it runs: push, pull_request, schedule (cron), workflow_dispatch (manual) |
| `jobs` | Groups of steps; run in parallel unless `needs:` |
| `runs-on` | Machine type, e.g. `ubuntu-latest` |
| `steps` | Commands (`run:`) or reusable actions (`uses:`) |
| `secrets` | Encrypted values: `${{ secrets.API_KEY }}` |
| `matrix` | Run the same job with different values (browsers, Node versions) |
| `artifacts` | Files kept after the run (reports, screenshots) |

```yaml
name: tests
on:
  push: { branches: [main] }
  pull_request:
  schedule: [{ cron: '30 3 * * 1-5' }]   # weekdays 09:00 IST
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix: { project: [chromium, webkit, api] }
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-node@v5
        with: { node-version: 24, cache: npm }
      - run: npm ci
      - run: npx playwright install --with-deps
      - run: npx playwright test --project=${{ matrix.project }}
      - uses: actions/upload-artifact@v6
        if: ${{ !cancelled() }}
        with: { name: report-${{ matrix.project }}, path: playwright-report/ }
```

**Jenkins in one paragraph:** a `Jenkinsfile` in the repo defines a pipeline with stages, for example `checkout → install → test → publish report`. Jobs run on Jenkins agents; plugins publish JUnit/HTML/Allure reports; triggers can be a webhook (on push) or a schedule.

```groovy
pipeline {
  agent any
  stages {
    stage('Install') { steps { sh 'npm ci && npx playwright install --with-deps' } }
    stage('Test')    { steps { sh 'npx playwright test' } }
  }
  post { always { junit 'results.xml' } }
}
```

## 6.4 Docker basics

| Term | Meaning |
|---|---|
| Image | Packaged app + everything it needs (a template) |
| Container | A running instance of an image |
| Dockerfile | Recipe to build an image |
| Registry | Where images are stored (Docker Hub) |
| Volume | Persistent data outside the container |
| docker compose | Run several containers together (app + database) |

| Command | What it does |
|---|---|
| `docker run -d -p 8080:80 nginx` | Run nginx in background, open on localhost:8080 |
| `docker ps` / `docker ps -a` | Running / all containers |
| `docker logs <id>` | Container output |
| `docker exec -it <id> sh` | Shell inside the container |
| `docker stop <id>` / `docker rm <id>` | Stop / remove |
| `docker images` | List images |
| `docker build -t myapp .` | Build image from Dockerfile |
| `docker compose up -d` / `down` | Start / stop all services |

Run Playwright tests in the official image (same environment everywhere):

```bash
docker run --rm -v "$PWD":/work -w /work mcr.microsoft.com/playwright:v1.64.1-noble npx playwright test
```

## 6.5 SQL for testers

Practice table `employees(id, name, dept, salary, manager_id, joined)` and `departments(id, name)`.

```sql
-- basics
SELECT name, salary FROM employees WHERE dept = 'QA' ORDER BY salary DESC LIMIT 5;
SELECT DISTINCT dept FROM employees;
SELECT * FROM employees WHERE name LIKE 'A%' AND salary BETWEEN 30000 AND 60000;
SELECT * FROM employees WHERE manager_id IS NULL;
SELECT * FROM employees WHERE dept IN ('QA', 'Dev');

-- aggregates
SELECT dept, COUNT(*) AS people, AVG(salary) AS avg_sal, MAX(salary) AS top
FROM employees GROUP BY dept HAVING COUNT(*) > 3;

-- joins
SELECT e.name, d.name AS dept FROM employees e INNER JOIN departments d ON d.id = e.dept_id;  -- only matches
SELECT d.name, e.name FROM departments d LEFT JOIN employees e ON e.dept_id = d.id;          -- all departments
SELECT e.name AS employee, m.name AS manager FROM employees e LEFT JOIN employees m ON m.id = e.manager_id; -- self join

-- classic interview queries
SELECT MAX(salary) FROM employees WHERE salary < (SELECT MAX(salary) FROM employees);  -- 2nd highest
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;                  -- duplicates
SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.id WHERE o.id IS NULL; -- no orders
SELECT dept, name, salary FROM (
  SELECT dept, name, salary, DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC) r FROM employees
) t WHERE r = 1;                                                                       -- top earner per dept

-- changing data
INSERT INTO employees (name, dept, salary) VALUES ('Asha', 'QA', 50000);
UPDATE employees SET salary = salary * 1.1 WHERE dept = 'QA';
DELETE FROM employees WHERE id = 42;
```

| Join | Returns |
|---|---|
| INNER | Only rows that match in both tables |
| LEFT | All rows from left + matches (NULL if none) |
| RIGHT | All rows from right + matches |
| FULL | All rows from both |

**WHERE vs HAVING:** WHERE filters rows before grouping; HAVING filters groups after `GROUP BY`. **DELETE vs TRUNCATE vs DROP:** delete removes chosen rows (can rollback), truncate empties the table fast, drop removes the table itself.

**How testers use SQL:** verify the UI/API saved the right data, set up/clean test data, find duplicates or orphan records, check reports against raw data.

## 6.6 Linux commands (servers, CI logs)

| Command | Purpose |
|---|---|
| `ls -la`, `cd`, `pwd` | Navigate |
| `cat`, `less`, `head -n 20`, `tail -f app.log` | Read files / follow logs |
| `grep -i "error" app.log` | Search text |
| `grep -c "500" access.log` | Count matches |
| `find . -name "*.log"` | Find files |
| `cp`, `mv`, `rm`, `mkdir -p` | Manage files |
| `chmod +x run.sh` | Make executable |
| `ps aux`, `top`, `kill <pid>` | Processes |
| `df -h`, `du -sh *`, `free -h` | Disk / memory |
| `curl -i https://api.example.com/health` | Call an API |
| `ssh user@host` | Connect to a server |
| `export BASE_URL=...` / `echo $BASE_URL` | Environment variables |
| `cat app.log` + pipe + `grep 500` | Pipe: send one command's output into the next (the vertical-bar key) |
