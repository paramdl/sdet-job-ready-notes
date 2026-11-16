# Part 2 – Setup: Tools You Need

## 2.1 Tools and what each one is for

| Tool | What it is | Why you need it | Install / check |
|---|---|---|---|
| VS Code | Code editor | Write and run code | code.visualstudio.com |
| Node.js (LTS) | Runs JavaScript/TypeScript outside the browser | Playwright runs on it | `node -v` |
| npm | Node package manager | Installs libraries | `npm -v` |
| TypeScript | JavaScript with types | Your main language | `npm i -D typescript` |
| tsx | Runs a `.ts` file directly | Quick practice | `npx tsx file.ts` |
| Git | Version control | Save history, collaborate | `git --version` |
| GitHub CLI | GitHub from terminal | Create repos, watch CI | `gh --version` |
| Playwright | Browser + API automation | Main test tool | `npm init playwright@latest` |
| Postman | API client | Explore APIs before automating | postman.com/downloads |
| Chrome DevTools | Built into Chrome (F12) | Inspect elements, network, console | press F12 |
| Docker Desktop | Containers | Run apps/test environments | `docker run hello-world` |
| DB Browser for SQLite | Small local database | Practise SQL | sqlitebrowser.org |
| Java JDK 17/21 | Java compiler/runtime | Selenium | `java -version` |
| Maven | Java build tool | Runs Selenium tests | `mvn -v` or `./mvnw` |
| IntelliJ IDEA Community | Java editor | Easier Java | jetbrains.com/idea |
| Python 3 | Second language | AI testing tools | `python --version` |
| promptfoo | LLM prompt testing | AI testing (Part 10) | `npx promptfoo@latest init` |
| DeepEval | LLM evaluation (Python) | AI testing (Part 10) | `pip install deepeval` |
| Ollama | Run small AI models locally | Free AI practice | ollama.com |

## 2.2 VS Code extensions

- **Playwright Test for VS Code** – run/debug tests from the editor, pick locators
- **ESLint** – finds mistakes as you type
- **Prettier** – formats code automatically
- **GitLens** – see who changed what and when
- **Error Lens** – shows errors inline (very helpful for beginners)

## 2.3 Create your practice repo (do it yourself)

```bash
mkdir sdet-practice
cd sdet-practice
git init
npm init -y
npm i -D typescript tsx @types/node
npx tsc --init
mkdir typescript playwright dsa sql java
echo "# Learning log" > LEARNING-LOG.md
echo "node_modules/" > .gitignore
git add .
git commit -m "start practice repo"
gh repo create sdet-practice --public --source . --push
```

Your first program, `typescript/hello.ts`:

```typescript
const name: string = "Asha";
console.log(`Hello ${name}, day 1 of 112!`);
```

Run it: `npx tsx typescript/hello.ts`

## 2.4 Terminal basics you will use daily

| Command (Git Bash) | PowerShell | What it does |
|---|---|---|
| `pwd` | `pwd` | Where am I? |
| `ls` | `ls` | List files |
| `cd folder` | `cd folder` | Go into folder |
| `cd ..` | `cd ..` | Go up one level |
| `mkdir name` | `mkdir name` | Make folder |
| `touch a.ts` | `ni a.ts` | Create empty file |
| `cat a.ts` | `cat a.ts` | Show file content |
| `rm a.ts` | `rm a.ts` | Delete file (careful) |
| `clear` | `cls` | Clear screen |
| Up arrow | Up arrow | Previous command |
| Tab | Tab | Auto-complete file names |
