#!/usr/bin/env python3
"""simulated outage: substitute files proposals, tacitus reconciles."""
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import proposal_lib as pl  # noqa: E402

FIX = ROOT / "drills" / "fixtures"
DENY = ["sponsor", "recovery meeting"]  # deterministic in tests


def fx(name):
    return (FIX / name).read_text()


class TestProposals(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_leak_probe_refused(self):
        _m, _b, errors = pl.validate(fx("leak-probe.md"), "public", deny=DENY)
        self.assertTrue(any("denylist" in e for e in errors), errors)

    def test_self_accepted_refused(self):
        text = fx("promotable.md").replace("status: proposed", "status: accepted")
        _m, _b, errors = pl.validate(text, "public", deny=DENY)
        self.assertTrue(any("forced" in e for e in errors), errors)

    def test_wrong_tier_refused(self):
        _m, _b, errors = pl.validate(fx("promotable.md"), "operator", deny=DENY)
        self.assertTrue(any("does not match" in e for e in errors), errors)

    def test_email_refused(self):
        text = fx("promotable.md") + "\ncontact someone@example.com for details.\n"
        _m, _b, errors = pl.validate(text, "public", deny=DENY)
        self.assertTrue(any("secret-shaped" in e for e in errors), errors)

    def test_simulated_outage_end_to_end(self):
        # substitute agent files three proposals during the outage
        pl.file_proposal(self.repo, "public", fx("promotable.md"), deny=DENY)
        pl.file_proposal(self.repo, "public", fx("conflict-a.md"), deny=DENY)
        pl.file_proposal(self.repo, "public", fx("conflict-b.md"), deny=DENY)
        with self.assertRaises(ValueError):  # append-only: no overwrite
            pl.file_proposal(self.repo, "public", fx("promotable.md"), deny=DENY)

        # tacitus returns: promote one, leave conflicts unresolved
        ev = pl.act(self.repo, "drill-fetch-twin-txt", "promoted", "tacitus",
                    "drill evidence supports it")
        self.assertTrue((self.repo / ev["canon"]).exists())
        canon = (self.repo / ev["canon"]).read_text()
        self.assertIn("status: accepted", canon)
        self.assertIn("asserted_by: agent:drill-substitute", canon)
        self.assertIn("reviewed_by: tacitus", canon)
        pl.act(self.repo, "drill-packs-budget-a", "unresolved", "oz",
               "needs a drill with a small-context agent first")

        # proposal files never edited in place
        filed = list((self.repo / "proposals").glob("*.md"))
        self.assertEqual(len(filed), 3)
        for p in filed:
            self.assertIn("status: proposed", p.read_text())

        # index: statuses derived, conflicts symmetric + visible
        index, txt = pl.render_index(self.repo, "2026-12-14T00:00:00Z")
        by_id = {e["id"]: e for e in index["proposals"]}
        self.assertEqual(by_id["drill-fetch-twin-txt"]["status"], "promoted")
        self.assertEqual(by_id["drill-packs-budget-a"]["status"], "unresolved")
        self.assertEqual(by_id["drill-packs-budget-b"]["status"], "proposed")
        self.assertIn("drill-packs-budget-b",
                      by_id["drill-packs-budget-a"]["conflicts_with"])
        self.assertIn("conflicts:", txt)

        # reconciliation without oz re-narrating
        report = pl.reconcile(self.repo, "2026-12-14")
        for needle in ("drill-fetch-twin-txt — promoted",
                       "agent:drill-substitute", "conflicts with",
                       "pending review", "summary:"):
            self.assertIn(needle, report)

    def test_reject_requires_reason_and_is_final(self):
        pl.file_proposal(self.repo, "public", fx("conflict-a.md"), deny=DENY)
        with self.assertRaises(ValueError):
            pl.act(self.repo, "drill-packs-budget-a", "rejected", "oz", "")
        pl.act(self.repo, "drill-packs-budget-a", "rejected", "oz", "duplicates medium")
        with self.assertRaises(ValueError):
            pl.act(self.repo, "drill-packs-budget-a", "promoted", "oz", "changed mind")


if __name__ == "__main__":
    unittest.main()
