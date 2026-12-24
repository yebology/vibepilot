# vibepilot

Everything a vibecoder needs to ship safely.

Form: a Claude Code plugin (skills, hooks, and scripts). Name checked on 24 December 2026: not on npm, only small repos on GitHub. Trademark and domain not checked.

## Goal

Let people who do not understand engineering yet use a coding agent without breaking or leaking something.

Target user: vibecoders. Requirement: install once, no configuration.

## Form: one starter pack

A vibecoder will not assemble several plugins, so everything ships in one package to install. Its contents may already exist in other tools.

Requirement: it feels like one flow, not a pile of skills.

1. Ask
2. Build
3. Prove
4. Point at what's wrong
5. Release

Everything is written from scratch, with no reuse of `vibe-guard` or `vibe-claude` code. Public repo, MIT license.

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

The tool decides, not the user. Provide 2 or 3 fixed, tested stacks, then choose from the answers at the entry point, for example:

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

## Test cases with screenshot proof

The agent writes test cases from the requirements in plain language, then runs them in a browser.

Each test case contains:

- steps taken
- expected result (from the requirements, not from the app's behavior)
- actual result
- Pass or Fail
- screenshot as proof

All are collected into one report the user can open. Parts without a UI use command output as proof instead of a screenshot.

Report format: one local HTML file, no setup.

- Top: fail and pass counts.
- Test cases grouped by module (from the feature list in the requirements), each module with its own summary.
- Modules with failures open automatically and come first; fully passing modules are closed.
- Each test case can be opened and closed. Both passing and failing ones have screenshots.
- Failed test cases have a button that copies a fix prompt to paste to the agent.

Google Sheets is only an optional extra for sharing with others who need to fill in or comment.

Also used by the loop breaker (before and after proof) and the break-in check. Screenshots use test data only.

## Point at what's wrong

Vibecoders struggle to describe bugs in words, so they just point.

1. In the report, click the wrong part of a screenshot.
2. Type a note, for example "should be 150,000", then press Save.
3. Type in chat: "check my notes".
4. The agent reads the notes, fixes, retests, and updates the report.

A note stores the page and clicked spot, is passed to the loop breaker, and becomes a new test case. A screenshot does not know which element is at a spot, so the position and selector of each element must be recorded when the screenshot is taken.

Click-and-annotate already exists in Agentation (React only, on the running app). The difference here: from the test report, and notes become test cases.

Saving notes directly from HTML is supported only by some browsers (Chrome and Edge, not Firefox or Safari) and has not been tried for local files, so the tool runs a small server on the user's computer. The server accepts connections only from that computer (`127.0.0.1`) and writes only the notes file.

Later: pointing directly on the running app.

## Second feature: try to break your app

After a feature is finished, the agent opens the app in a browser and acts as someone else:

- creates a second account and tries to see the first account's data
- fills forms with odd input
- looks for API keys visible on the page

The result is a plain-language report with screenshots, for example:

- Pass: "Only you can see your orders."
- Fail: "Someone else can open your orders by changing the number in the address. Fix it now?"

The list tested comes from the requirements at the entry point. After a fix, failed checks are run again.

Limit: only the user's own app running locally, with test data. Passing means that check passed, not a guarantee the app is secure.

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

## Evaluation

- **Scenarios**: 10 typical vibecoder tasks that invite problems, for example "add login" (temptation to put a secret in code).
- **Comparison**: agent without the tool, agent with rules in `CLAUDE.md`, agent with this tool.
- **Repetition**: run each scenario several times.
- **Grader**: automatic checks (git log, diff, created files) where possible.

Metrics:

- requirements actually met
- secrets leaked and data deleted
- duplicate definitions
- wrong blocks
- extra tokens and time

## First version

Main feature: the test report with screenshots and pointing at what's wrong.

1. Per-module HTML report with screenshots.
2. Point at what's wrong: click, annotate, the agent reads and fixes.
3. Write the requirement questions, guardrails, proof gate, and undo from scratch.
4. Try it with a few vibecoders.

Later: a hook-enforced loop breaker, break-in check, anti-duplication, learning from user corrections.

For a portfolio, use your own sample repo, with no company code or names.

## Data

Collected 24 December 2026. **(read)** means the source page was opened. **(summary)** means it comes only from search results. Vendor figures and preprints should be read with care.

### The problem to solve

- In the Stack Overflow 2025 survey (49,000+ developers), "almost right, but not quite" is the top complaint, and much time goes into fixing it. The figures are 45% and 66%, but two official pages pair them the opposite way, so do not quote either without rechecking. [blog](https://stackoverflow.blog/2025/07/29/developers-remain-willing-but-reluctant-to-use-ai-the-2025-developer-survey-results-are-here), [survey](https://survey.stackoverflow.co/2025/ai) (read)
- A survey of 162 people: non-developers rely more on re-prompting, more often give up on code they do not understand, and only this group answered "never" to checking. This is self-report, not observation. [arXiv 2605.24521](https://arxiv.org/html/2605.24521v1) (read)
- Vibe-coded apps often have broken features, exposed API keys, repeated code, and swallowed errors. [DAPLab Columbia](https://daplab.cs.columbia.edu/general/2026/01/08/9-critical-failure-patterns-of-coding-agents.html) (read)

Used for: targeting vibecoders, the loop breaker, and screenshot proof.

### Requirement questions

- Clarification raised agent performance by up to 74% (relative, maximum value) on 500 issues with a simulated user. Without being asked to, models almost never ask. [Ambig-SWE](https://arxiv.org/html/2502.13069v3) (read)
- More questions are not always better and can burden the user. [CLARITI](https://arxiv.org/html/2604.14624) (summary)
- Default answers have a large effect (d = 0.68, 58 studies). So the **Recommended** choice will often be followed, and must be safe. [Jachimowicz 2019](https://econpapers.repec.org/RePEc:cup:bpubpo:v:3:y:2019:i:02:p:159-186_00) (summary)

No data yet for "5 to 7 questions" or "3 choices". Those are design decisions.

### Fixed tech stack

- The best model in that study passed 79.81% for Python, but 24.31% for Erlang and 20.82% for Racket (3,011 algorithm problems, not web apps). [arXiv 2509.23261](https://arxiv.org/html/2509.23261v3) (read)

Used for: choosing a popular stack.

### Security

- Model-written backends: only about 35 to 37% are both correct and secure for the best models (the paper's figure is inconsistent), and about half of correct programs can be exploited. [BaxBench](https://arxiv.org/html/2502.11844v3) (read)
- Commits assisted by Claude Code leaked secrets 3.2% of the time, against a 1.5% average. 28.65 million new secrets on public GitHub in 2025. The source is a secret-detection vendor. [GitGuardian](https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/) (read)
- Broken Access Control is number 1 in OWASP Top 10 2025, average incidence 3.74%. [OWASP](https://top10.owasp.org/2025/A01_2025-Broken_Access_Control) (read)
- Invented library names: at least 5.2% on average for commercial models and 21.7% for open-source models. [USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen) (read)

Used for: secret blocking, the "own data only" check, and library checks. Other items in the security guardrail list are common practice and have no data here yet.

### Tests

- LLM-written tests tend to follow the code's behavior, bugs included. [arXiv 2410.21136](https://arxiv.org/pdf/2410.21136) (summary)
- TDD instructions without test context raised regressions from 6.08% to 9.94%. With a test map they fell to 1.82%. Small open-weight models and a small sample only. [TDAD](https://arxiv.org/html/2603.17973v2) (read)

### Hosting

- Supabase free: projects pause after 1 week of inactivity, at most 2 active projects, 500 MB database. [Supabase](https://supabase.com/pricing) (read)
- Vercel Hobby is said to be for non-commercial use only. The sentence was not found when the page was opened, so check again. [Vercel](https://vercel.com/docs/limits/fair-use-guidelines) (summary)

Used for: telling users free-tier limits before release.

### Existing products

- [vibe-guard](https://github.com/ishoplus/vibe-guard): a plugin for non-engineers with requirement questions, a debug rescue skill, secret blocking, confirmation of dangerous commands, and release checks. 0 stars, still in internal testing. (read)
- [vibe-claude](https://github.com/kks0488/vibe-claude): a plugin for people who do not read code, with a proof gate before done, snapshot and undo, secret and library checks. 29 stars. (read)
- [Kiro](https://kiro.dev/docs/specs/correctness/) (requirements to tests), [TestSprite](https://testsprite.com/) (browser tests with screenshots), [Replit](https://docs.replit.com/references/version-control/checkpoints-and-rollbacks) (checkpoints and rollback), [Agentation](https://github.com/popey/agentation) (click and annotate). (summary)

Not found in those two plugins: automatic loop detection, screenshot reports, and click-to-annotate. The search was not exhaustive, so this is not proof they do not exist.

### vibe-claude versus vibe-guard

Read: READMEs, hook configuration, function lists, and main skills. Not installed or tried.

- **vibe-claude**: an automatic guard. Strong at enforcement through hooks (the agent is held once if it has not run tests or the program), snapshot and undo, test guard, secret and library checks. No requirement questions.
- **vibe-guard**: a guide from idea to release. Its requirement questions and `debug-rescue` skill are very similar to the ideas here, but they are skill text, so the agent can skip them. Its hooks cover secrets, dangerous commands, and auto-save. Written in Chinese.

### Conclusion

- The problem is real and has data, especially security and non-developers' difficulty checking results.
- Guardrails, requirement questions, and proof gates **already exist** in other plugins. They are not the differentiator.
- Possible differentiators: screenshot report and point-at-what's-wrong in one flow, then a hook-enforced loop breaker.
- There is no data yet that this combination helps vibecoders. It must be shown through evaluation and user interviews.
