#!/usr/bin/env python3
"""promote / reject / leave unresolved (spec 8). attributed, logged.
usage: promote.py --repo PATH --id ID --action promoted|rejected|unresolved --by oz|tacitus --reason "..." """
import argparse, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import proposal_lib as pl
ap = argparse.ArgumentParser(); ap.add_argument("--repo", required=True)
ap.add_argument("--id", required=True)
ap.add_argument("--action", required=True, choices=["promoted", "rejected", "unresolved"])
ap.add_argument("--by", required=True, choices=["oz", "tacitus"])
ap.add_argument("--reason", default="")
a = ap.parse_args()
try:
    ev = pl.act(a.repo, a.id, a.action, a.by, a.reason)
except ValueError as e:
    print(f"REFUSED: {e}", file=sys.stderr); raise SystemExit(1)
print(f"{ev['action']}: {ev['id']} by {ev['by']}" + (f" -> {ev['canon']}" if ev["canon"] else ""))
