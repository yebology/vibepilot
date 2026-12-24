#!/usr/bin/env python3
import json
import sys

from common import project_root, read_json, vp_dir, write_json

path = vp_dir(project_root()) / "notes.json"
notes = read_json(path, [])
if len(sys.argv) == 3 and sys.argv[2] in ("new", "in_progress", "done"):
    matches = [n for n in notes if n["id"] == sys.argv[1]]
    if not matches:
        sys.exit("note not found")
    matches[0]["status"] = sys.argv[2]
    write_json(path, notes)
print(json.dumps([n for n in notes if n["status"] != "selesai"], indent=2, ensure_ascii=False))
