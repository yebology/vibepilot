# Existing products

Collected 24 December 2026. **(read)** means the source page was opened. **(summary)** means it comes only from search results. Vendor figures and preprints should be read with care.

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
