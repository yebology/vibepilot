import json
import subprocess
import sys

from helpers import FAKE_KEY, ROOT, Project


class Hooks(Project):
    def hook(self, name, **data):
        out = subprocess.run([sys.executable, str(ROOT / "hooks" / name)], input=json.dumps(data),
                             capture_output=True, text=True, check=True,
                             env={"CLAUDE_PROJECT_DIR": str(self.root), "PATH": "/usr/bin:/bin"}).stdout
        return json.loads(out) if out.strip() else None

    def test_session_change_stop_flow(self):
        self.hook("session.py", source="startup")
        self.hook("prompt.py", prompt="please build this page")
        self.assertIsNone(self.hook("stop.py", stop_hook_active=False))
        self.write("app.py", "print(1)\n")
        self.assertEqual(self.hook("stop.py", stop_hook_active=False)["decision"], "block")
        self.assertIn("Unchecked", self.hook("stop.py", stop_hook_active=True)["systemMessage"])

    def test_pre_tool_and_repeated_complaint(self):
        out = self.hook("pre_tool.py", tool_name="Write", tool_input={"file_path": "a.js", "content": FAKE_KEY})
        self.assertEqual(out["hookSpecificOutput"]["permissionDecision"], "deny")
        self.hook("pre_tool.py", tool_name="Write", tool_input={"file_path": str(self.root / ".env"), "content": "A=1"})
        self.assertIn(".env", (self.root / ".gitignore").read_text().splitlines())
        self.assertIsNone(self.hook("prompt.py", prompt="the save button still errors"))
        self.assertIn("loop-breaker", json.dumps(self.hook("prompt.py", prompt="save button error again")))
