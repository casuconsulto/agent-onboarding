#!/usr/bin/env python3
"""file a proposal into the append-only inbox (spec 8).
usage: propose.py --repo PATH --tier public|operator --file proposal.md
       propose.py --repo PATH --tier public --check --file proposal.md"""
import argparse, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import proposal_lib as pl
ap = argparse.ArgumentParser(); ap.add_argument("--repo", required=True)
ap.add_argument("--tier", required=True, choices=["public", "operator"])
ap.add_argument("--file", required=True); ap.add_argument("--check", action="store_true")
a = ap.parse_args(); text = pathlib.Path(a.file).read_text()
meta, _b, errors = pl.validate(text, a.tier)
if errors:
    print("REFUSED: " + "; ".join(errors), file=sys.stderr); raise SystemExit(1)
if a.check:
    print(f"ok: {meta['id']} fileable in {a.tier} inbox"); raise SystemExit(0)
try:
    dest = pl.file_proposal(a.repo, a.tier, text)
except ValueError as e:
    print(f"REFUSED: {e}", file=sys.stderr); raise SystemExit(1)
print(f"filed: {dest} (status proposed; promotion is a separate act)")
