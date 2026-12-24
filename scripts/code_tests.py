#!/usr/bin/env python3
import subprocess
import sys

from common import fingerprint, load_state, project_root, save_state

KINDS = ("unit", "integration")


def missing(state, current_fp):
    runs = state.get("code_tests", {})
    return [k for k in KINDS if runs.get(k) != {"fp": current_fp, "passed": True}]


def run(root, kind, command):
    code = subprocess.run(command, cwd=root).returncode
    runs = load_state(root).get("code_tests", {})
    runs[kind] = {"fp": fingerprint(root), "passed": code == 0}
    save_state(root, code_tests=runs)
    print(f"{kind} tests: {'pass' if code == 0 else 'fail'}")
    return code


def main():
    args = sys.argv[1:]
    if len(args) < 3 or args[0] not in KINDS or args[1] != "--":
        sys.exit("usage: code_tests.py unit|integration -- <test command>")
    sys.exit(run(project_root(), args[0], args[2:]))


if __name__ == "__main__":
    main()
