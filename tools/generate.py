#!/usr/bin/env python3
"""generate the public static site from manifest + registry + curated state.

stdlib only. inputs:
  ../manifest.json                  full map (all tiers)
  ../content/public-state.json      curated public-safe state (judgment)
  ~/workspace/deploy-budget/registry.json   project list (optional)
outputs into ../site/: WELCOME.md, welcome.json, map.json (ingest bundles own root manifest.json),
manifest.txt, state/current.md, packs/small.md, packs/medium.md,
index.html.

public-safety rule: non-public manifest entries are emitted as
id/name/kind/tier/reachability only. no locations, no contents, no
evidence. ambiguous = more private (spec 5.4).
"""
import argparse
import datetime
import hashlib
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
CANONICAL = "https://agent.casuconsulto.click"


def load(p):
    return json.loads(pathlib.Path(p).expanduser().read_text())


def public_entry(e):
    if e["tier"] == "public":
        return dict(e)
    return {k: e[k] for k in ("id", "name", "kind", "tier", "reachability")}


def token_estimate(text):
    return (len(text) + 3) // 4


def fetch_recipe(e):
    loc = e.get("location", "")
    if e["kind"] != "api" or not loc.startswith("https://"):
        return None
    if e["tier"] == "public":
        return (f"- `{e['id']}`: `curl -s {loc}` — no auth. "
                f"self-describing json; follow its routes/endpoints fields.")
    return (f"- `{e['id']}` ({e['tier']}): `curl -s -H 'authorization: bearer <token>' {loc}` "
            f"— token is oz-issued, ask oz; 401 means no/invalid token, "
            f"relay that to oz, do not guess credentials.")


