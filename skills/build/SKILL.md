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

## Database

**All create, read, update, and delete operations go through an ORM, in every project.**

- Use Prisma or Drizzle (JavaScript/TypeScript), Eloquent (Laravel), SQLAlchemy or Django ORM (Python). In WordPress, use its data API (`WP_Query`, `wp_insert_post`, and so on).
- No SQL strings or raw-query helpers. If the ORM truly cannot express a query, explain why, get the user's approval, and use parameters.
- Schema changes go through the ORM's migrations.
- With a frontend and backend, the frontend never talks to the database; it calls the backend.

## DRY and SOLID

- **DRY**: before writing a function or constant, search for an existing one and reuse it. One rule lives in one place. Do not merge code that only looks alike but changes for different reasons.
- **Single responsibility**: a class or module has one reason to change.
- **Open/closed**: add new behavior by adding code, not by growing an if/switch chain.
- **Liskov substitution**: a subtype works wherever its base type is expected.
- **Interface segregation**: callers depend only on the methods they use.
- **Dependency inversion**: business logic receives its database, network, and clock as parameters, so unit tests can replace them.

Apply these where the requirements need them. Do not add an interface or layer that has only one use and no test reason.

## Tests

Write both, in separate folders (for example `tests/unit`, `tests/integration`):

- **Unit**: one function or class, no network or database.
- **Integration**: real parts together (route to database) with test data.

Expected values come from the requirements, never from the code's output. Run both after the last code change:

    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/code_tests.py" unit -- <command>
    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/code_tests.py" integration -- <command>

The command must really run the tests. If tests cannot run, tell the user the change is unchecked. Then run the browser tests with skill vibepilot:test.
