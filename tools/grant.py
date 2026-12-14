#!/usr/bin/env python3
"""scoped grants (spec 9, phase 4). log lives in the operator repo.

usage:
  grant.py --log PATH issue --agent agent:x --capability preview-deploy \
      --scope agent-onboarding --issued-by tacitus \
      --credential-ref 'github fine-grained token: agent-x-preview' \
      --reason '...' [--hours 24]
  grant.py --log PATH revoke --grant-id g-... --by tacitus
  grant.py --log PATH list
  grant.py --log PATH check --agent agent:x --capability preview-deploy \
      --scope agent-onboarding [--now 2026-12-14T03:00:00Z]
check exits 0 when allowed, 1 when refused (reason printed either way)."""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import authority_lib as al  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--log", required=True)
sub = ap.add_subparsers(dest="cmd", required=True)
i = sub.add_parser("issue")
i.add_argument("--agent", required=True); i.add_argument("--capability", required=True)
i.add_argument("--scope", required=True); i.add_argument("--issued-by", required=True)
i.add_argument("--credential-ref", required=True); i.add_argument("--reason", required=True)
i.add_argument("--hours", type=float)
r = sub.add_parser("revoke")
r.add_argument("--grant-id", required=True); r.add_argument("--by", required=True)
sub.add_parser("list")
c = sub.add_parser("check")
c.add_argument("--agent", required=True); c.add_argument("--capability", required=True)
c.add_argument("--scope", required=True); c.add_argument("--now")
a = ap.parse_args()
caps = al.load_authority()
try:
    if a.cmd == "issue":
        ev = al.issue_grant(a.log, caps, a.agent, a.capability, a.scope,
                            a.issued_by, a.credential_ref, a.reason, a.hours)
        print(f"issued {ev['grant_id']}: {ev['agent']} {ev['capability']} "
              f"scope={ev['scope']} expires {ev['expires_at']}")
    elif a.cmd == "revoke":
        al.revoke_grant(a.log, a.grant_id, a.by)
        print(f"revoked {a.grant_id}")
    elif a.cmd == "list":
        for g in al.read_grants(a.log).values():
            state = "revoked" if g["revoked_at"] else "live"
            print(f"{g['grant_id']} [{state}] {g['agent']} {g['capability']} "
                  f"scope={g['scope']} issued_by={g['issued_by']} "
                  f"expires={g['expires_at']} ref={g['credential_ref']!r}")
    elif a.cmd == "check":
        now = al.parse_iso(a.now) if a.now else None
        ok, gid, why = al.check(a.log, caps, a.agent, a.capability,
                                a.scope, now)
        print(f"{'ALLOWED' if ok else 'REFUSED'}: {why}")
        raise SystemExit(0 if ok else 1)
except ValueError as e:
    print(f"REFUSED: {e}", file=sys.stderr)
    raise SystemExit(1)
