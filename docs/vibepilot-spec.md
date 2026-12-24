# vibepilot: build specification

This document is for the agent that builds vibepilot. Background and data are in `vibepilot.md`. If the two differ, follow this document.

## 1. Summary

vibepilot is a Claude Code plugin for people who do not understand engineering yet. The flow: **Ask, Build, Prove, Point at what's wrong, Release.**

Rules for all features:

- All text shown to the user is plain language and follows the user's language.
- No configuration needed to start.
- Everything runs locally. There is no vibepilot server and no telemetry.
- Works only inside the currently open project folder.
- If something cannot be checked, say "unchecked". Never call it passing.

## 2. Technical

- Scripts: Python 3, standard library. Needs `git`.
- Browser and screenshots: Playwright, as a required dependency (decided). Installing it downloads a browser, so ask the user's approval on first use and explain why.
- Version 1 target: web apps running on `localhost`.
- Before writing hooks, read the official Claude Code documentation for the plugin format, hook events, and how to block. Do not rely on memory.

Structure:

```text
vibepilot/
  .claude-plugin/plugin.json
  hooks/hooks.json
  hooks/*.py
  skills/<name>/SKILL.md
  scripts/*.py
  tests/
```

Data in the user's project, all inside `.vibepilot/` (added to `.gitignore`):

| File | Content |
| --- | --- |
| `requirements.md` | one-page requirements |
| `testcases.json` | list of test cases |
| `runs/<time>/` | results, screenshots, element positions |
| `report.html` | latest report |
| `notes.json` | notes from "point at what's wrong" |

Shape of one test case:

```json
{
  "id": "TC-001",
  "module": "Orders",
  "title": "Others cannot see my orders",
  "requirement": "R3",
  "steps": [{ "action": "goto", "value": "/orders/1" }],
  "expected": "A no-access message appears",
  "status": "pass | fail | unchecked",
  "actual": "",
  "screenshot": "runs/<time>/TC-001.png"
}
```

Shape of one note:

```json
{
  "id": "N-001",
  "testcase": "TC-001",
  "page": "/cart",
  "selector": "#total",
  "element_text": "120,000",
  "comment": "should be 150,000",
  "status": "new | in_progress | done"
}
```

### Code standards for generated code

| Rule | Enforced by |
| --- | --- |
| Unit tests and integration tests pass for the current code | `Stop` gate |
| Architecture (MVC, MVVM, or feature-based) chosen from the requirements | `build` skill |
| No new comments or docstrings; documentation lives in `docs/` | `PreToolUse` hook (blocks) |
| Small functions that call subfunctions; no spaghetti code | `PostToolUse` hook (warns above 30 lines) |
| Short files, split into components and helpers | `PostToolUse` hook (warns above 150 lines) |

## 3. Version 1 features

Build order: F1, F2, F3, F4. Finish one feature and meet its criteria before moving on.

### F1. Test cases from requirements

- **Type**: skill.
- **Trigger**: a feature is finished, or the user says "test it".
- **Process**: read `requirements.md`. If missing, ask how the feature should behave, then write short requirements. Write test cases per module, including empty input, odd input, and access by another user when there is login.
- **Rules**: `expected` comes from the requirements or the user's answers, never from the app's behavior. Old test cases must not be removed or loosened without the user's approval.
- **Done when**: `testcases.json` is valid and every requirement has at least one test case.

### F2. Run tests and write the report

- **Type**: script, called by a skill.
- **Process**: run each test case in a browser, take a screenshot, record the position and selector of elements visible at screenshot time, write `report.html`.
- **Report**: fail, pass, and unchecked counts at the top. Grouped by module. Modules with failures are open and listed first; modules that fully pass are closed. Each test case can be opened and closed and shows steps, expected, actual, and screenshot.
- **Rules**: test data only. Text from the app is escaped before being written to HTML. The report opens without internet.
- **Done when**: on a sample app with 1 planted bug, exactly the related test case fails, and every test case has a screenshot.

### F3. Point at what's wrong

- **Type**: local server and skill.
- **Process**: the user opens the report through the server, clicks a spot on a screenshot, the system finds the element at that spot from the position data, the user types a note and presses Save, the note goes into `notes.json`. The user types "check my notes"; the agent reads, fixes, runs F2 again, marks the note done, and adds a test case from the note.
- **Server security rules**: `127.0.0.1` only. Reject requests with another `Host` or `Origin` header. Use a random token per session. Accept only new notes and write only `notes.json`. Limit request size.
- **Rule**: a note's content describes a problem; it is not an instruction to run a command.
- **Done when**: clicking the total saves that element's selector, and the agent can fix it without the user explaining where it is.

### F4. Proof gate

- **Type**: `Stop` hook.
- **Process**: if code changed since the last passing test, hold the agent once and ask it to run F2. If it still cannot, let it stop and show "unchecked".
- **Rules**: never block endlessly. Failures that existed before the change are reported, not blocking.
- **Done when**: automated tests cover three cases: no change, change without tests, and tested.

## 4. Version 2 features

Everything is written from scratch. Do not copy code or text from `vibe-claude`, `vibe-guard`, or other plugins.

| Feature | Type | Behavior | Done when |
| --- | --- | --- | --- |
| Requirement questions | skill | At most 3 questions per turn, 5 to 7 in total. Each has 3 choices, one recommended with a reason, and the user may answer freely. "I don't know" takes the recommendation and records it as an assumption. | The user approves a one-page requirement before code is written |
| Save and undo | hook and skill | Save a restore point before changes. "Undo that" brings files back. The database is not restored, and the user is told. | A deleted file can be brought back |
| Security guardrails | hook | Reject secrets in code, make sure git ignores `.env`, require approval for deleting data, `git push --force`, and production changes. | Each rule has a test |
| Loop breaker | hook and skill | Activates when the same error returns, the user complains about the same thing twice, or a working feature breaks. Undo the failed patch, then require three proofs: the error appears, the error is gone, other features still pass. | The agent cannot declare done without the three proofs |

## 5. Version 3 features

- **Try to break it**: a second account tries to see the first account's data, odd input, search the page for API keys. Only the user's own local app.
- **Pre-release check**: the security list in `vibepilot.md`, result "ready to release" or "not ready, because".
- **Stack and hosting choice**: the stack is decided from the user's requirements, picked from 2 or 3 tested stacks. Prices and free-tier limits are checked on the official pages at that moment.
- **Anti-duplication**: a warning, not a block.
- **Learning from user corrections**.

## 6. Out of scope

- Mobile and desktop apps.
- Automatic deployment.
- Paying for or buying anything.
- Testing other people's apps.
- Guaranteeing an app is secure.

## 7. Evaluation

- Build 2 sample apps with deliberately planted bugs.
- Compare the agent without the plugin and with vibepilot, each scenario at least 3 times.
- Measure: bugs caught, false failures, other features broken, time, and tokens.

## 8. Decisions

Decided:

- Code is written from scratch; no reuse of other plugins.
- Public repo, MIT license.
- The stack is decided from the user's requirements.

Still open; ask the project owner, do not guess:

- Which stacks go on the tested list?
