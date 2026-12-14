#!/usr/bin/env python3
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import classify_export as c  # noqa: E402

DENY = c.HEALTH_TERMS + ["example person"]


def entry(text, source="MEMORY.md", title="t"):
    return {"source": source, "heading": "", "lines": [text],
            "text": text, "title": title}


class ClassifyTest(unittest.TestCase):
    def test_denylist_forces_private(self):
        tier, reasons, _ = c.classify(entry("- talked with example person"), DENY)
        self.assertEqual(tier, "oz-private")
        self.assertTrue(reasons[0].startswith("denylist:"))

    def test_health_term_forces_private(self):
        tier, _, _ = c.classify(entry("- sponsor meeting notes, deploy later"), DENY)
        self.assertEqual(tier, "oz-private")

    def test_person_in_title_forces_private(self):
        tier, reasons, _ = c.classify(
            entry("- music song suno", title="Lisa week 1"), DENY, {"lisa"})
        self.assertEqual(tier, "oz-private")
        self.assertTrue(reasons[0].startswith("person-in-title:"))

    def test_no_signal_defaults_private_ambiguous(self):
        tier, _, amb = c.classify(entry("- something happened"), DENY)
        self.assertEqual(tier, "oz-private")
        self.assertTrue(amb)

    def test_operator_signal(self):
        tier, _, _ = c.classify(entry("- deploy via driver, registry updated"), DENY)
        self.assertEqual(tier, "operator")

    def test_operator_plus_public_stays_operator(self):
        tier, _, amb = c.classify(
            entry("- blog deploy to casuconsulto.click via driver"), DENY)
        self.assertEqual(tier, "operator")
        self.assertTrue(amb)

    def test_agents_md_never_public(self):
        tier, _, _ = c.classify(
            entry("- music song suno blog essay", source="AGENTS.md"), DENY)
        self.assertEqual(tier, "operator")

    def test_strong_public(self):
        tier, _, amb = c.classify(entry("- suno music song lyrics"), DENY)
        self.assertEqual(tier, "public")
        self.assertTrue(amb)  # public by rule is always review-flagged


if __name__ == "__main__":
    unittest.main()
