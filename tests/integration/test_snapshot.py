from helpers import Project
import snapshot


class Snapshot(Project):
    def test_deleted_file_comes_back(self):
        keep = self.write("a.txt", "satu")
        snapshot.save(self.root)
        keep.unlink()
        new = self.write("b.txt", "new")
        self.assertIsNotNone(snapshot.restore(self.root))
        self.assertEqual(keep.read_text(), "satu")
        self.assertFalse(new.exists())
        self.assertFalse((self.root / ".git").exists())
