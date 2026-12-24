#!/usr/bin/env python3
import re
import sys

from code_tests import KINDS, missing
from common import code_files, find_secrets, fingerprint, load_state, project_root

MANUAL = {
    "access": "Permissions are checked on the server; users can only read and change their own data",
    "database": "Database is not public and access rules are on",
    "input": "Input is validated on the server and queries use parameters",
    "login": "Passwords are hashed by an established library/service; login attempts are limited",
    "payment": "No card data stored; prices computed on the server; notifications verified",
    "libraries": "All libraries really exist and have no known vulnerabilities",
    "https": "HTTPS is on and error messages leak nothing",
    "cost": "A spending limit is set",
    "backup": "Backups exist",
}


def automatic(root):
    files = list(code_files(root))
    texts = {p: p.read_text(errors="ignore") for p in files if p.relative_to(root).parts[0] not in ("test", "tests")}
    leaked = [str(p.relative_to(root)) for p, t in texts.items() if find_secrets(t)]
    debug = [str(p.relative_to(root)) for p, t in texts.items()
             if p.suffix == ".py" and re.search(r"(?m)^\s*DEBUG\s*=\s*True\b|\bdebug\s*=\s*True\b", t)]
    ignore = root / ".gitignore"
    ignored = ignore.exists() and any(l.strip() in (".env", ".env*", "*.env") for l in ignore.read_text().splitlines())
    state = load_state(root)
    results = state.get("results", {})
    if not results or state.get("tested_fp") != fingerprint(root):
        tests = ("unchecked", "tests have not run for the current code")
    else:
        bad = [i for i, s in results.items() if s == "fail"]
        unknown = [i for i, s in results.items() if s == "unchecked"]
        tests = ("fail", ", ".join(bad)) if bad else ("unchecked", ", ".join(unknown)) if unknown else ("pass", "")
    return [
        ("No secret keys in code", "fail" if leaked else "pass", ", ".join(leaked)),
        (".env ignored by git", "pass" if ignored or not (root / ".env").exists() else "fail", ""),
        ("Debug mode off", "fail" if debug else "pass", ", ".join(debug)),
        ("All tests pass", *tests),
        *[(f"{k.title()} tests pass", "unchecked" if k in missing(state, fingerprint(root)) else "pass", "") for k in KINDS],
    ]


def main():
    args = sys.argv[1:]
    confirmed = set(args[args.index("--confirmed") + 1].split(",")) if "--confirmed" in args[:-1] else set()
    rows = automatic(project_root())
    rows += [(f"[{key}] {text}", "confirmed by user" if key in confirmed else "unchecked", "")
             for key, text in MANUAL.items()]
    for name, status, detail in rows:
        print(f"{status}: {name}" + (f" ({detail})" if detail else ""))
    blockers = [name for name, status, _ in rows if status in ("fail", "unchecked")]
    print("\nRESULT: " + ("not ready, because: " + "; ".join(blockers) if blockers else "ready to release"))
    print("Passing checks does not guarantee the app is secure.")
    return 1 if blockers else 0


if __name__ == "__main__":
    sys.exit(main())