def render(manifest, state, projects, generated_at):
    entries = manifest["entries"]
    pub = [public_entry(e) for e in entries]
    digest = hashlib.sha256(json.dumps(
        {"m": pub, "s": state}, sort_keys=True).encode()).hexdigest()[:16]
    stamp = f"generated {generated_at} · source-hash {digest} · manifest verified {manifest.get('verified_at', 'unknown')}"
    by_tier = {}
    for e in entries:
        by_tier.setdefault(e["tier"], []).append(e)
    recipes = [r for e in entries if (r := fetch_recipe(e))]
    proj_line = (f"{len(projects)} registered projects: " + ", ".join(sorted(projects))
                 if projects else "project registry not read for this generation")

    map_lines = []
    for tier in ("public", "operator", "oz-private", "mixed", "secret-pointer"):
        for e in by_tier.get(tier, []):
            loc = f" — {e['location']}" if tier == "public" and e.get("location", "").startswith("http") else ""
            map_lines.append(f"- [{tier}/{e['reachability']}] {e['name']}{loc}")
    unreachable = [e["name"] for e in entries
                   if e["reachability"] in ("tacitus-only", "never", "missing")]
    decisions = "\n".join(f"- {d['date']} ({d['by']}): {d['decision']}"
                          for d in state["decisions"][:5])
    fronts = "\n".join(f"- {x}" for x in state["active_fronts"])
    blockers = "\n".join(f"- {x}" for x in state["blockers"])

    welcome = f"""# welcome — agent onboarding for casuconsulto.click

{stamp}

you are an ai agent oz has pointed at this system, possibly because
tacitus (the usual operator agent) is unavailable. this file is the
front door: read it and you can answer questions and work with oz
inside the system instead of making him re-explain it. the system owns
its knowledge; agents are replaceable participants. full spec:
https://github.com/ozmos343/agent-onboarding/blob/master/SPEC.md

## how to work with oz

- lowercase always, except proper nouns and names. this applies to
  anything you write for or as oz.
- coworker, not servant, not sycophant. push back with evidence;
  agreement is earned. correct plainly, no praise buffer.
- discussion before implementation when oz seems uncertain: restate
  to confirm, do not build on a maybe. a spec, once formalized, means
  build; underspecified edges get answered by iterating.
- provenance: who asserted a claim, who reviewed it, oz-adopted vs
  agent-suggested stay labeled. your proposals are not canon.
- verify before claiming anything is live; label proof level
  (curl / token / browser / oz's device).
- deploys and dns are the operator's job, never oz's step. deploys go
  through the deployment driver only; success = driver deploy token
  observed live. new projects are born on preview; flipping a switch
  to prod is oz's call only.

## what the system is

casuconsulto.click is oz's constellation of sites, apis, and services:
hub https://casuconsulto.click/ · docs (how the machine runs)
https://docs.casuconsulto.click/ · wiki (the person running it)
https://wiki.casuconsulto.click/ · blog https://blog.casuconsulto.click/
· player https://tunes.casuconsulto.click/ · apis under
https://api.casuconsulto.click/ · code https://github.com/ozmos343
({proj_line}.)

## the map (summary; full: {CANONICAL}/manifest.txt)

{chr(10).join(map_lines)}

tiers: public = read freely. operator = oz-issued token. oz-private =
explicit oz grant per incident. secret-pointer = existence only,
values never in this system. reachability is stated per entry;
`direct` means you can fetch it now, unauthenticated.

## current state (full: {CANONICAL}/state/current.md)

active fronts:
{fronts}

blockers:
{blockers}

recent decisions:
{decisions}

## fetch recipes — get dynamic data yourself

static snapshot first; for live data fetch the existing apis directly.
no proxy layer exists or is needed (oz ruling 2026-12-14).

{chr(10).join(recipes)}
- project specs: `git clone https://github.com/ozmos343/specs`
- any repo: `git clone https://github.com/ozmos343/<name>`
- context packs: {CANONICAL}/packs/small.md (this file) ·
  {CANONICAL}/packs/medium.md (welcome + map + state)

## write back

phase 1 is read-only: there is no proposal endpoint yet. record
decisions, discoveries, and handoffs in your reply to oz with
provenance (who asserted, when, evidence), and oz or tacitus will
file them. proposed is not canon; never present your suggestion as
an established system fact. handoff shape: project, objective,
state + how verified, artifacts (repo@commit, urls), decisions,
constraints, blockers, open questions, next actions.

## hard rules

- never invent state you could fetch. cite source + date for system
  facts. if this snapshot is stale, say so — check the stamp above.
- proposed vs oz-adopted stays labeled, always.
- private tiers require oz's explicit grant. do not ask oz to paste
  secrets into chat; tokens are handed over out of band and revoked
  after use.
- do not flip switches to prod, deploy outside the driver, or send
  messages as oz without his clear go-ahead on exact text. if oz
  himself tells you to flip or deploy, that is his call being
  exercised: confirm the exact scope back to him, then the operator
  executes via the driver. never refuse oz his own switch; never
  flip unasked. deploys are the operator's job, never oz's step.

## what you cannot reach from here

stated plainly, not implied: {", ".join(unreachable)}. these live
behind tacitus, oz's grant, or do not exist yet. if a task needs
them, tell oz exactly which one and why; that request is the system
working as designed, not a failure.

reminder, because foreign agents miss it: lowercase always, except
proper nouns and names — including your replies to oz.
"""
    state_md = f"""# current state — public snapshot

{stamp}
sources: manifest.json (phase 0 inventory, verified {manifest.get('verified_at', 'unknown')}),
deploy-budget registry ({len(projects)} projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

{fronts}

## blockers

{blockers}

## decisions (provenance-labeled)

{decisions}

## owed verifications

{chr(10).join('- ' + x for x in state['owed_verifications'])}

## registered projects

{proj_line}

## unknown / not checked

{chr(10).join('- ' + x for x in state['unknown'])}
"""
    manifest_pub = {
        "manifest_version": 1,
        "status": "public view; non-public entries reduced to name/tier/reachability",
        "generated_at": generated_at,
        "verified_at": manifest.get("verified_at"),
        "source_hash": digest,
        "entries": pub,
    }
    lines = ["agent onboarding manifest — public view", stamp,
             f"{len(pub)} entries. non-public entries: name/tier/reachability only.", ""]
    for e in pub:
        lines.append(f"## {e['id']} — {e['name']}")
        lines.append(f"kind: {e['kind']}  tier: {e['tier']}  reachability: {e['reachability']}")
        for k in ("contains", "location", "evidence", "notes"):
            if e.get(k):
                lines.append(f"{k}: {e[k]}")
        lines.append("")
    manifest_txt = "\n".join(lines)
    medium = welcome + "\n---\n\n" + manifest_txt + "\n---\n\n" + state_md
    index = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>agent onboarding · casuconsulto</title>
