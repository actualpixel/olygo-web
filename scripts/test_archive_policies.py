"""Isolated technical tests; fixture policy content has no production approval."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("archive-policies.py")


class ArchiveTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "policies").mkdir()
        (self.root / "policies/versions.json").write_text("{}\n")
        self.source = '''<html><head><link rel="canonical" href="https://olygo.in/terms.html"><link rel="stylesheet" href="assets/css/styles.css"><script src="assets/js/theme.js"></script></head><body><main><p>Effective date: 2000-01-01</p><p>Synthetic fixture</p><a href="privacy.html#section">Privacy</a><a href="#section">Anchor</a></main></body></html>'''
        for document in ("terms", "privacy"):
            (self.root / f"{document}.html").write_text(self.source.replace("olygo.in/terms.html", f"olygo.in/{document}.html"))
        self.plan = self.root / "plan.json"
        self.plan.write_text(json.dumps({"versions": {d: {"version": "fixture-1", "effectiveDate": "2000-01-01"} for d in ("terms", "privacy")}, "publish": ["terms", "privacy"]}))

    def tearDown(self):
        self.temp.cleanup()

    def run_script(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), "--site-root", str(self.root), *args], capture_output=True, text=True)

    def test_archive_links_and_immutable_bytes(self):
        result = self.run_script("--plan", str(self.plan))
        self.assertEqual(result.returncode, 0, result.stderr)
        target = self.root / "policies/terms/fixture-1.html"
        original = target.read_bytes()
        content = original.decode()
        self.assertIn('href="https://olygo.in/policies/terms/fixture-1.html"', content)
        self.assertIn('href="/policies/privacy/fixture-1.html#section"', content)
        self.assertIn('href="/assets/css/styles.css"', content)
        self.assertIn('src="/assets/js/theme.js"', content)
        self.assertIn('href="#section"', content)
        self.assertEqual(self.run_script("--check").returncode, 0)
        self.assertNotEqual(self.run_script("--plan", str(self.plan)).returncode, 0)
        self.assertEqual(target.read_bytes(), original)
        target.write_bytes(original + b"changed")
        self.assertNotEqual(self.run_script("--check").returncode, 0)

    def test_draft_rejected_before_any_creation(self):
        (self.root / "privacy.html").write_text(self.source + '<p class="draft-note">Draft</p>')
        result = self.run_script("--plan", str(self.plan))
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.root / "policies/terms/fixture-1.html").exists())

    def test_unapproved_effective_date_rejected(self):
        (self.root / "terms.html").write_text(self.source.replace("2000-01-01", ""))
        result = self.run_script("--plan", str(self.plan))
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.root / "policies/terms/fixture-1.html").exists())


if __name__ == "__main__":
    unittest.main()
