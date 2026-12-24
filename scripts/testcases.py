#!/usr/bin/env python3
import re
import sys

from common import project_root, read_json, write_json, vp_dir

STATUSES = {"pass", "fail", "unchecked"}
ASSERTS = {"expect_text", "expect_no_text", "expect_visible", "expect_hidden",
           "expect_url", "expect_value", "expect_no_secret"}
ACTIONS = ASSERTS | {"goto", "fill", "click", "press", "select", "check", "wait_for", "switch_user"}
NEEDS_SELECTOR = {"fill", "click", "select", "check", "wait_for", "expect_visible",
                  "expect_hidden", "expect_value"}
REQUIRED = ("id", "module", "title", "requirement", "steps", "expected")


def requirement_ids(text):
    return re.findall(r"(?m)^\s*(?:[-*]\s+)?\*{0,2}(R\d+)\b", text or "")


def validate(data, requirements_text):
    errors = []
    if not isinstance(data, dict) or not isinstance(data.get("testcases"), list):
        return ['testcases.json must look like {"base_url": ..., "testcases": [...]}']
    seen, covered = set(), set()
    for i, case in enumerate(data["testcases"]):
        if not isinstance(case, dict):
            errors.append(f"test case #{i + 1} is not an object")
            continue
        cid = case.get("id") or f"#{i + 1}"
        errors += [f"{cid}: '{key}' is empty" for key in REQUIRED if not case.get(key)]
        if not re.fullmatch(r"TC-\d+", str(cid)):
            errors.append(f"{cid}: id must look like TC-001")
        if cid in seen:
            errors.append(f"{cid}: duplicate id")
        seen.add(cid)
        covered.add(case.get("requirement"))
        if case.get("status", "unchecked") not in STATUSES:
            errors.append(f"{cid}: unknown status")
        for step in case.get("steps") or []:
            action = step.get("action") if isinstance(step, dict) else None
            if action not in ACTIONS:
                errors.append(f"{cid}: action '{action}' is unknown")
            elif action in NEEDS_SELECTOR and not step.get("selector"):
                errors.append(f"{cid}: action '{action}' needs a 'selector'")
    ids = requirement_ids(requirements_text)
    if not ids:
        errors.append("requirements.md has no requirement written as '- R1: ...'")
    errors += [f"{rid}: has no test case" for rid in ids if rid not in covered]
    return errors


def _frozen(case):
    return {k: case.get(k) for k in ("requirement", "steps", "expected")}


def weakened(data, lock):
    now = {c.get("id"): _frozen(c) for c in data.get("testcases", []) if isinstance(c, dict)}
    return sorted(cid for cid, old in (lock or {}).items() if now.get(cid) != old)


def check(root, approved=()):
    d = vp_dir(root)
    data = read_json(d / "testcases.json")
    if data is None:
        return ["testcases.json is missing or not valid JSON"]
    req = d / "requirements.md"
    errors = validate(data, req.read_text() if req.exists() else "")
    if errors:
        return errors
    lock = read_json(d / "testcases.lock.json", {})
    changed = [cid for cid in weakened(data, lock) if cid not in approved]
    if changed:
        return [f"{cid}: an existing test case was removed or changed. Ask the user first, "
                f"then run with --approved {cid}" for cid in changed]
    write_json(d / "testcases.lock.json", {c["id"]: _frozen(c) for c in data["testcases"]})
    return []


if __name__ == "__main__":
    args = sys.argv[1:]
    approved = args[args.index("--approved") + 1].split(",") if "--approved" in args[:-1] else []
    problems = check(project_root(), approved)
    print("\n".join(problems) if problems else "testcases.json is valid")
    sys.exit(1 if problems else 0)
