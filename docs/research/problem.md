# The problem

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
