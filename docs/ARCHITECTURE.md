# Architecture

Code carries no comments or docstrings, so the reasons live here.

## Layout

- `scripts/`: logic, one module per concern. `common.py` is the shared helper module. `scripts/assets/` holds browser CSS and JavaScript.
- `tests/unit/`, `tests/integration/`: tests, with shared fixtures in `tests/helpers.py`.
- `hooks/`: thin adapters between Claude Code events and `scripts/`.
- `skills/`: instructions for the agent.

## Why it works this way

| Module | Reason |
|---|---|
| `gate.py` | Pure function so it can be tested. It blocks once per code version, never in a loop. Edits the user made between sessions are not counted as the agent's untested work. |
| `loop.py` | The three proofs come from test runs, not from what the agent says. A feature that regressed counts as something that must pass again. |
| `browser_case.py` | A missing button is an app failure. An unreachable app is not a verdict, so it is "unchecked". |
| `serve.py` | Local only. It accepts new notes and writes nothing but `notes.json`. The element is looked up on the server, never taken from the browser. |
| `snapshot.py` | A private git repo under `.vibepilot/` that never touches the user's git. It never snapshots a home directory or filesystem root. |
| `guard.py` | A commit check also reads unstaged and untracked files, because one command may stage and commit. A failing guard asks instead of allowing. |
| `code_tests.py` | The agent runs test commands through Bash, so the user's permission rules apply. Hooks never execute commands read from a file. |
| `code_quality.py` | Only newly added comments are rejected, so existing projects stay editable. Tool directives such as `noqa` are allowed. |
| `report.py` | Every value from tests or the app is escaped. |

## Known limits

- Comment detection for non-Python files uses patterns and can miss or misread unusual regex literals.
- Long-function detection covers Python and common JavaScript or TypeScript forms only.
- `code_tests.py` trusts the command it is given; a command that runs no tests would count as passing.
