#!/usr/bin/env python3
"""per-agent audit log (spec 9, phase 4). log lives in the operator repo.

usage:
  audit.py --log PATH append --agent agent:x --capability preview-deploy \
      --action deploy --target agent-onboarding --result ok \
      [--grant-id g-...] [--detail 'token observed live']
  audit.py --log PATH list [--agent agent:x] [--since ISO]
  audit.py --log PATH summary   # public-safe counts, json"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import authority_lib as al  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--log", required=True)
sub = ap.add_subparsers(dest="cmd", required=True)
x = sub.add_parser("append")
x.add_argument("--agent", required=True); x.add_argument("--capability", required=True)
x.add_argument("--action", required=True); x.add_argument("--target", required=True)
x.add_argument("--result", required=True, choices=sorted(al.RESULTS))
x.add_argument("--grant-id"); x.add_argument("--detail", default="")
y = sub.add_parser("list")
y.add_argument("--agent"); y.add_argument("--since")
sub.add_parser("summary")
a = ap.parse_args()
try:
    if a.cmd == "append":
        ev = al.audit_append(a.log, a.agent, a.capability, a.action,
                             a.target, a.result, a.grant_id, a.detail)
        print(f"audited {ev['at']} {ev['agent']} {ev['capability']} "
              f"{ev['action']} {ev['target']} -> {ev['result']}")
    elif a.cmd == "list":
        for e in al.audit_list(a.log, a.agent, a.since):
            print(f"{e['at']} {e['agent']} {e['capability']} {e['action']} "
                  f"{e['target']} -> {e['result']} grant={e['grant_id']} "
                  f"{e['detail']}")
    elif a.cmd == "summary":
        print(json.dumps(al.audit_summary(a.log, al.now_iso()), indent=1))
except ValueError as e:
    print(f"REFUSED: {e}", file=sys.stderr)
    raise SystemExit(1)
