# Build specification

This document is for the agent that builds vibepilot. Background is in [product](../product/overview.md) and data in [research](../research/problem.md). If the two differ, follow this document.

## 1. Summary

vibepilot is a Claude Code plugin for people who do not understand engineering yet. The flow: **Ask, Build, Prove, Point at what's wrong, Release.** It builds web apps and PWAs, not native mobile apps.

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
| All CRUD goes through an ORM | `build` skill; `PreToolUse` hook asks the user before new raw SQL |
| DRY and SOLID | `build` skill; `PostToolUse` hook warns on identical definitions |
