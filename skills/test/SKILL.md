---
name: test
description: Create test cases from requirements and run them in the browser with screenshots. Use after finishing a feature, or when the user says test it / tes dong.
---

# Test with proof

Reply in the user's language.

## 1. Test cases

Read `.vibepilot/requirements.md`. If it is missing, ask how the feature should behave, write a short requirement (`- R1: ...`) and get approval.

Write `.vibepilot/testcases.json`:

```json
{"base_url": "http://localhost:3000", "testcases": [
  {"id": "TC-001", "module": "Orders", "title": "The total is correct", "requirement": "R1",
   "steps": [{"action": "goto", "value": "/cart"}, {"action": "expect_value", "selector": "#total", "value": "150,000"}],
   "expected": "Total 150,000", "status": "unchecked", "actual": "", "screenshot": ""}
]}
```

Actions: `goto`, `fill`, `click`, `press`, `select`, `check`, `wait_for`, `switch_user` (value: another user's name, separate session).
Checks: `expect_text`, `expect_no_text`, `expect_visible`, `expect_hidden`, `expect_url`, `expect_value`, `expect_no_secret`. A case without a check is "unchecked".

Rules:
- `expected` and the checks come from the requirements or the user's answers, **never** from how the app or code behaves.
- Every requirement has at least one test case. Include empty input, odd input, and access by another user when there is login.
- Never delete or loosen an existing test case without the user's approval. If approved, add `--approved TC-001` when running.
- Test data only.

## 2. Run

With the app running on localhost, from the project folder:

    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/run_tests.py"

If Playwright is missing, explain why it is needed and **ask the user** before downloading. Run the printed install commands only after they agree. If they refuse, the result is "unchecked".

## 3. Report

Give the fail, pass, and unchecked counts in plain words, and the location of `.vibepilot/report.html`. If the user wants to point at what is wrong, use skill vibepilot:check-notes.
