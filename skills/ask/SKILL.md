---
name: ask
description: Use before writing code for a new app or feature: ask plain-language questions and get a one-page requirement approved.
---

# Ask first

Write no code until the user approves the requirements. Reply in the user's language.

1. Ask the user to describe what they want to build, in their own words.
2. Ask 5 to 7 non-technical questions in total, **at most 3 per turn**. Topics: who uses it, what they do, what data is stored, is login needed, are there payments, what must never happen.
   The tech stack is chosen only from these answers, so also find out:
   - Is there an existing project? Read the folder yourself; do not ask.
   - Do you already have hosting, or people who must maintain it in a certain language?
   - Will someone often change the text or products without a programmer?
   - Should the app analyze data, use AI, or automate work?
   Skip a question the user's description already answers, but still record the answer. Never ask the user to name a technology.
   vibepilot builds web apps and PWAs only. If the user describes a phone app, say so early and offer a PWA.
3. Each question has 3 choices, one marked **Recommended** with a one-sentence reason (pick the safest), and the user may type their own. Recommendations follow earlier answers.
4. "I don't know" means take the Recommended choice and record it under Assumptions.
5. Write `.vibepilot/requirements.md`, one page, plain language:

```markdown
# <app name>
## <module name>
- R1: <one checkable behavior>
## Stack answers
- Existing project: <none, or which stack>
- Hosting or team constraint: <answer>
- Stored data: <answer>
- Login: <answer>
- Payments: <answer>
- Content edited without code: <answer>
- Data processing or AI: <answer>
## Assumptions
```

6. Show it and ask for approval. Write code only after approval.
