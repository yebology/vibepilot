---
name: undo
description: Restore files to how they were before recent changes. Use when the user says undo, go back, or balikin yang tadi.
---

# Undo

- List: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/snapshot.py" list`
- Back to before the last change: `... snapshot.py restore`
- Back to a specific point: `... snapshot.py restore <id>`

Files created after that point are removed, but the current state is saved first as "before restore" so it can be brought back. Tell the user: **database contents are not restored**, and `.env` files are not saved.
