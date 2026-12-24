# Technical evidence

Collected 24 December 2026. **(read)** means the source page was opened. **(summary)** means it comes only from search results. Vendor figures and preprints should be read with care.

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
