---
name: build
description: Use whenever writing or changing application code: pick the architecture from the requirements, write small functions without comments, and prove them with unit and integration tests.
---

# Build like a full-stack developer

## Architecture

Before the first line of code, pick from `.vibepilot/requirements.md` and write the choice and folder layout to `.vibepilot/architecture.md`. Follow an existing project's structure instead of adding a second one.

| Requirements look like | Use |
|---|---|
| Server-rendered pages, forms, CRUD | MVC |
| Rich screens with lots of client state | MVVM |
| Several distinct features (orders, payments, users) | Feature-based modules, with MVC or MVVM inside each |

Choose the smallest one that fits and tell the user in one plain sentence.

## Code

- No comments and no docstrings. Names must explain the code. Explanations of why go in `docs/`.
- One function does one job. A function over 30 lines is split into subfunctions that are called.
- One file has one responsibility. Split a file over 150 lines into components, helpers, or modules.
- No duplicated logic, no spaghetti: views do not query the database, controllers stay thin.

## Tests

Write both, in separate folders (for example `tests/unit`, `tests/integration`):

- **Unit**: one function or class, no network or database.
- **Integration**: real parts together (route to database) with test data.

Expected values come from the requirements, never from the code's output. Run both after the last code change:

    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/code_tests.py" unit -- <command>
    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/code_tests.py" integration -- <command>

The command must really run the tests. If tests cannot run, tell the user the change is unchecked. Then run the browser tests with skill vibepilot:test.
