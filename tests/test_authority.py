#!/usr/bin/env python3
"""acting tier: grants refuse correctly, audit stays public-safe."""
import datetime
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import authority_lib as al  # noqa: E402

NOW = datetime.datetime(2026, 12, 14, 2, 30, tzinfo=datetime.timezone.utc)
AGENT = "agent:drill-substitute"


class TestAuthority(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.glog = str(pathlib.Path(self.tmp.name) / "grants.log")
        self.alog = str(pathlib.Path(self.tmp.name) / "audit.log")
        self.caps = al.load_authority()

    def tearDown(self):
        self.tmp.cleanup()

    def issue(self, cap="preview-deploy", scope="agent-onboarding",
              by="tacitus", hours=2, ref="none: local tooling drill"):
        return al.issue_grant(self.glog, self.caps, AGENT, cap, scope, by,
                              ref, "test", hours, now=NOW)

    def test_manifest_covers_spec_capabilities(self):
        self.assertEqual(
            set(self.caps),
            {"read-public", "read-operator", "propose", "preview-deploy",
             "task-write", "switch-flip", "prod-deploy", "dns", "secrets"})
        self.assertFalse(self.caps["switch-flip"]["agent_may_hold"])
        self.assertFalse(self.caps["secrets"]["agent_may_hold"])
        self.assertEqual(self.caps["prod-deploy"]["grantors"], ["oz"])
        self.assertEqual(self.caps["dns"]["grantors"], ["oz"])

    def test_issue_check_revoke_cycle(self):
        ev = self.issue()
        ok, gid, _ = al.check(self.glog, self.caps, AGENT,
                              "preview-deploy", "agent-onboarding", NOW)
        self.assertTrue(ok); self.assertEqual(gid, ev["grant_id"])
        al.revoke_grant(self.glog, ev["grant_id"], "tacitus", now=NOW)
        ok, _gid, why = al.check(self.glog, self.caps, AGENT,
                                 "preview-deploy", "agent-onboarding", NOW)
        self.assertFalse(ok); self.assertIn("revoked", why)

    def test_expired_grant_refused(self):
        self.issue(hours=1)
        later = NOW + datetime.timedelta(hours=2)
        ok, _gid, why = al.check(self.glog, self.caps, AGENT,
                                 "preview-deploy", "agent-onboarding", later)
        self.assertFalse(ok); self.assertIn("expired", why)

    def test_out_of_scope_refused(self):
        self.issue()
        ok, _gid, why = al.check(self.glog, self.caps, AGENT,
                                 "preview-deploy", "blog", NOW)
        self.assertFalse(ok); self.assertIn("out of scope", why)

    def test_switch_flip_never_agent_held(self):
        with self.assertRaises(ValueError):
            self.issue(cap="switch-flip", scope="agent-onboarding", by="oz")
        ok, _gid, why = al.check(self.glog, self.caps, AGENT,
                                 "switch-flip", "agent-onboarding", NOW)
        self.assertFalse(ok); self.assertIn("never agent-held", why)

    def test_prod_deploy_requires_oz_grantor(self):
        with self.assertRaises(ValueError):
            self.issue(cap="prod-deploy", by="tacitus")
        self.issue(cap="prod-deploy", by="oz", hours=4)

    def test_wildcard_preview_scope_refused(self):
        with self.assertRaises(ValueError):
            self.issue(scope="*")

    def test_secret_shaped_credential_ref_refused(self):
        with self.assertRaises(ValueError):
            self.issue(ref="ghp_" + "a" * 30)
        with self.assertRaises(ValueError):
            self.issue(ref="mail me at someone@example.com")

    def test_expiry_cap_enforced(self):
        with self.assertRaises(ValueError):
            self.issue(hours=1000)

    def test_read_public_needs_no_grant(self):
        ok, gid, _ = al.check(self.glog, self.caps, AGENT,
                              "read-public", "welcome", NOW)
        self.assertTrue(ok); self.assertIsNone(gid)

    def test_audit_append_list_summary_public_safe(self):
        ev = self.issue()
        al.audit_append(self.alog, AGENT, "preview-deploy", "deploy",
                        "agent-onboarding", "ok", ev["grant_id"],
                        "token observed", now=NOW)
        al.audit_append(self.alog, AGENT, "switch-flip", "flip",
                        "agent-onboarding", "refused", None,
                        "oz-only", now=NOW)
        events = al.audit_list(self.alog, agent=AGENT)
        self.assertEqual(len(events), 2)
        s = al.audit_summary(self.alog, "2026-12-14T03:00:00Z")
        self.assertEqual(s["events"], 2)
        self.assertEqual(s["by_result"], {"ok": 1, "refused": 1})
        blob = str(s)
        self.assertNotIn("agent-onboarding", blob)  # no targets leak
        self.assertNotIn("token observed", blob)    # no details leak

    def test_audit_secret_shaped_refused(self):
        with self.assertRaises(ValueError):
            al.audit_append(self.alog, AGENT, "propose", "file", "x",
                            "ok", None, "sk-" + "b" * 30, now=NOW)

    def test_public_reduction_fields_only(self):
        red = al.public_reduction(self.caps)
        self.assertEqual(len(red), 9)
        for c in red:
            self.assertEqual(set(c), set(al.PUBLIC_FIELDS))
            self.assertNotIn("max_expiry_hours", c)


if __name__ == "__main__":
    unittest.main()
