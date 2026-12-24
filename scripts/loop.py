#!/usr/bin/env python3
import sys

from common import fingerprint, load_state, project_root, save_state


def missing_proofs(state, current_fp):
    loop = state.get("loop")
    if loop is None:
        return []
    case, results = loop.get("testcase"), state.get("results", {})
    if not case:
        return ["before: run tests until the error shows, then loop.py start TC-xxx"]
    missing = []
    if state.get("tested_fp") != current_fp:
        missing.append("tests have not run since the code last changed")
    if results.get(case) != "pass":
        missing.append(f"after: {case} does not pass yet")
    broken = [i for i, s in loop.get("passing", {}).items() if i != case and results.get(i) != s]
    if broken:
        missing.append("other features: " + ", ".join(broken) + " no longer pass")
    return missing


def start(state, case):
    if state.get("results", {}).get(case) != "fail":
        return None
    was = {**state.get("previous", {}), **state.get("results", {})}
    passing = {i: "pass" for i, s in was.items() if s == "pass" or i in state.get("regressions", [])}
    passing.pop(case, None)
    return {"testcase": case, "passing": passing}


def main():
    root = project_root()
    state = load_state(root)
    command = sys.argv[1] if len(sys.argv) > 1 else "status"
    if command == "start" and len(sys.argv) > 2:
        loop = start(state, sys.argv[2])
        if not loop:
            sys.exit(f"No 'before' proof: {sys.argv[2]} did not fail in the last run. "
                     "If the error cannot be reproduced, tell the user and ask.")
        save_state(root, loop=loop)
        print("'Before' proof recorded. Undo the failed patch, fix, then run the tests again.")
    elif command == "giveup":
        save_state(root, loop=None)
        print("Stopped. Tell the user the fix is NOT proven, and ask for details.")
    else:
        missing = missing_proofs(state, fingerprint(root))
        print("\n".join(missing) if missing else "All three proofs present." if state.get("loop") is not None else "Not active.")
        if command == "finish" and state.get("loop") is not None:
            if missing:
                sys.exit(1)
            save_state(root, loop=None)


if __name__ == "__main__":
    main()
