#!/usr/bin/env python3
"""render manifest.txt from manifest.json and validate entries."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
m = json.loads((root / 'manifest.json').read_text())
assert m['manifest_version'] == 1
tiers = {'public','operator','oz-private','secret-pointer','mixed'}
reach = {'direct','api','snapshot-only','tacitus-only','never','missing','unknown'}
ids = set()
for e in m['entries']:
    assert e['id'] not in ids, e['id']; ids.add(e['id'])
    assert e['tier'] in tiers, e
    assert e['reachability'] in reach, e
    for k in ('name','kind','contains','location','evidence'):
        assert e.get(k), (e['id'], k)
lines = [
    'agent onboarding manifest (draft, phase 0)',
    f"generated from manifest.json; verified_at {m['verified_at']}",
    f"{len(m['entries'])} entries. tiers: public / operator / oz-private / secret-pointer / mixed.",
    'reachability is for a foreign agent today, unauthenticated, no oz grant.',
    '',
]
for e in m['entries']:
    lines += [f"## {e['id']} — {e['name']}",
              f"kind: {e['kind']}  tier: {e['tier']}  reachability: {e['reachability']}",
              f"contains: {e['contains']}",
              f"location: {e['location']}",
              f"evidence: {e['evidence']}"]
    if e.get('notes'): lines.append(f"notes: {e['notes']}")
    lines.append('')
(root / 'manifest.txt').write_text('\n'.join(lines))
print(f"ok: {len(m['entries'])} entries, manifest.txt written")
