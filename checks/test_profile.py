"""Run the public profile checker against disposable Markdown copies."""
from pathlib import Path
from shutil import copytree
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ProfileTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.copy = Path(tmp.name) / "profile"
        copytree(ROOT, self.copy, ignore=lambda *_: [".git", "__pycache__"])

    def check(self, ok):
        proc = subprocess.run([sys.executable, "-X", "utf8", "checks/profile.py"],
                              cwd=self.copy, capture_output=True, encoding="utf-8")
        self.assertEqual(proc.returncode == 0, ok, proc.stderr)
        return proc.stderr

    def test_published_pages(self):
        self.check(True)

    def test_unknown_project_links_in_notes(self):
        for dest in ("https://github.com/dassin-alan/not-listed/blob/main/README.md",
                     "https://dassin-alan.github.io/not-listed/index.html#tour"):
            with self.subTest(dest=dest):
                (self.copy / "notes/example.md").write_text(f"[old]({dest})", encoding="utf-8")
                self.assertIn("outside public catalog", self.check(False))

    def test_language_parity(self):
        with (self.copy / "README.md").open("a", encoding="utf-8") as stream:
            stream.write("\n[duplicate](PROJECTS.md)\n")
        self.assertIn("different link targets", self.check(False))

    def test_missing_local_image(self):
        image = self.copy / "images/driving.png"
        image.rename(image.with_suffix(".old"))
        self.assertIn("driving.png", self.check(False))
