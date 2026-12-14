#!/usr/bin/env python3
"""file a proposal into the append-only inbox (spec 8).

enforcement (phase 4 follow-through, oz approved 2026-12-14):
filing as agent:<name> or human:<name> requires a live `propose`
grant covering the inbox tier (scope = public|operator), checked
mechanically via authority_lib.enforce() against the operator
repo grants log (env AGENT_ONBOARDING_GRANTS_LOG /
AGENT_ONBOARDING_AUDIT_LOG / AGENT_ONBOARDING_OPERATOR_DIR, default
~/workspace/agent-onboarding-operator). refusal exits nonzero and
is audit-logged; a successful filing audit-logs ok with the grant
id. oz/tacitus filings are exempt (operators). foreign agents
without a grant use the documented chat-filing route: hand oz the
formatted proposal, oz/tacitus files it verbatim. --check is pure
validation: no grant check, no audit, nothing filed.

usage: propose.py --repo PATH --tier public|operator --file proposal.md
       propose.py --repo PATH --tier public --check --file proposal.md"""
import argparse, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import authority_lib as al
import proposal_lib as pl
ap = argparse.ArgumentParser(); ap.add_argument("--repo", required=True)
ap.add_argument("--tier", required=True, choices=["public", "operator"])
ap.add_argument("--file", required=True); ap.add_argument("--check", action="store_true")
ap.add_argument("--grants-log", help="override grants log path (default: env/operator repo)")
ap.add_argument("--audit-log", help="override audit log path (default: env/operator repo)")
a = ap.parse_args(); text = pathlib.Path(a.file).read_text()
meta, _b, errors = pl.validate(text, a.tier)
if errors:
    print("REFUSED: " + "; ".join(errors), file=sys.stderr); raise SystemExit(1)
if a.check:
    print(f"ok: {meta['id']} fileable in {a.tier} inbox"); raise SystemExit(0)
ok, gid, why = al.enforce(meta["asserted_by"], "propose", a.tier,
                          "file-proposal", meta["id"],
                          grants_log=a.grants_log, audit_log=a.audit_log)
if not ok:
    print(f"REFUSED: no live propose grant for {meta['asserted_by']} "
          f"scope={a.tier}: {why} (refusal audit-logged; agents "
          "without a grant hand the proposal to oz in chat for "
          "verbatim filing)", file=sys.stderr)
    raise SystemExit(1)
try:
    dest = pl.file_proposal(a.repo, a.tier, text)
except ValueError as e:
    al.audit_outcome(meta["asserted_by"], "propose", "file-proposal",
                     meta["id"], "failed", gid, str(e),
                     audit_log=a.audit_log)
    print(f"REFUSED: {e}", file=sys.stderr); raise SystemExit(1)
al.audit_outcome(meta["asserted_by"], "propose", "file-proposal",
                 meta["id"], "ok", gid, f"{a.tier} inbox via propose.py",
                 audit_log=a.audit_log)
print(f"filed: {dest} (status proposed; promotion is a separate act)")
