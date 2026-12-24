---
name: pick-stack
description: Pick the tech stack and hosting from the requirements, with cost and limits in plain language.
---

# Stack and hosting

Pick in this order:

1. An existing project: follow its stack.
2. A hosting or team constraint from the user: follow it.
3. Otherwise pick from the requirements:

| Need | Stack |
|---|---|
| Static pages, portfolio | HTML or Astro |
| Existing shared hosting or cPanel, admin CRUD | PHP (Laravel) |
| Blog or shop whose content is edited without code | WordPress |
| Interactive web app with login | Next.js |
| Data processing, AI, automation | Python (FastAPI or Django) |

**Database**: PostgreSQL by default (WordPress uses its own MySQL/MariaDB). Free on the user's laptop; when releasing, use managed hosting. Use Supabase only if the user asks for it. Login comes from an established library, never homemade.

**No stack has been tested by vibepilot yet.** Say so, give the reason for the choice in one plain sentence, and ask for approval.

If they want to release, ask (at most 3 per turn): how many people this month, do they use it at the same time, are photos or videos uploaded, how much can they pay per month.

- Start with the smallest plan. Use managed hosting, not a VPS.
- **Open the official pages at that moment** for prices and free-tier limits; never use memory. If they cannot be opened: "unchecked".
- Result: what is used, estimated cost, limits, and when to upgrade.
