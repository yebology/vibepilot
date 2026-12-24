import re
import subprocess
from pathlib import Path

from code_quality import added_comments, raw_queries
from common import find_secrets

ASK_RULES = [
    ("delete_files", r"\brm\s+(?:-\S+\s+)*-(?:[a-zA-Z]*[rR]|-recursive)|\bfind\b.*\s-delete\b"),
    ("delete_data", r"(?i)\b(?:drop\s+(?:table|database|schema)|truncate\s+table)\b|\bdelete\s+from\s+\w+(?![^;\"']*\bwhere\b)"),
    ("force_push", r"\bgit\b[^;&|]*\bpush\b[^;&|]*(?:--force|\s-f\b|\s\+\S)"),
    ("discard_work", r"\bgit\b[^;&|]*(?:reset\s+--hard|clean\s+-[a-zA-Z]*f|checkout\s+--\s|restore\s+\.)"),
    ("production", r"--prod(?:uction)?\b|\b(?:vercel|netlify|fly|railway)\s+(?:deploy|up)\b|\bsupabase\s+db\s+(?:push|reset)\b"
                   r"|\bprisma\s+(?:migrate\s+(?:deploy|reset)|db\s+push)\b|\bgit\s+push\s+heroku\b"),
]


def is_env(path):
    name = Path(path).name
    return name == ".env" or (name.startswith(".env.") and not name.endswith((".example", ".sample", ".template")))


def git_output(root, *args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True).stdout


def file_after(path, tool, tool_input):
    old = path.read_text(errors="ignore") if path.is_file() else ""
    if tool == "Write":
        return old, str(tool_input.get("content", ""))
    new = old
    for edit in tool_input.get("edits") or [tool_input]:
        count = -1 if edit.get("replace_all") else 1
        new = new.replace(str(edit.get("old_string", "")), str(edit.get("new_string", "")), count)
    return old, new


def adds_comment(path, tool, tool_input):
    if tool == "NotebookEdit":
        return False
    return bool(added_comments(path.suffix.lower(), *file_after(path, tool, tool_input)))


def adds_raw_query(root, path, tool, tool_input):
    relative = path.relative_to(root) if path.is_relative_to(root) else path
    old, new = file_after(path, tool, tool_input)
    return len(raw_queries(relative, new)) > len(raw_queries(relative, old))


def check_quality(root, path, tool, tool_input):
    if adds_comment(path, tool, tool_input):
        return "deny", "comment"
    if tool != "NotebookEdit" and adds_raw_query(root, path, tool, tool_input):
        return "ask", "raw_sql"
    return None


def untracked_text(root):
    added = ""
    for name in git_output(root, "ls-files", "--others", "--exclude-standard").splitlines():
        path = root / name
        if path.is_file() and path.stat().st_size < 1_000_000:
            added += path.read_text(errors="ignore")
    return added


def check_commit(command, root):
    names = git_output(root, "diff", "--cached", "--name-only").splitlines()
    added = git_output(root, "diff", "--cached") + git_output(root, "diff")
    if re.search(r"\badd\b", command):
        names += [line[3:] for line in git_output(root, "status", "--porcelain", "-uall").splitlines()]
        added += untracked_text(root)
    if any(is_env(n) for n in names):
        return "deny", "env_git"
    if find_secrets("\n".join(l for l in added.splitlines() if not l.startswith("-"))):
        return "deny", "secret"
    return None


def check_command(command, root):
    if find_secrets(command):
        return "deny", "secret"
    if re.search(r"\bgit\b[^;&|]*\badd\b[^;&|]*(?<![\w.])\.env(?!\.(?:example|sample|template))\b", command):
        return "deny", "env_git"
    if re.search(r"\bgit\b[^;&|]*\bcommit\b", command):
        blocked = check_commit(command, root)
        if blocked:
            return blocked
    return next((("ask", rule) for rule, pattern in ASK_RULES if re.search(pattern, command)), None)


def check_edit(tool, tool_input, root):
    path = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
    if not path:
        return None
    if Path(path).parent.name == ".vibepilot" and Path(path).name in ("state.json", "testcases.lock.json"):
        return "ask", "vibepilot_state"
    if is_env(path):
        return None
    edits = tool_input.get("edits") or [tool_input]
    text = "\n".join(str(e.get(k, "")) for e in edits for k in ("content", "new_string", "new_source"))
    if find_secrets(text):
        return "deny", "secret"
    return check_quality(root, root / path, tool, tool_input)


def check(tool, tool_input, root):
    if tool == "Bash":
        return check_command(tool_input.get("command", ""), root)
    return check_edit(tool, tool_input, root)


def env_will_be_written(tool, tool_input):
    if tool == "Bash":
        return bool(re.search(r"(?:>|\btee\b|\bcp\b|\bmv\b|\btouch\b)[^;&|]*\.env\b", tool_input.get("command", "")))
    return is_env(tool_input.get("file_path", "x"))
