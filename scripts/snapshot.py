#!/usr/bin/env python3
import os
import subprocess
import sys

from common import SKIP_DIRS, project_root, safe_root, vp_dir

EXCLUDE = sorted(f"{d}/" for d in SKIP_DIRS) + ["*.db", "*.sqlite", "*.sqlite3", ".env", ".env.*"]
BEFORE_RESTORE = "before restore"


def git(root, *args, check=True):
    repo = vp_dir(root) / "snapshots"
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    base = ["git", f"--git-dir={repo}", f"--work-tree={root}", "-c", "user.name=vibepilot",
            "-c", "user.email=vibepilot@localhost", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null"]
    if not (repo / "HEAD").exists():
        subprocess.run([*base, "init", "-q"], env=env, check=True, capture_output=True)
        (repo / "info").mkdir(exist_ok=True)
        (repo / "info" / "exclude").write_text("\n".join(EXCLUDE) + "\n")
    return subprocess.run([*base, *args], cwd=root, env=env, check=check, capture_output=True, text=True).stdout.strip()


def save(root, label="restore point"):
    if not safe_root(root):
        return None
    git(root, "add", "-A")
    has_head = git(root, "rev-parse", "-q", "--verify", "HEAD", check=False)
    if not has_head or git(root, "status", "--porcelain", "--untracked-files=no"):
        git(root, "commit", "-q", "--allow-empty", "-m", label)
    return git(root, "rev-parse", "--short", "HEAD")


def history(root):
    out = git(root, "log", "--format=%h|%ad|%s", "--date=format:%d %b %H:%M", check=False)
    return [line.split("|", 2) for line in out.splitlines()]


def restore(root, target=None):
    save(root, BEFORE_RESTORE)
    if target is None:
        current = git(root, "rev-parse", "HEAD^{tree}")
        target = next((h for h, _, label in history(root) if label != BEFORE_RESTORE
                       and git(root, "rev-parse", f"{h}^{{tree}}") != current), None)
        if target is None:
            return None
    git(root, "rev-parse", "--verify", f"{target}^{{commit}}")
    git(root, "read-tree", "-u", "--reset", target)
    return target


if __name__ == "__main__":
    root = project_root()
    command = sys.argv[1] if len(sys.argv) > 1 else "list"
    if command == "save":
        print(save(root))
    elif command == "restore":
        done = restore(root, sys.argv[2] if len(sys.argv) > 2 else None)
        print(f"Restored to {done}. Database contents are NOT restored, and neither are .env files." if done
              else "No restore point differs from the current files.")
    else:
        print("\n".join(" | ".join(row) for row in history(root)) or "No restore points yet.")
