import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import common

FAKE_KEY = "sk-" + "a1B2c3D4" * 4


def case(cid="TC-001", **extra):
    return {"id": cid, "module": "M", "title": "t", "requirement": "R1", "expected": "x",
            "steps": [{"action": "goto", "value": "/"}], **extra}


class Project(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.vp = common.vp_dir(self.root)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path
