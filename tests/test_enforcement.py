#!/usr/bin/env python3
"""enforcement wiring: propose.py calls enforce(), refusals audit-logged."""
import datetime
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import authority_lib as al  # noqa: E402

PROPOSE = ROOT / "tools" / "propose.py"
AGENT = "agent:enforcement-test"


def proposal(pid, asserted_by):
    return f"""---
id: {pid}
kind: lesson
tier: public
status: proposed
asserted_by: {asserted_by}
reviewed_by: null
created: 2026-12-14
sources: [tests/test_enforcement.py]
supersedes: []
conflicts: []
---
# enforcement test proposal {pid}

filed by the enforcement test suite to prove the grant door works
mechanically: no grant, expired grant, and revoked grant filings
are refused and audit-logged; a live grant filing passes.
"""


class TestProposeEnforcement(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = pathlib.Path(self.tmp.name)
        self.repo = base / "repo"; self.repo.mkdir()
        self.glog = base / "grants.log"
        self.alog = base / "audit.log"
        self.caps = al.load_authority()
        self.n = 0

    def tearDown(self):
        self.tmp.cleanup()

    def file(self, asserted_by=AGENT, pid=None):
        self.n += 1
        pid = pid or f"enforcement-test-{self.n}"
        f = pathlib.Path(self.tmp.name) / f"{pid}.md"
        f.write_text(proposal(pid, asserted_by))
        r = subprocess.run(
            [sys.executable, str(PROPOSE), "--repo", str(self.repo),
             "--tier", "public", "--file", str(f),
             "--grants-log", str(self.glog),
             "--audit-log", str(self.alog)],
            capture_output=True, text=True)
        return r, pid

    def audit(self):
        return al.audit_list(self.alog)

    def issue(self, hours=2, now=None, scope="public"):
        return al.issue_grant(self.glog, self.caps, AGENT, "propose",
                              scope, "tacitus", "none: test", "test",
                              hours, now=now)

    def test_no_grant_refused_and_audit_logged(self):
        self.glog.write_text("")  # log exists, no grants in it
        r, pid = self.file()
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("REFUSED", r.stderr)
        self.assertFalse(list((self.repo / "proposals").glob("*.md"))
                         if (self.repo / "proposals").exists() else [])
        ev = self.audit()
        self.assertEqual(len(ev), 1)
        self.assertEqual(ev[0]["result"], "refused")
        self.assertEqual(ev[0]["agent"], AGENT)
        self.assertEqual(ev[0]["target"], pid)

    def test_missing_grants_log_fails_closed(self):
        r, _pid = self.file()  # glog never created
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("failing closed", r.stderr)
        self.assertEqual(self.audit()[0]["result"], "refused")

    def test_expired_grant_refused(self):
        past = datetime.datetime.now(datetime.timezone.utc) \
            - datetime.timedelta(hours=3)
        self.issue(hours=1, now=past)
        r, _pid = self.file()
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("expired", r.stderr)
        self.assertEqual(self.audit()[-1]["result"], "refused")

    def test_wrong_scope_refused(self):
        self.issue(scope="operator")
        r, _pid = self.file()
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("out of scope", r.stderr)

    def test_valid_grant_passes_and_audits_ok(self):
        ev = self.issue()
        r, pid = self.file()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        filed = list((self.repo / "proposals").glob("*.md"))
        self.assertEqual(len(filed), 1)
        audit = self.audit()
        self.assertEqual(audit[-1]["result"], "ok")
        self.assertEqual(audit[-1]["grant_id"], ev["grant_id"])
        self.assertEqual(audit[-1]["target"], pid)

    def test_revoked_grant_refused_after_passing(self):
        ev = self.issue()
        r, _ = self.file()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        al.revoke_grant(self.glog, ev["grant_id"], "tacitus")
        r, _ = self.file()
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("revoked", r.stderr)
        self.assertEqual([e["result"] for e in self.audit()],
                         ["ok", "refused"])

    def test_operator_exempt_no_grant_no_audit(self):
        for who in ("tacitus", "oz"):
            r, _pid = self.file(asserted_by=who)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.audit(), [])


if __name__ == "__main__":
    unittest.main()
