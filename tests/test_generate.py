#!/usr/bin/env python3
import json
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import generate  # noqa: E402

DENYLIST = ["sponsor", "cravings", "sabrina", "medication", "iop ",
            "recovery meeting", "ghp_", "sk-", "bearer ey", "-----begin"]
SECRET_RE = re.compile(r"(ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|-----BEGIN)")


class GenerateTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = generate.load(ROOT / "manifest.json")
        cls.state = generate.load(ROOT / "content" / "public-state.json")
        cls.files = generate.render(cls.manifest, cls.state,
                                    ["blog", "rng"], "2026-12-14T00:00:00Z")

    def test_welcome_token_budget(self):
        self.assertLessEqual(generate.token_estimate(self.files["WELCOME.md"]), 4000)

    def test_non_public_entries_reduced(self):
        pub = json.loads(self.files["manifest.json"])
        for e in pub["entries"]:
            if e["tier"] != "public":
                self.assertEqual(set(e), {"id", "name", "kind", "tier", "reachability"}, e)

    def test_no_denylist_or_secrets(self):
        for rel, text in self.files.items():
            low = text.lower()
            for term in DENYLIST:
                self.assertNotIn(term, low, f"{term!r} in {rel}")
            self.assertIsNone(SECRET_RE.search(text), rel)

    def test_links_well_formed(self):
        for rel, text in self.files.items():
            for url in re.findall(r"https://[^\s)\"'<>]+", text):
                self.assertRegex(url, r"^https://[a-z0-9.-]+\.[a-z]{2,}(/\S*)?$", url)

    def test_stamp_and_unknown_present(self):
        self.assertIn("generated ", self.files["state/current.md"])
        self.assertIn("unknown / not checked", self.files["state/current.md"])
        self.assertIn("what you cannot reach", self.files["WELCOME.md"])

    def test_no_external_fonts(self):
        self.assertNotIn("fonts.googleapis", self.files["index.html"])
        self.assertNotIn("http://", self.files["index.html"])


if __name__ == "__main__":
    unittest.main()
