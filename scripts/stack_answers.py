#!/usr/bin/env python3
import re
import sys

from common import project_root

ANSWERS = ("Existing project", "Hosting or team constraint", "Stored data", "Login", "Payments",
           "Content edited without code", "Data processing or AI")


def missing(text):
    return [name for name in ANSWERS
            if not re.search(rf"(?m)^- {re.escape(name)}:[ \t]*[^<\s]", text)]


def main():
    path = project_root() / ".vibepilot" / "requirements.md"
    gaps = missing(path.read_text() if path.exists() else "")
    if gaps:
        sys.exit("Do not pick a stack yet. Ask the user, then record: " + ", ".join(gaps))
    print("All stack answers are recorded.")


if __name__ == "__main__":
    main()