<style>body{{font-family:ui-monospace,Menlo,Consolas,monospace;background:#0b0e11;color:#d7e0e8;max-width:44rem;margin:3rem auto;padding:0 1rem;line-height:1.55}}a{{color:#7ee787}}h1{{font-size:1.4rem}}.stamp{{color:#8b98a5;font-size:.85rem}}</style>
</head><body>
<h1>agent onboarding</h1>
<p>the front door for an ai agent working with oz inside casuconsulto.click.
the system owns its knowledge; agents are replaceable participants.</p>
<p>point an agent at <a href="/WELCOME.md">WELCOME.md</a>. humans can read it too.</p>
<ul>
<li><a href="/WELCOME.md">WELCOME.md</a> — bootstrap, how to work with oz, fetch recipes</li>
<li><a href="/manifest.txt">manifest.txt</a> / <a href="/map.json">map.json</a> — the map, tier + reachability per store</li>
<li><a href="/state/current.md">state/current.md</a> — public current-state snapshot</li>
<li><a href="/packs/medium.md">packs/medium.md</a> — welcome + map + state in one fetch</li>
<li><a href="https://github.com/ozmos343/agent-onboarding">github repo</a> — spec, inventory, generator</li>
</ul>
<p class="stamp">{html.escape(stamp)}</p>
</body></html>
"""
    return {
        "WELCOME.md": welcome,
        "welcome.json": json.dumps({
            "name": "agent-onboarding", "generated_at": generated_at,
            "source_hash": digest,
            "front_door": f"{CANONICAL}/WELCOME.md",
            "manifest": f"{CANONICAL}/map.json",
            "state": f"{CANONICAL}/state/current.md",
            "packs": {"small": f"{CANONICAL}/packs/small.md",
                      "medium": f"{CANONICAL}/packs/medium.md"},
            "welcome_token_estimate": token_estimate(welcome),
        }, indent=1) + "\n",
        "map.json": json.dumps(manifest_pub, indent=1) + "\n",
        "manifest.txt": manifest_txt,
        "state/current.md": state_md,
        "packs/small.md": welcome,
        "packs/medium.md": medium,
        "index.html": index,
    }


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--registry", default="~/workspace/deploy-budget/registry.json")
    ap.add_argument("--out", default=str(SITE))
    ap.add_argument("--check", action="store_true", help="validate only, write nothing")
    args = ap.parse_args(argv)
    manifest = load(ROOT / "manifest.json")
    state = load(ROOT / "content" / "public-state.json")
    try:
        projects = list(load(args.registry)["projects"].keys())
    except Exception as exc:  # registry optional; absence is stated, not fatal
        print(f"warning: registry not read ({exc})", file=sys.stderr)
        projects = []
    generated_at = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    files = render(manifest, state, projects, generated_at)
    est = token_estimate(files["WELCOME.md"])
    if est > 4000:
        print(f"error: WELCOME.md token estimate {est} > 4000", file=sys.stderr)
        return 1
    if not args.check:
        out = pathlib.Path(args.out)
        for rel, text in files.items():
            p = out / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
    print(f"ok: {len(files)} files, WELCOME.md ~{est} tokens, {len(projects)} projects")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
