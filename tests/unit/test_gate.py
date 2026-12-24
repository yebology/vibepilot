import unittest

import helpers
import code_tests
import gate


def passed(fp):
    return {kind: {"fp": fp, "passed": True} for kind in code_tests.KINDS}


class Gate(unittest.TestCase):
    def test_no_change(self):
        self.assertEqual(gate.decide({"session_fp": "a"}, "a", False), (None, None))

    def test_changed_without_test_blocks_once(self):
        self.assertEqual(gate.decide({"session_fp": "a"}, "b", False), ("untested", None))
        self.assertEqual(gate.decide({"session_fp": "a"}, "b", True), (None, "unchecked"))
        self.assertEqual(gate.decide({"session_fp": "a", "blocked_fp": "b"}, "b", False), (None, "unchecked"))

    def test_tested(self):
        state = {"session_fp": "a", "tested_fp": "b", "results": {"TC-1": "pass"}}
        self.assertEqual(gate.decide(state, "b", False), ("untested_code", None))
        state["code_tests"] = passed("b")
        self.assertEqual(gate.decide(state, "b", False), (None, None))

    def test_old_failure_reported_not_blocked(self):
        state = {"session_fp": "a", "tested_fp": "b", "results": {"TC-1": "fail"}, "previous": {"TC-1": "fail"}, "code_tests": passed("b")}
        self.assertEqual(gate.decide(state, "b", False), (None, "old_failures"))
