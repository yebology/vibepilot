from helpers import Project
import duplicates
import release_check


class Extras(Project):
    def test_duplicates(self):
        self.write("a.py", "TAX_RATE = 0.11\n")
        other = self.write("b.py", "VAT = 0.11\n")
        self.assertEqual(len(duplicates.warnings(self.root, other)), 1)

    def test_release_is_never_ready_with_unchecked_tests(self):
        rows = {name: status for name, status, _ in release_check.automatic(self.root)}
        self.assertEqual(rows["All tests pass"], "unchecked")
