# From idea to release setup

## Entry point: from idea to requirements

1. The user describes what they want to build, in their own words.
2. The agent asks 5 to 7 non-technical questions:
   - Who will use it?
   - What do they do in the app?
   - What data is stored?
   - Is login needed?
   - Are there payments?
   - What must never happen?
   Format of each question:
   - 3 answer choices, one marked **Recommended** with a one-sentence reason.
   - The user may type their own answer.
   - "I don't know" means using the recommended one, recorded as an assumption in the requirements.
   - Recommendations follow earlier answers.
3. The result is a one-page requirement in plain language, not a long SRS. The user reads and approves it.
4. Each requirement becomes a runnable check. Example: "users can only see their own data" becomes a test. The agent must not declare done before that check passes.
5. Answers about data, login, and payments decide which guardrails are active.

Writing requirements already exists in other tools (`spec-kit` and Kiro). Kiro also generates property-based tests from requirements. So that is not the difference; the difference is plain-language questions, proof visible in a browser, and a gate before done.

## Tech stack

The tool decides, not the user. Choose by compatibility: an existing project, then user constraints, then the answers at the entry point. PostgreSQL is the default database. Typical needs:

- plain web
- web with login and data
- app with payments

Fixed stacks let guardrails, tests, and break-in checks be prepared precisely, and make evaluation possible.

Explain to the user in plain language: what is used, estimated cost, and limits.

## Hosting (if releasing)

Extra questions:

- Roughly how many people will use it this month?
- Will they use it at the same time of day?
- Are photos or videos uploaded?
- How much can you pay per month?

Rules:

- The user count is only an estimate. Start with the smallest and upgrade once it is visibly full.
- Use managed hosting, not a VPS, because a VPS must be maintained by you (updates, security, backups).
- Result: the hosting used, estimated cost, and the condition for upgrading.
- Check prices at that moment, not from the model's memory.
