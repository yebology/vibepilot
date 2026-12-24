# Scope, evaluation, decisions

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
- PostgreSQL is the default database; Supabase only when the user asks.

Still open; ask the project owner, do not guess:

- Which stacks go on the tested list?
