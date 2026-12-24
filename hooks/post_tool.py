from pathlib import Path

from hooklib import context, read_input
from code_quality import long_file, long_functions
from duplicates import warnings

data, root = read_input()
path = Path((data.get("tool_input") or {}).get("file_path") or "")
if path.is_file() and root in path.resolve().parents:
    suffix, text = path.suffix.lower(), path.read_text(errors="ignore")
    found = warnings(root, path) + long_functions(suffix, text) + long_file(suffix, text)
    if found:
        context("PostToolUse", "vibepilot (warning, not a block): reuse existing definitions, and split long "
                               "functions and files into smaller pieces:\n" + "\n".join(found))
