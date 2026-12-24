from hooklib import emit, message, read_input
from common import fingerprint, load_state, save_state
from gate import decide
from loop import missing_proofs

data, root = read_input()
state = load_state(root)
current = fingerprint(root)
active = bool(data.get("stop_hook_active"))
block, note = decide(state, current, active)
missing = missing_proofs(state, current)

if block == "untested":
    reason = ("Code changed since the last test run. Run the tests with skill vibepilot:test. "
              "If they cannot run, tell the user this change is unchecked.")
elif block == "untested_code":
    reason = ("Unit and integration tests have not both passed for this code. Write them and run them with "
              "scripts/code_tests.py as described in skill vibepilot:build, or tell the user this is unchecked.")
elif block == "failing":
    reason = "Tests fail after your change. Fix and test again, or tell the user plainly."
elif missing and not active and state.get("blocked_fp") != current:
    block = "loop"
    reason = ("Loop breaker active, proofs missing: " + "; ".join(missing)
              + ". Complete them with skill vibepilot:loop-breaker, or run loop.py giveup.")

if block:
    save_state(root, blocked_fp=current)
    emit({"decision": "block", "reason": reason})
else:
    notes = [message(root, key) for key in (note, "unproven" if missing else None) if key]
    if state.get("loop") is not None and not missing:
        save_state(root, loop=None, complaints=[])
    if notes:
        emit({"systemMessage": " ".join(notes)})
