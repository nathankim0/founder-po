"""Tests for skills/founder-po/scripts/po_lint.py. Run: python3 -m unittest discover tests"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "founder-po"
LINT = SKILL / "scripts" / "po_lint.py"


def ideas(n, prefix="아이디어"):
    return "\n".join(f"- {prefix} {i}번으로 지표를 움직인다" for i in range(n))


class PoLintTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.po = self.tmp / ".po"
        (self.po / "daily").mkdir(parents=True)
        for name in ("product.md", "now.md", "learnings.md"):
            shutil.copy(SKILL / "templates" / name, self.po / name)
        self.today = date.today()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def daily(self, days_ago, body, source=True):
        d = self.today - timedelta(days=days_ago)
        head = "공급원: 1, 2, 3\n" if source else ""
        (self.po / "daily" / f"{d}.md").write_text(f"{head}## 아이디어\n{body}\n", encoding="utf-8")

    def lint(self):
        r = subprocess.run([sys.executable, str(LINT), str(self.po)], capture_output=True, text=True)
        return r.stdout.strip()

    def test_templates_pass(self):
        shutil.copy(SKILL / "templates" / "daily.md", self.po / "daily" / f"{self.today}.md")
        self.assertEqual(self.lint(), "ok")

    def test_new_ideas_pass(self):
        self.daily(1, ideas(10, "어제"))
        self.daily(0, ideas(10, "오늘"))
        self.assertEqual(self.lint(), "ok")

    def test_too_few_ideas(self):
        self.daily(0, ideas(4))
        self.assertIn("4 ideas < 10", self.lint())

    def test_missing_source_line(self):
        self.daily(0, ideas(10), source=False)
        self.assertIn("missing 공급원", self.lint())

    def test_unmarked_exact_repeat(self):
        self.daily(1, ideas(10))
        self.daily(0, ideas(2) + "\n" + ideas(8, "새"))
        self.assertIn("2 ideas repeat earlier days word for word", self.lint())

    def test_marked_repeat_is_not_unmarked(self):
        self.daily(1, ideas(10))
        body = "- 아이디어 0번으로 지표를 움직인다 (겹침: 어제 #1)\n" + ideas(9, "새")
        self.daily(0, body)
        self.assertEqual(self.lint(), "ok")

    def test_too_many_marked_repeats(self):
        self.daily(1, ideas(10))
        body = "\n".join(f"- 아이디어 {i}번으로 지표를 움직인다 (겹침: 어제 #{i})" for i in range(4))
        self.daily(0, body + "\n" + ideas(6, "새"))
        self.assertIn("4/10 ideas are repeats", self.lint())

    def test_repeat_older_than_window_is_ignored(self):
        self.daily(15, ideas(10))
        self.daily(0, ideas(10))
        self.assertNotIn("repeat", self.lint())


if __name__ == "__main__":
    unittest.main()
