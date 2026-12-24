import re

from hooklib import context, read_input
from common import load_state, save_state
from snapshot import save

INDONESIAN = r"\b(yang|tidak|nggak|gak|tolong|buat|bisa|dong|aku|saya|ini|itu|lagi|masih|sudah|dan)\b"
COMPLAINT = (r"(?i)\b(error|gagal|rusak|salah|masih|belum bisa|tidak bisa|nggak bisa|gak bisa|gagal lagi|"
             r"broken|still|again|doesn'?t work|not working|fails?)\b")
FILLER = {"masih", "lagi", "still", "again", "yang", "ini", "itu", "the", "nya", "dong", "kok"}


def words(text):
    return sorted(set(re.findall(r"[a-z0-9_]{3,}", text.lower())) - FILLER)


def repeated(new, old):
    a, b = set(new), set(old)
    return bool(a and b) and len(a & b) / len(a | b) >= 0.4


data, root = read_input()
prompt = data.get("prompt", "")
if len(prompt.split()) >= 3:
    save_state(root, lang="id" if re.search(INDONESIAN, prompt, re.I) else "en")
try:
    save(root)
except Exception:
    context("UserPromptSubmit", "vibepilot: saving the restore point FAILED. Tell the user before changing files.")
    raise SystemExit
if re.search(COMPLAINT, prompt):
    state = load_state(root)
    new, past = words(prompt), state.get("complaints", [])
    again = any(repeated(new, old) for old in past)
    save_state(root, complaints=(past + [new])[-5:])
    if again:
        if state.get("loop") is None:
            save_state(root, loop={})
        context("UserPromptSubmit", "vibepilot: the same complaint came back. Stop patching; "
                                    "follow skill vibepilot:loop-breaker.")
