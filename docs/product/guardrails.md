# Guardrails

## Supporting feature: loop breaker

Problem: the vibecoder reports an error, the AI patches it, another feature breaks, and this repeats until they give up.

Automatic triggers, whichever comes first:

- The same error returns after the AI said it was fixed.
- The user complains about the same thing twice.
- A feature that worked becomes broken.

What is enforced:

1. Undo the failed patch and return to the last working version.
2. Three proofs, in order:
   - **Before**: how to trigger the error, and the error appears.
   - **After**: the same steps repeated, the error is gone.
   - **Other features**: checks that passed before still pass.
3. If the error cannot be reproduced, the AI says so and asks, instead of guessing a fix.

Checkpoints and rollback already exist (for example Replit Agent), so the value here is the automatic trigger and the three proofs. Rolling back code does not restore database contents, and the user must be told.

Explanations to the user use plain language.

Not yet proven to help. Test with several bugs, with and without this rule. If the results are the same, drop the feature.

## Guardrails

Always active:

- Block passwords or API keys from entering code and git.
- Block commands that delete data without a backup.
- Save a restore point before large changes.
- Explain each block in one plain-language sentence.

While working:

- **Tests before and after**: run relevant tests before changing code as a baseline, change the code, write full tests after a module is finished, then run the relevant tests and compare. If there are no tests, write basic ones from the requirements. Expected values come from the requirements, not from the code's output.
- **Give a list of tests, not just a procedure**: the tool tells the agent which tests to check for the files changed.
- **Anti-duplication**: give the agent a map of existing functions and constants, then warn when a new definition has the same value or content. Start as a warning, not a block.

## Security guardrails

Secrets:

- `.env` goes into `.gitignore` before the file is created. Provide `.env.example` without real values.
- Scan for secrets before committing.
- Secrets must not be in frontend code, because anyone can read it.
- If a secret has already entered git, deleting the file is not enough. The key must be replaced.

Data access:

- Permissions are checked on the server, not just by hiding buttons.
- Users can only read and change their own data.
- The database is not open to the public. Access rules (for example RLS) are on.
- Admin pages require login.

Input and login:

- Validate input on the server.
- Database queries use parameters, not string concatenation.
- Passwords are hashed by an existing library or login service, not homemade.
- Limit login attempts and use of paid APIs (rate limit).
- Uploads are limited by type and size.

Payments:

- Use a payment provider; do not store card data.
- Prices are computed on the server, and payment notifications are verified.

Release:

- HTTPS on, debug mode off, error messages do not leak internals.
- Check for vulnerable libraries and library names that do not really exist.
- Spending limits and backups exist.

Agent:

- Data deletion commands, `git push --force`, and production changes must be approved by the user.
- Real user data is not used for tests.

What a machine can check is installed as a hook. The rest is examined in the break-in check and the pre-release check. Passing checks is no guarantee of security.

## How rules are installed

Pick the cheapest way the agent still obeys:

1. **Hook**: for what a machine can check. Uses no context tokens as long as it outputs nothing into the conversation.
2. **Skill**: for what needs judgment, such as the requirement questions. The description loads every session (small), the body only when used.
3. **CLAUDE.md**: last resort, because it is included in every request.

Everything is stored locally, with no server. Content loaded into context is still sent to the model, so do not put passwords or tokens in rules.
