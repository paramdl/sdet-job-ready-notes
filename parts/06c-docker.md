# Part 6C – Docker for Testers: Real Use Cases (Week 8)

## 6C.1 Why testers use Docker

| Problem without Docker | Docker solution |
|---|---|
| "Works on my machine" – different browser/OS/Node versions | Run tests in the same image everywhere (laptop, Jenkins, GitHub Actions) |
| Installing browsers and dependencies on every CI agent | Use the official Playwright/Selenium image with everything pre-installed |
| Need a database or service to test against | Start Postgres/MySQL/Redis/MailHog in seconds, throw it away after |
| Need many browsers in parallel for Selenium | Selenium Grid in Docker Compose |
| Shared QA environment is broken or busy | Run the app + DB locally in containers |
| Need to fake a third-party API | Run a mock server (WireMock, Mockoon) in a container |
| Test data pollution | Fresh container = fresh database every run |

## 6C.2 Core concepts (recap)

| Term | Meaning |
|---|---|
| Image | Read-only template (OS + tools + app) |
| Container | Running instance of an image |
| Dockerfile | Recipe that builds an image |
| Registry | Image store – Docker Hub, GitHub Container Registry, company registry |
| Volume | Data that survives container restarts / shares files with your PC |
| Port mapping | `-p 8080:80` = your PC's port 8080 → container port 80 |
| Network | Containers in the same Compose network reach each other by service name |
| Docker Compose | YAML that starts several containers together |

## 6C.3 Use case 1 – Run Playwright tests in the official image

```bash
docker run --rm --ipc=host -v "$PWD":/work -w /work \
  -e BASE_URL=https://staging.example.com \
  mcr.microsoft.com/playwright:v1.64.1-noble \
  bash -c "npm ci && npx playwright test"
```

- `--rm` deletes the container afterwards; `-v` mounts your project; `-w` sets the working folder; `-e` passes environment variables.
- **Match the image version to your `@playwright/test` version.**
- Reports appear in your local folder because of the volume mount.

## 6C.4 Use case 2 – Your own test image (Dockerfile)

```dockerfile
# Dockerfile
FROM mcr.microsoft.com/playwright:v1.64.1-noble
WORKDIR /tests
COPY package*.json ./
RUN npm ci                      # cached layer: only re-runs when dependencies change
COPY . .
ENV CI=true
CMD ["npx", "playwright", "test"]
```

```bash
docker build -t my-tests:1.0 .
docker run --rm -e BASE_URL=https://qa.example.com -v "$PWD/playwright-report":/tests/playwright-report my-tests:1.0
```

`.dockerignore` (keep the image small and secrets out):

```text
node_modules
playwright-report
test-results
.env
.git
```

**Dockerfile instructions:** `FROM` (base image), `WORKDIR`, `COPY`, `RUN` (build-time command), `ENV`, `EXPOSE` (document a port), `CMD` (default command), `ENTRYPOINT` (fixed command), `ARG` (build-time variable).

## 6C.5 Use case 3 – App + database + tests with Docker Compose

```yaml
# docker-compose.yml
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: app
      POSTGRES_DB: shop
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app"]
      interval: 5s
      retries: 10

  app:
    image: mycompany/shop-api:latest
    environment:
      DATABASE_URL: postgres://app:app@db:5432/shop   # "db" = service name
    ports: ["3000:3000"]
    depends_on:
      db: { condition: service_healthy }

  tests:
    build: .
    environment:
      BASE_URL: http://app:3000
    depends_on: [app]
    volumes: ["./playwright-report:/tests/playwright-report"]
```

```bash
docker compose up --build --abort-on-container-exit --exit-code-from tests
docker compose down -v          # stop everything and delete the database volume (fresh next time)
```

## 6C.6 Use case 4 – Selenium Grid in Docker

```yaml
# selenium-grid.yml
services:
  selenium-hub:
    image: selenium/hub:4.27.0
    ports: ["4442:4442", "4443:4443", "4444:4444"]
  chrome:
    image: selenium/node-chrome:4.27.0
    shm_size: 2gb
    depends_on: [selenium-hub]
    environment:
      SE_EVENT_BUS_HOST: selenium-hub
      SE_EVENT_BUS_PUBLISH_PORT: 4442
      SE_EVENT_BUS_SUBSCRIBE_PORT: 4443
      SE_NODE_MAX_SESSIONS: 4
  firefox:
    image: selenium/node-firefox:4.27.0
    shm_size: 2gb
    depends_on: [selenium-hub]
    environment:
      SE_EVENT_BUS_HOST: selenium-hub
      SE_EVENT_BUS_PUBLISH_PORT: 4442
      SE_EVENT_BUS_SUBSCRIBE_PORT: 4443
```

