#!/usr/bin/env python3
"""oz token minter: hash-only at rest, scopes/expiry/revoke enforced,
grants integration, list redaction."""
import datetime
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import authority_lib as al  # noqa: E402
import token_lib as tl  # noqa: E402

NOW = datetime.datetime(2026, 12, 14, 11, 30,
                        tzinfo=datetime.timezone.utc)
AGENT = "agent:throwaway-test"


class TestToken(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.log = str(pathlib.Path(self.tmp.name) / "grants.log")
        self.caps = al.load_authority()

    def tearDown(self):
        self.tmp.cleanup()

    def mint(self, scopes=("context:operator", "propose"), ttl=24,
             by="oz", agent=AGENT, now=NOW):
        return tl.mint(self.log, self.caps, agent, list(scopes), ttl,
                       issued_by=by, note="test", now=now)

    def test_mint_check_roundtrip_and_grants(self):
        token, rec = self.mint()
        self.assertTrue(token.startswith("casu_tok_"))
        self.assertGreaterEqual(len(token), len("casu_tok_") + 40)
        ok, got, _ = tl.verify_token(self.log, token,
                                     "context:operator", NOW)
        self.assertTrue(ok)
        self.assertEqual(got["token_id"], rec["token_id"])
        # capability scopes became real grants the doors honor
        ok, _gid, _ = al.check(self.log, self.caps, AGENT,
                               "read-operator", "anything", NOW)
        self.assertTrue(ok)
        ok, _gid, _ = al.check(self.log, self.caps, AGENT,
                               "propose", "operator", NOW)
        self.assertTrue(ok)

    def test_hash_only_at_rest(self):
        token, _rec = self.mint()
        raw = pathlib.Path(self.log).read_text()
        self.assertNotIn(token, raw)
        self.assertNotIn(token[len("casu_tok_"):], raw)
        self.assertIn(tl._hash(token), raw)  # hash present, that's all

    def test_wrong_and_malformed_token(self):
        self.mint()
        ok, _r, why = tl.verify_token(
            self.log, "casu_tok_" + "A" * 43, None, NOW)
        self.assertFalse(ok); self.assertIn("unknown", why)
        ok, _r, why = tl.verify_token(self.log, "hunter2", None, NOW)
        self.assertFalse(ok); self.assertIn("prefix", why)

    def test_expired_and_revoked(self):
        token, rec = self.mint(ttl=1)
        later = NOW + datetime.timedelta(hours=2)
        ok, _r, why = tl.verify_token(self.log, token, None, later)
        self.assertFalse(ok); self.assertIn("expired", why)
        tl.revoke_token(self.log, token_id=rec["token_id"], now=NOW)
        ok, _r, why = tl.verify_token(self.log, token, None, NOW)
        self.assertFalse(ok); self.assertIn("revoked", why)
        # linked grants die with the token
        ok, _gid, _ = al.check(self.log, self.caps, AGENT,
                               "read-operator", "anything", NOW)
        self.assertFalse(ok)

    def test_scope_mismatch(self):
        token, _rec = self.mint(scopes=("context:public",))
        ok, _r, why = tl.verify_token(self.log, token,
                                      "context:operator", NOW)
        self.assertFalse(ok); self.assertIn("out of scope", why)

    def test_oz_private_gate(self):
        with self.assertRaises(ValueError):  # tacitus cannot mint it
            self.mint(scopes=("context:oz-private",), by="tacitus")
        with self.assertRaises(ValueError):  # ttl cap
            self.mint(scopes=("context:oz-private",), ttl=48)
        token, rec = self.mint(scopes=("context:oz-private",), ttl=4)
        ok, _r, _ = tl.verify_token(self.log, token,
                                    "context:oz-private", NOW)
        self.assertTrue(ok)
        self.assertEqual(rec["grant_ids"], [])  # no capability grant

    def test_refusals_append_nothing(self):
        for scopes, by in [(("switch-flip",), "oz"),
                           (("secrets",), "oz"),
                           (("preview-deploy",), "oz"),  # no slug
                           (("nope",), "oz"),
                           (("prod-deploy",), "tacitus")]:
            with self.assertRaises(ValueError):
                self.mint(scopes=scopes, by=by)
        self.assertFalse(pathlib.Path(self.log).exists())

    def test_preview_deploy_slug_scope(self):
        _token, rec = self.mint(scopes=("preview-deploy:blog",), ttl=2)
        ok, _gid, _ = al.check(self.log, self.caps, AGENT,
                               "preview-deploy", "blog", NOW)
        self.assertTrue(ok)
        ok, _gid, _ = al.check(self.log, self.caps, AGENT,
                               "preview-deploy", "other", NOW)
        self.assertFalse(ok)

    def test_list_redaction_and_revoke_by_agent(self):
        token, _rec = self.mint()
        rows = tl.list_tokens(self.log, NOW)
        self.assertEqual(len(rows), 1)
        blob = str(rows)
        self.assertNotIn(token, blob)
        self.assertNotIn(tl._hash(token), blob)  # fingerprint only
        self.assertEqual(rows[0]["state"], "live")
        done = tl.revoke_token(self.log, agent=AGENT, now=NOW)
        self.assertEqual(len(done), 1)
        self.assertEqual(tl.list_tokens(self.log, NOW)[0]["state"],
                         "revoked")

    def test_ttl_parse(self):
        self.assertEqual(tl.parse_ttl("30m"), 0.5)
        self.assertEqual(tl.parse_ttl("24h"), 24)
        self.assertEqual(tl.parse_ttl("7d"), 168)
        self.assertEqual(tl.parse_ttl(None), 24)


if __name__ == "__main__":
    unittest.main()
