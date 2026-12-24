import subprocess

from helpers import FAKE_KEY, Project
import guard


class Guard(Project):
    def rule(self, tool, **tool_input):
        return guard.check(tool, tool_input, self.root)

    def test_secret_in_code(self):
        self.assertEqual(self.rule("Write", file_path="a.js", content=f"const k='{FAKE_KEY}'"), ("deny", "secret"))
        self.assertEqual(self.rule("Bash", command=f"echo {FAKE_KEY} > a"), ("deny", "secret"))
        self.assertIsNone(self.rule("Write", file_path=".env", content=f"K={FAKE_KEY}"))
        self.assertIsNotNone(self.rule("Write", file_path=".env.example", content=f"K={FAKE_KEY}"))
        self.assertIsNone(self.rule("Write", file_path="a.py", content="password = 'your-password-here'"))

    def test_env_in_git(self):
        self.assertEqual(self.rule("Bash", command="git add .env"), ("deny", "env_git"))
        self.assertIsNone(self.rule("Bash", command="git add .env.example"))
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        self.write("config.js", f"x='{FAKE_KEY}'")
        self.assertEqual(self.rule("Bash", command="git add -A && git commit -m x"), ("deny", "secret"))

    def test_risky_commands_ask(self):
        for command in ("rm -rf data", "psql -c 'DROP TABLE users'", "DELETE FROM users;",
                        "git push --force", "git push -f origin main", "git reset --hard", "vercel --prod"):
            self.assertEqual(self.rule("Bash", command=command)[0], "ask", command)
        for command in ("ls -la", "git push origin main", "DELETE FROM users WHERE id=1", "rm a.txt"):
            self.assertIsNone(self.rule("Bash", command=command), command)

    def test_state_files_protected(self):
        self.assertEqual(self.rule("Edit", file_path=str(self.vp / "state.json"), new_string="{}")[0], "ask")
