# Plan

## First version

Main feature: the test report with screenshots and pointing at what's wrong.

1. Per-module HTML report with screenshots.
2. Point at what's wrong: click, annotate, the agent reads and fixes.
3. Write the requirement questions, guardrails, proof gate, and undo from scratch.
4. Try it with a few vibecoders.

Later: a hook-enforced loop breaker, break-in check, anti-duplication, learning from user corrections.

For a portfolio, use your own sample repo, with no company code or names.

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
