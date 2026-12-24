---
name: release-check
description: Check before release and answer ready or not ready with reasons. Use when the user wants to publish, deploy, or release.
---

# Check before release

1. Run skills vibepilot:test and vibepilot:break-it.
2. `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/release_check.py"`
3. For each "unchecked" line: inspect the code or ask the user. Check libraries against the official registry, and run `npm audit` / `pip-audit` when available. Add to `--confirmed access,database` **only** what was really checked or confirmed. Ask before treating an item as not applicable.
4. Say "ready to release" or "not ready, because" in plain words. Do not deploy automatically and never pay for anything.
