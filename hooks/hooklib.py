import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from common import load_state, project_root, safe_root

MESSAGES = {
    "secret": ("Diblokir: ada password atau kunci rahasia yang akan tertulis di kode; simpan di file .env.",
               "Blocked: a password or secret key would end up in the code; keep it in the .env file."),
    "comment": ("Diblokir: kode tidak boleh punya comment atau docstring; tulis penjelasan di folder docs/.",
                "Blocked: code must not contain comments or docstrings; write explanations in docs/."),
    "raw_sql": ("Kode ini memakai SQL mentah; semua baca dan tulis data harus lewat ORM. Setujui hanya kalau ORM benar-benar tidak bisa.",
                "This code uses raw SQL; all data access must go through the ORM. Approve only if the ORM truly cannot do it."),
    "env_git": ("Diblokir: file .env berisi rahasia dan tidak boleh masuk git.",
                "Blocked: the .env file holds secrets and must not go into git."),
    "delete_files": ("Perintah ini menghapus file; setujui hanya kalau kamu memang mau.",
                     "This command deletes files; approve only if you mean it."),
    "delete_data": ("Perintah ini menghapus data dan data tidak bisa dikembalikan tanpa backup.",
                    "This command deletes data, which cannot come back without a backup."),
    "force_push": ("Perintah ini menimpa riwayat di server git dan bisa menghilangkan pekerjaan.",
                   "This command overwrites history on the git server and can lose work."),
    "discard_work": ("Perintah ini membuang perubahan yang belum disimpan.",
                     "This command throws away unsaved changes."),
    "production": ("Perintah ini mengubah aplikasi asli yang dipakai orang.",
                   "This command changes the live app that people use."),
    "vibepilot_state": ("Ini catatan hasil tes milik vibepilot; mengubahnya bisa membuat hasil tes menipu.",
                        "This is vibepilot's test record; editing it can fake test results."),
    "guard_error": ("Pemeriksaan keamanan gagal berjalan, jadi belum dicek.",
                    "The safety check could not run, so this is unchecked."),
    "unchecked": ("Belum dicek: perubahan ini belum terbukti jalan lewat tes.",
                  "Unchecked: this change has not been proven by tests."),
    "still_failing": ("Masih ada tes yang gagal; lihat laporan.", "Some tests still fail; see the report."),
    "old_failures": ("Ada tes yang sudah gagal sebelum perubahan ini; lihat laporan.",
                     "Some tests were already failing before this change; see the report."),
    "unproven": ("BELUM terbukti diperbaiki.", "NOT proven fixed yet."),
}


def message(root, key):
    return MESSAGES[key][0 if load_state(root).get("lang") == "id" else 1]


def read_input():
    data = json.load(sys.stdin)
    root = project_root(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd"))
    if not safe_root(root):
        sys.exit(0)
    return data, root


def emit(payload):
    print(json.dumps(payload))


def context(event, text):
    emit({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}})
