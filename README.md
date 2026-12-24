<div align="center">

# 🧭 vibepilot

**Everything a vibecoder needs to ship safely.**

A Claude Code plugin for people who build with AI but do not read code.

**For web apps and PWAs. Not for native mobile apps.**

`💬 Ask` → `🔨 Build` → `📸 Prove` → `👉 Point at what's wrong` → `🚀 Release`

MIT license · runs on your computer · no telemetry · early version 0.1.0

</div>

---

## 📚 Contents

[Why](#-why) · [Install](#-install) · [First 5 minutes](#-your-first-5-minutes) · [Features](#-features) · [What is enforced](#-what-is-enforced) · [Safety net](#-safety-net) · [Your data](#-your-data) · [Limits](#-limits) · [Development](#-development)

## 🤔 Why

| You have probably seen this | vibepilot does this |
|---|---|
| "Done!" but it does not work | Asks for proof: tests and screenshots |
| Fixing one bug breaks another | Loop breaker with three proofs |
| Hard to describe what is wrong | You click the spot on a screenshot |
| A secret key ends up in the code | Blocks it before it is written |
| "Undo that!" | Restore points before each request |

## 📦 Install

You need [Claude Code](https://code.claude.com), `python3`, and `git`.

```bash
claude --plugin-dir /path/to/vibepilot
```

There is nothing to configure. Browser tests also need Playwright: the agent explains why and **asks you before downloading** (about 150-300 MB).

## ⚡ Your first 5 minutes

Just talk normally, in your own language.

| Step | You say | What happens |
|---|---|---|
| 1 | "I want an app for my shop orders" | 5 to 7 plain questions, then a one-page requirement for you to approve |
| 2 | "Looks good, build it" | Code is written with tests |
| 3 | "Test it" | A report with a screenshot for every case |
| 4 | Click the wrong spot, then "check my notes" | It fixes that spot and tests again |
| 5 | "I want to publish it" | "Ready to release" or "not ready, because..." |

You can also call a skill directly, for example `/vibepilot:test`.

## ✨ Features

### 💬 Ask — `/vibepilot:ask`
Questions about who uses the app, what it stores, login, payments, and what must never happen. Each has three choices with one **Recommended** and a reason. "I don't know" is a fine answer and is recorded as an assumption.

### 🔨 Build — `/vibepilot:build`
- Picks MVC, MVVM, or feature-based modules from your requirements.
- Small functions, short files, split into components and helpers.
- Follows DRY and SOLID, without adding layers that have no use.
- All create, read, update, and delete go through an ORM.
- No comments or docstrings in code. Explanations go in `docs/`.
- Unit tests and integration tests.

### 📸 Prove — `/vibepilot:test`
Turns requirements into test cases, runs them in a real browser, and writes `.vibepilot/report.html`:

- Fail, pass, and unchecked counts on top.
- Grouped by module, failures first.
- Steps, expected, actual, and a screenshot for each case.
- A **Copy fix prompt** button on failures.

Old test cases cannot be removed or weakened without your approval.

### 👉 Point at what's wrong — `/vibepilot:check-notes`
1. Open the address the agent gives you.
2. Click the wrong spot on a screenshot.
3. Type what is wrong, for example "should be 150,000", and press **Save**.
4. Type "check my notes".

The note becomes a new test, so the same bug is caught next time.

### 🔁 Loop breaker — `/vibepilot:loop-breaker`
Starts when you complain twice about the same thing, or when a feature that worked stops working. It undoes the failed patch and needs three proofs:

1. **Before:** the error appears.
2. **After:** the error is gone.
3. **Others:** everything that passed still passes.

### ⏪ Undo — `/vibepilot:undo`
Say "undo that". Files come back, including deleted ones. **Database contents and `.env` files do not.**

### 🕵️ Break it — `/vibepilot:break-it`
Acts like a stranger against **your own local app**: a second account, signed-out access, odd input, and keys visible on the page.

### 🚀 Release check — `/vibepilot:release-check`
Checks secrets, `.env`, debug mode, and tests automatically. Permissions, database, HTTPS, cost limits, backups and more stay **unchecked** until really verified.

### 🧱 Stack and hosting — `/vibepilot:pick-stack`
Uses only your answers from the questions to pick the frontend, backend, database, and ORM that fit your project (HTML, Astro, Laravel, WordPress, Next.js, or Python), with **PostgreSQL** as the default database. Gives cost and limits from official pages. No stack is marked as tested yet.

### 🧠 Learn — `/vibepilot:learn`
Remembers your corrections for the next session.

## 🚦 What is enforced

| Rule | Strength |
|---|---|
| Secrets in code, `.env` in git | ⛔ Blocked |
| New comments or docstrings | ⛔ Blocked |
| Code changed without passing tests | ✋ Agent is stopped once, then reports "unchecked" |
| Deleting data, force push, production changes, new raw SQL | ❓ Asks you first |
| Duplicate definitions | ⚠️ Warning |
| Function over 30 lines, file over 150 lines | ⚠️ Warning |
| Architecture choice, DRY and SOLID, test quality | 🤝 Depends on the agent following the skill |

## 🛟 Safety net

- A restore point is saved before each of your requests and before risky commands. It never touches your own git history.
- The report server only listens on `127.0.0.1`, needs a random token, and can only add notes.
- The rule everywhere: **if it could not be checked, it is "unchecked", never "pass".**

## 🗂️ Your data

Everything stays in your project, in `.vibepilot/`, which git ignores:

| File | Content |
|---|---|
| `requirements.md` | What your app must do |
| `testcases.json` | The test cases |
| `report.html` | The latest report |
| `runs/` | Screenshots and results |
| `notes.json` | Your notes from the report |
| `lessons.md` | Your corrections |
| `snapshots/` | Restore points |

vibepilot also adds `.vibepilot/` (and `.env` when one is written) to your `.gitignore`.

## ⚠️ Limits

- Guardrails match text patterns. They can miss things or block wrongly.
- Passing checks does **not** mean your app is secure.
- Web apps and PWAs only: no native iOS or Android apps.
- Browser tests cover web apps on `localhost` only. Installing a PWA and offline use are not tested automatically.
- The browser path and the hooks have not yet been tried in a real session.
- Long-function warnings cover Python and JavaScript/TypeScript, not PHP.
- No evaluation has been run, so there is no evidence yet that this helps.

## 🛠️ Development

```bash
python3 -m unittest discover -s tests
```

```bash
claude plugin validate .
```

| Folder | Content |
|---|---|
| `skills/` | Instructions for the agent |
| `hooks/` | Claude Code event adapters |
| `scripts/` | The logic |
| `tests/` | Unit and integration tests |
| `examples/` | Two sample apps with one planted bug each |

To try an example, copy `examples/shop` to an empty folder, put the files from `seed/` into `.vibepilot/`, start `python3 app.py`, then say "test it".

More: [how it works](docs/ARCHITECTURE.md) · [all documents](docs/README.md) · [specification](docs/spec/overview.md) · [research and data](docs/research/problem.md) · [evaluation plan](eval/README.md)

## 📄 License

[MIT](LICENSE)
