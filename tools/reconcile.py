#!/usr/bin/env python3
"""outage reconciliation report (spec 8).
usage: reconcile.py --repo PATH --since 2026-12-14 [--out report.md]"""
import argparse, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import proposal_lib as pl
ap = argparse.ArgumentParser(); ap.add_argument("--repo", required=True)
ap.add_argument("--since", required=True); ap.add_argument("--out")
a = ap.parse_args(); report = pl.reconcile(a.repo, a.since)
if a.out: pathlib.Path(a.out).write_text(report)
print(report, end="")
