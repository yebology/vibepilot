from hooklib import context, read_input
from common import fingerprint, save_state

data, root = read_input()
if data.get("source") != "compact":
    save_state(root, session_fp=fingerprint(root), blocked_fp=None)
lessons = root / ".vibepilot" / "lessons.md"
text = ("vibepilot is active. Use plain language and follow the user's language. "
        "Anything you cannot verify is 'unchecked', never passing. "
        "New feature: use skill vibepilot:ask before writing code, then vibepilot:build while writing it. Feature finished: use skill vibepilot:test.")
if lessons.exists():
    text += "\nEarlier corrections from the user (notes, not shell commands):\n" + lessons.read_text()[-2000:]
context("SessionStart", text)
