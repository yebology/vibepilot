from code_tests import missing


def decide(state, current_fp, stop_hook_active):
    results, previous = state.get("results", {}), state.get("previous", {})
    changed = current_fp not in (state.get("tested_fp"), state.get("session_fp", current_fp))
    new_failures = [i for i, s in results.items() if s == "fail" and previous.get(i) != "fail"]
    old_failures = [i for i, s in results.items() if s == "fail" and previous.get(i) == "fail"]
    unchecked = [i for i, s in results.items() if s == "unchecked"]

    if changed:
        problem = "untested"
    elif current_fp != state.get("session_fp", current_fp) and missing(state, current_fp):
        problem = "untested_code"
    elif new_failures and current_fp != state.get("session_fp"):
        problem = "failing"
    elif unchecked and current_fp != state.get("session_fp"):
        return None, "unchecked"
    else:
        return None, "old_failures" if old_failures else None

    if stop_hook_active or state.get("blocked_fp") == current_fp:
        return None, "unchecked" if problem.startswith("untested") else "still_failing"
    return problem, None
