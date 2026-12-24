import sys

from helpers import ROOT, Project
import code_quality
import code_tests
import common
import guard


class Quality(Project):
    def test_new_comments_rejected_old_ones_kept(self):
        path = self.write("a.py", "# old\nx = 1\n")
        edit = {"file_path": str(path), "old_string": "x = 1", "new_string": "x = 2"}
        self.assertIsNone(guard.check("Edit", edit, self.root))
        edit["new_string"] = "x = 2  # new"
        self.assertEqual(guard.check("Edit", edit, self.root), ("deny", "comment"))
        self.assertTrue(code_quality.comments(".py", 'def f():\n    """doc"""\n'))
        self.assertTrue(code_quality.comments(".js", "let a = 1 // why"))
        self.assertEqual(code_quality.comments(".js", "const u = 'http://x'; s.split(/\\//)"), [])
        self.assertEqual(code_quality.comments(".py", "#!/usr/bin/env python3\nx = '# no'\n"), [])

    def test_long_function_warning(self):
        body = "def f():\n" + "    x = 1\n" * 40
        self.assertEqual(len(code_quality.long_functions(".py", body)), 1)
        js = "function g() {\n" + "  a();\n" * 40 + "}\n"
        self.assertEqual(len(code_quality.long_functions(".js", js)), 1)

    def test_code_test_results_follow_the_code(self):
        self.assertEqual(code_tests.run(self.root, "unit", [sys.executable, "-c", "pass"]), 0)
        state = common.load_state(self.root)
        self.assertEqual(code_tests.missing(state, common.fingerprint(self.root)), ["integration"])
        self.assertEqual(code_tests.missing(state, "changed"), ["unit", "integration"])

    def test_own_code_follows_the_rules(self):
        for path in [p for d in ("scripts", "hooks", "tests", "examples") for p in (ROOT / d).rglob("*.*") if p.suffix in (".py", ".js", ".css")]:
            text = path.read_text()
            self.assertEqual(code_quality.comments(path.suffix, text), [], path)
            self.assertEqual(code_quality.long_functions(path.suffix, text), [], path)
            self.assertEqual(code_quality.long_file(path.suffix, text), [], path)
