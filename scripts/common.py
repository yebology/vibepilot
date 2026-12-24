import hashlib
import json
import os
import re
import tempfile
from pathlib import Path

SKIP_DIRS = {".git", ".vibepilot", "node_modules", "venv", ".venv", "__pycache__",
             "dist", "build", ".next", "target", "coverage", ".pytest_cache"}
CODE_EXT = {".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".html", ".css", ".vue",
            ".svelte", ".php", ".rb", ".go", ".rs", ".java", ".sql", ".sh", ".json",
            ".toml", ".yml", ".yaml"}

SECRET_PATTERNS = [
    ("AWS access key", r"\bAKIA[0-9A-Z]{16}\b"),
    ("private key", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("API key", r"\bsk-[A-Za-z0-9_\-]{20,}"),
    ("payment live key", r"\b(?:sk|rk)_live_[A-Za-z0-9]{10,}"),
    ("GitHub token", r"\b(?:ghp|gho|ghs|github_pat)_[A-Za-z0-9_]{20,}"),
    ("Google API key", r"\bAIza[0-9A-Za-z_\-]{35}"),
    ("Slack token", r"\bxox[baprs]-[A-Za-z0-9\-]{10,}"),
    ("database password", r"\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?)://[^\s:/'\"]+:[^\s@'\"$<{]{3,}@"),
    ("hardcoded password or key",
     r"""(?i)(?:api[_-]?key|secret|passwd|password|access[_-]?token)["']?\s*[:=]\s*["'](?!.*(?:your|example|change|xxx|dummy|placeholder|\$\{|<))[^"'\s]{8,}["']"""),
]


def find_secrets(text):
    return [name for name, pattern in SECRET_PATTERNS if re.search(pattern, text or "")]


def project_root(start=None):
    return Path(start or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()).resolve()


def safe_root(root):
    return root not in (Path.home().resolve(), Path(root.anchor))


def vp_dir(root):
    d = root / ".vibepilot"
    d.mkdir(exist_ok=True)
    inner = d / ".gitignore"
    if not inner.exists():
        inner.write_text("*\n")
        ensure_ignored(root, ".vibepilot/")
    return d


def ensure_ignored(root, entry):
    path = root / ".gitignore"
    lines = path.read_text().splitlines() if path.exists() else []
    if entry not in lines:
        path.write_text("\n".join(lines + [entry]) + "\n")


def read_json(path, default=None):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return default


def write_json(path, data):
    fd, tmp = tempfile.mkstemp(dir=Path(path).parent)
    with os.fdopen(fd, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    os.replace(tmp, path)


def load_state(root):
    return read_json(root / ".vibepilot" / "state.json", {}) or {}


def save_state(root, **changes):
    state = load_state(root)
    state.update(changes)
    write_json(vp_dir(root) / "state.json", state)
    return state


def code_files(root):
    for base, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            path = Path(base) / name
            if path.suffix.lower() in CODE_EXT and path.is_file() and path.stat().st_size < 1_000_000:
                yield path


def fingerprint(root):
    digest = hashlib.sha256()
    for path in code_files(root):
        digest.update(str(path.relative_to(root)).encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()
