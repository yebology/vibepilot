# Versions 2 and 3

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
- **Pre-release check**: the [security list](../product/guardrails.md), result "ready to release" or "not ready, because".
- **Stack and hosting choice**: the stack is decided from the user's requirements, picked by compatibility (see skill `pick-stack`), with PostgreSQL as the default database. Prices and free-tier limits are checked on the official pages at that moment.
- **Anti-duplication**: a warning, not a block.
- **Learning from user corrections**.
