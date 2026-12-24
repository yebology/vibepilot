---
name: loop-breaker
description: Break the fix-and-break loop. Use when the same error comes back, the user complains about the same thing twice, or a working feature broke.
---

# Loop breaker

Stop patching. Explain to the user in plain words.

1. **Before**: write or pick a test case that shows the error and run it (skill vibepilot:test) until it fails. Then `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/loop.py" start TC-xxx`.
2. Undo the failed patch with skill vibepilot:undo, back to the last working point. The database is not restored; tell the user.
3. Find the root cause and fix it once.
4. **After** and **other features**: run all tests, then `loop.py finish`.

If the error cannot be reproduced: say so, run `loop.py giveup "reason"`, and ask the user for exact steps. Do not guess a fix.
