from helpers import Project, case
import report


class Report(Project):
    def test_escape_and_order(self):
        data = {"testcases": [case(module="Safe", status="pass"),
                              case("TC-002", module="Broken", status="fail", actual="<img onerror=x>")]}
        html = report.render(data, self.vp)
        self.assertNotIn("<img onerror", html)
        self.assertLess(html.index("Broken"), html.index("Safe"))
        self.assertIn("<details open>", html)