```bash
docker compose -f selenium-grid.yml up -d --scale chrome=3     # 3 Chrome nodes
# Grid UI: http://localhost:4444
```

```java
WebDriver driver = new RemoteWebDriver(new URL("http://localhost:4444"), new ChromeOptions());
```

Tests run in parallel across the nodes (TestNG `parallel="methods"` + ThreadLocal driver).

## 6C.7 Use case 5 – Fake services for testing

| Container | Use |
|---|---|
| `wiremock/wiremock` | Mock HTTP APIs (payment gateway, third-party APIs) with stub files |
| `mockoon/cli` | Mock APIs from a Mockoon JSON definition |
| `axllent/mailpit` (or MailHog) | Catch all emails sent by the app; read them via its API (email verification tests) |
| `redis`, `mysql`, `mongo` | Throw-away databases for tests |
| `localstack/localstack` | Fake AWS services (S3, SQS) |

```bash
docker run -d -p 8025:8025 -p 1025:1025 axllent/mailpit    # app sends SMTP to :1025, UI/API at :8025
```

## 6C.8 Use case 6 – Run Jenkins itself in Docker

See Part 6B.3. Add Docker CLI access so pipelines can use Docker agents (mount `/var/run/docker.sock` or use the Docker-in-Docker setup from the Jenkins docs).

## 6C.9 Docker in CI

- **GitHub Actions:** `container: mcr.microsoft.com/playwright:v1.64.1-noble` on the job, or `services:` for databases.
- **Jenkins:** `agent { docker { image '...' } }` (Part 6B.7).
- **GitLab CI:** `image:` on the job, `services:` for databases.

```yaml
# GitHub Actions job with a Postgres service
jobs:
  api-tests:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:16
        env: { POSTGRES_PASSWORD: test }
        ports: ['5432:5432']
    steps:
      - uses: actions/checkout@v5
      - run: npm ci && npx playwright test --project=api
        env: { DATABASE_URL: postgres://postgres:test@localhost:5432/postgres }
```

## 6C.10 Commands you will use

| Command | Purpose |
|---|---|
| `docker ps` / `docker ps -a` | Running / all containers |
| `docker images` | Local images |
| `docker pull image:tag` | Download an image |
| `docker run -d --name x -p 8080:80 image` | Start in background with a name and port |
| `docker logs -f x` | Follow container logs |
| `docker exec -it x sh` | Open a shell inside |
| `docker stop x` / `docker rm x` | Stop / remove |
| `docker build -t name:tag .` | Build an image |
| `docker compose up -d` / `logs` / `down -v` | Manage a Compose stack |
| `docker system prune` | Clean up unused data (careful) |
| `docker inspect x` | Details: IP, mounts, env |
| `docker cp x:/path ./local` | Copy files out of a container |

## 6C.11 Kubernetes – interview-level awareness

| Term | Meaning |
|---|---|
| Kubernetes (K8s) | Runs and manages many containers across machines |
| Pod | Smallest unit – one or more containers |
| Deployment | Keeps N copies of a pod running, rolling updates |
| Service | Stable network address for pods |
| Namespace | Separate environments in one cluster (qa, staging) |
| `kubectl get pods`, `kubectl logs <pod>` | See pods and their logs (useful when a test environment fails) |

Testers mostly need to read pod logs and know that each environment is a namespace; running tests as a Kubernetes Job is the advanced version.

## 6C.12 Docker interview questions

| Question | Answer |
|---|---|
| Image vs container? | Image is the template; container is a running instance of it. |
| Why use Docker for testing? | Same environment everywhere, quick throw-away dependencies (DB, mocks), easy parallel grids, no "works on my machine". |
| How do you run Selenium tests in parallel with Docker? | Selenium Grid (hub + browser nodes) in Docker Compose, scale nodes, RemoteWebDriver + parallel TestNG. |
| What is Docker Compose? | YAML to define and start multiple related containers with networking between them. |
| Volume vs bind mount? | Volume is managed by Docker (persistent data); bind mount maps a host folder (e.g. your test project) into the container. |
| CMD vs ENTRYPOINT? | CMD is the default command (easy to override); ENTRYPOINT is the fixed executable, CMD supplies default arguments. |
| How do containers talk to each other? | Same network – use the service name as hostname (`http://app:3000`). |
| How do you keep images small? | Small base images, `.dockerignore`, combine RUN steps, multi-stage builds. |
| How do you debug a failing container? | `docker logs`, `docker exec -it ... sh`, `docker inspect`, check ports and env vars. |
| Docker vs virtual machine? | Containers share the host OS kernel – lighter and faster to start; VMs include a full OS. |
