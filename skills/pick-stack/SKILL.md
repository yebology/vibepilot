---
name: pick-stack
description: Pick the tech stack and hosting from the requirements, with cost and limits in plain language.
---

# Stack and hosting

The stack comes **only** from the user's answers, never from your own preference. First run:

    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/stack_answers.py"

If it lists missing answers, ask those in plain words (skill vibepilot:ask), record them under `## Stack answers` in `.vibepilot/requirements.md`, and get approval. "I don't know" is recorded as "none" or "no" under Assumptions too.

Then take the first rule that matches. Always decide **frontend, backend, database, and ORM** separately:

| Answer | Frontend | Backend | Database | ORM |
|---|---|---|---|---|
| Existing project | Keep | Keep | Keep | Its ORM |
| Hosting or team constraint: shared hosting or cPanel | Blade | Laravel | MySQL (PostgreSQL if offered) | Eloquent |
| Another constraint | What fits it | What fits it | PostgreSQL | The backend's ORM |
| Content edited without code: yes, and no custom behavior | WordPress theme | WordPress | MySQL | WordPress data API |
| Data processing or AI is the main purpose | Next.js | FastAPI | PostgreSQL | SQLAlchemy |
| Stored data, login, or payments | Next.js (React) | Next.js server routes | PostgreSQL | Prisma |
| None of the above | Astro | None | None | None |

**vibepilot builds web apps and PWAs only, never native mobile apps.** If the user wants an app on their phone, offer a PWA (installable from the browser) and say plainly that it is not published in the App Store or Play Store by vibepilot. Do not suggest React Native, Flutter, Swift, or Kotlin. A PWA uses the same stack, plus a web app manifest, icons, and a service worker, and needs HTTPS when released.

Use a separate NestJS backend instead of Next.js server routes only when the answers show long-running background jobs or another system that needs the same API.

Tell the user, in plain words, what the screen part and the server part will be, and which answers led there.

**Database**: PostgreSQL by default (WordPress uses its own MySQL/MariaDB). Free on the user's laptop; when releasing, use managed hosting. Use Supabase only if the user asks for it. Login comes from an established library, never homemade.

**Docker is optional**; never require it. Use it only if it is already installed (for example to run PostgreSQL locally), the chosen hosting needs a container or is a VPS, or a team needs the same development environment. Otherwise install PostgreSQL directly or use a managed development database.

**Do not ask the user to approve the stack**; they cannot judge it. Tell them what is used and why in one plain sentence, what it costs and limits, then continue. Change it only if they object or their answers change. **No stack has been tested by vibepilot yet**; say so. Still ask before anything that costs money or downloads software.

If they want to release, ask (at most 3 per turn): how many people this month, do they use it at the same time, are photos or videos uploaded, how much can they pay per month.

- Start with the smallest plan. Use managed hosting, not a VPS.
- **Open the official pages at that moment** for prices and free-tier limits; never use memory. If they cannot be opened: "unchecked".
- Result: what is used, estimated cost, limits, and when to upgrade.
