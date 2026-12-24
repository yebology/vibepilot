import sys

from hooklib import emit, message, read_input
from common import ensure_ignored
import guard
from snapshot import save


def decide(decision, rule, root):
    emit({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                 "permissionDecisionReason": message(root, rule)}})


data, root = read_input()
tool, tool_input = data.get("tool_name", ""), data.get("tool_input") or {}
try:
    found = guard.check(tool, tool_input, root)
    if not (found and found[0] == "deny") and guard.env_will_be_written(tool, tool_input):
        name = (tool_input.get("file_path") or ".env").rsplit("/", 1)[-1]
        ensure_ignored(root, name if name.startswith(".env") else ".env")
except Exception as error:
    print(error, file=sys.stderr)
    decide("ask", "guard_error", root)
    sys.exit(0)
if found:
    if found[0] == "ask":
        try:
            save(root, "before risky command")
        except Exception as error:
            print(error, file=sys.stderr)
    decide(*found, root)
