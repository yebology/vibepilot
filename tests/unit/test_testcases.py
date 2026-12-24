import json

from helpers import ROOT, Project, case
import common
import testcases


class TestCases(Project):
    def test_requirement_coverage_and_lock(self):
        self.write(".vibepilot/requirements.md", "- R1: a\n- R2: b\n")
        common.write_json(self.vp / "testcases.json", {"testcases": [case()]})
        self.assertIn("R2: has no test case", testcases.check(self.root))
        data = {"testcases": [case(), case("TC-002", requirement="R2")]}
        common.write_json(self.vp / "testcases.json", data)
        self.assertEqual(testcases.check(self.root), [])
        data["testcases"][0]["expected"] = "anything"
        common.write_json(self.vp / "testcases.json", data)
        self.assertTrue(testcases.check(self.root))
        self.assertEqual(testcases.check(self.root, ["TC-001"]), [])

    def test_example_seeds_are_valid(self):
        for name in ("shop", "notes"):
            seed = ROOT / "examples" / name / "seed"
            data = json.loads((seed / "testcases.json").read_text())
            self.assertEqual(testcases.validate(data, (seed / "requirements.md").read_text()), [], name)
