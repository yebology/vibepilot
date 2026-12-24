import unittest

import helpers
import loop


class Loop(unittest.TestCase):
    def test_three_proofs(self):
        state = {"results": {"TC-1": "fail", "TC-2": "pass"}, "tested_fp": "a"}
        self.assertIsNone(loop.start(state, "TC-2"))
        state["loop"] = loop.start(state, "TC-1")
        self.assertTrue(loop.missing_proofs(state, "a"))
        state["results"] = {"TC-1": "pass", "TC-2": "fail"}
        self.assertIn("other features", " ".join(loop.missing_proofs(state, "a")))
        state["results"]["TC-2"] = "pass"
        self.assertEqual(loop.missing_proofs(state, "a"), [])
        self.assertTrue(loop.missing_proofs(state, "changed"))
        self.assertTrue(loop.missing_proofs({"loop": {}}, "a"))
