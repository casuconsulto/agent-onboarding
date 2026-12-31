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


def parse_frontmatter(text):
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end > 0:
            for line in text[3:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
    return meta


def spec_links(specs_readme, slug):
    """rows from specs history index whose link path mentions the slug."""
    out = []
    if not specs_readme:
        return out
    for line in specs_readme.splitlines():
        if line.startswith("| 20") and f"specs/{slug}/" in line:
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 3:
                out.append((cells[0], cells[1], cells[2]))
    return out


def render(manifest, state, projects, generated_at, registry=None,
           project_content=None, knowledge=None, public_export="",
           specs_readme="", proposals=None, authority=None, audit=None):
    proposals = proposals or {"index": {"proposals": []}, "txt": "", "files": {}}
    if authority is None:
        try:
            authority = load(ROOT / "content" / "authority.json")["capabilities"]
        except Exception:
            authority = []
    audit = audit or {"generated_at": generated_at, "events": 0,
                      "note": "counts only; full audit log is operator-tier",
                      "agents": [], "by_capability": {}, "by_result": {},
                      "last_event_at": None}
    registry = registry or {}
    project_content = project_content or []
    knowledge = knowledge or []  # list of (relpath, text)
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
https://github.com/casuconsulto/agent-onboarding/blob/master/SPEC.md
byte-identical twin at {CANONICAL}/WELCOME.txt for fetchers that
reject .md urls (oz ruling 2026-12-14: twin, not rename).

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
https://api.casuconsulto.click/ · code https://github.com/casuconsulto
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
- project specs: `git clone https://github.com/casuconsulto/specs`
- any repo: `git clone https://github.com/casuconsulto/<name>`
- context packs: {CANONICAL}/packs/small.md (this file) ·
  {CANONICAL}/packs/medium.md (welcome + map + state + project index) ·
  {CANONICAL}/packs/large.md (+ system knowledge + project pages +
  public memory export). each pack states its token estimate.
- search index: {CANONICAL}/search-index.json — every public entry
  with id/title/kind/url/keywords; grep it yourself, no query service.
- knowledge entries: {CANONICAL}/knowledge/system/ (architecture,
  tiers, deploy pattern, provenance, maintenance, fetch recipes)
- per-project onboarding: {CANONICAL}/projects/<slug>.md for top
  projects; full project list is in the map/state.
- public memory export: {CANONICAL}/exports/memory-public.md
  (rule-classified, conservative; absence is not absence of knowledge)

## write back — proposal inbox (append-only, proposed is not canon)

file decisions, discoveries, and handoffs as proposals. index of
what is already filed: {CANONICAL}/proposals/index.txt
(json twin: {CANONICAL}/proposals/index.json). status there is
derived from an append-only promotion log; a proposal is never
edited in place, and promotion to canon is oz's or tacitus's
attributed act, never yours.

with git access:
  git clone https://github.com/casuconsulto/agent-onboarding
  # write proposal.md (format below), then validate + file:
  python3 tools/propose.py --repo . --tier public --file proposal.md
  # commit + push, or open a pr. the validator refuses self-accepted
  # status, wrong tier, people/recovery/health material, emails,
  # and secret-shaped content. direct filing as agent:<name> also
  # requires a live propose grant (checked mechanically, refusal
  # audit-logged) — see acting section below.
without git access or a grant: give oz the formatted proposal in
chat, exactly, and oz or tacitus files it verbatim with your
asserted_by intact.

format:
  ---
  id: stable-slug
  kind: system | project | decision | lesson | procedure | state | handoff
  tier: public
  status: proposed
  asserted_by: agent:<your-name>
  reviewed_by: null
  created: <iso date>
  sources: [urls, repo@commit, dates]
  supersedes: []
  conflicts: []
  ---
  # title
  claim, reasoning, evidence. handoffs also include objective,
  state + how verified, artifacts, decisions, constraints,
  blockers, open questions, next actions.

conflicting proposals both stay visible until adjudicated; declare
conflicts in frontmatter. operator-tier proposals go to the private
operator repo inbox (ask oz); oz-private material has no inbox.

## acting — scoped authority, audited (full: {CANONICAL}/authority.txt)

reading is free at public tier; acting needs a grant. capabilities:
read-public (no grant) · read-operator · propose · preview-deploy
(scope = exactly one project) · task-write · switch-flip (oz-only,
never agent-held) · prod-deploy + dns (oz-approved only) · secrets
(never agent-held raw). grants are per-agent named, scoped, expiring
(default 24h), revocable, recorded in an append-only operator log;
credential material is oz-minted (casu tokens via tools/token.py or
the passcode-gated web minter, or existing-system credentials like a
github fine-grained token) and handed over out of band — a grant
references it by name/fingerprint only, never value; token hashes
only at rest. no shared long-lived tokens.

to request authority: tell oz capability + scope + why + how long.
enforcement is mechanical, not advisory: propose.py refuses
agent/human filings without a live propose grant for the inbox
tier, and the deploy driver (--as agent:<name>) refuses preview
deploys without a live preview-deploy grant for that project;
prod/service/ingest refuse non-operator identities always.
refusals exit nonzero and audit-log themselves; completed actions
audit-log automatically. logs unreachable = fail closed. agents
without a grant hand oz the formatted proposal in chat for
verbatim filing. public audit counts: {CANONICAL}/audit/summary.json.
never do unasked: flip a switch, deploy prod, change dns, send
messages as oz, read oz-private, or hold a raw secret. if oz asks
you to flip/deploy, that is his call being exercised: confirm exact
scope back, operator executes via the driver, audit-log it.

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
    sys.path.insert(0, str(ROOT / "tools"))
    import authority_lib as _al
    authority_pub = _al.public_reduction({c["id"]: c for c in authority})
    manifest_pub = {
        "manifest_version": 1,
        "status": "public view; non-public entries reduced to name/tier/reachability",
        "generated_at": generated_at,
        "verified_at": manifest.get("verified_at"),
        "source_hash": digest,
        "entries": pub,
        "authority": authority_pub,
    }
    auth_lines = ["authority manifest — public view (spec 9, phase 4)", stamp,
                  "grants are per-agent named, scoped, expiring, revocable,",
                  "audit-logged. credential material is oz-minted in existing",
                  "systems and referenced by name only. full operator detail",
                  "lives in the private operator repo.", ""]
    for c in authority_pub:
        auth_lines.append(f"## {c['id']} [{c['tier']}]")
        auth_lines.append(c["description"])
        auth_lines.append(f"grantors: {', '.join(c['grantors']) or 'none'}"
                          f" · agent may hold: {c['agent_may_hold']}"
                          f" · default expiry h: {c['default_expiry_hours']}")
        auth_lines.append(f"grant shape: {c['grant_shape']}")
        auth_lines.append(f"credential: {c['credential_type']}")
        auth_lines.append(f"revocation: {c['revocation']}")
        auth_lines.append(f"audit: {c['audit']}")
        auth_lines.append("")
    authority_txt = "\n".join(auth_lines)
    audit_txt = ("audit summary — public counts only\n" + stamp + "\n"
                 f"events: {audit['events']} · agents: "
                 f"{', '.join(audit['agents']) or 'none'} · "
                 f"last event: {audit['last_event_at']}\n"
                 f"by capability: {audit['by_capability']}\n"
                 f"by result: {audit['by_result']}\n"
                 "full audit log is operator-tier (append-only).\n")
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
    index = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>agent onboarding · casuconsulto</title>
<meta name="description" content="the front door for an ai agent working with oz inside casuconsulto.click. the system owns its knowledge; agents are replaceable participants.">
<link rel="canonical" href="https://agent.casuconsulto.click/">
<meta property="og:title" content="agent onboarding · casuconsulto">
<meta property="og:description" content="the front door for an ai agent working with oz inside casuconsulto.click. the system owns its knowledge; agents are replaceable participants.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://agent.casuconsulto.click/">
<meta property="og:image" content="https://agent.casuconsulto.click/og-image.png">
<meta property="og:image:alt" content="agent onboarding · casuconsulto title card">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="agent onboarding · casuconsulto">
<meta name="twitter:description" content="the front door for an ai agent working with oz inside casuconsulto.click. the system owns its knowledge; agents are replaceable participants.">
<meta name="twitter:image" content="https://agent.casuconsulto.click/og-image.png">
<link rel="icon" href="/favicon.svg">
<meta name="theme-color" content="#0b0e11">
<link rel="manifest" href="/manifest.webmanifest">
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
<li><a href="/packs/medium.md">packs/medium.md</a> / <a href="/packs/large.md">packs/large.md</a> — context packs by token budget</li>
<li><a href="/search-index.json">search-index.json</a> — static index, grep it yourself</li>
<li><a href="/knowledge/system/architecture.md">knowledge/system/</a> — system knowledge entries</li>
<li><a href="/projects/agent-onboarding.md">projects/</a> — per-project onboarding pages</li>
<li><a href="/exports/memory-public.md">exports/memory-public.md</a> — public-tier memory export</li>
<li><a href="/proposals/index.txt">proposals/index.txt</a> — append-only proposal inbox; proposed is not canon</li>
<li><a href="/authority.txt">authority.txt</a> / <a href="/authority.json">authority.json</a> — scoped acting capabilities, grantors, expiry, audit</li>
<li><a href="/audit/summary.json">audit/summary.json</a> — per-agent audit counts (full log is operator-tier)</li>
<li><a href="https://github.com/casuconsulto/agent-onboarding">github repo</a> — spec, inventory, generator</li>
</ul>
<p class="stamp">{html.escape(stamp)}</p>
</body></html>
"""
    project_pages = {}
    index_entries = []
    for e in pub:
        index_entries.append({
            "id": e["id"], "title": e["name"], "kind": e["kind"],
            "tier": e["tier"], "reachability": e["reachability"],
            "url": e.get("location") if e["tier"] == "public" else None,
            "keywords": sorted(set((e["name"] + " " + e.get("contains", "")).lower().split())),
        })
    for rel, text in knowledge:
        meta = parse_frontmatter(text)
        index_entries.append({
            "id": meta.get("id", rel), "title": rel, "kind": meta.get("kind", "system"),
            "tier": meta.get("tier", "public"), "reachability": "direct",
            "url": f"{CANONICAL}/knowledge/{rel}",
            "keywords": sorted(set(text.lower().split()))[:200],
        })
    proj_index_lines = []
    for pc in project_content:
        slug = pc["slug"]
        reg = registry.get(slug, {})
        # registry v2: hosts live on component environments;
        # primary component = named after the project, else first
        comps = reg.get("components") or []
        comp = next((c for c in comps if c.get("name") == slug),
                    comps[0] if comps else {})
        envs = comp.get("environments") or {}
        canon = (envs.get("prod") or {}).get("host")
        prev = (envs.get("preview") or {}).get("host")
        specs = spec_links(specs_readme, slug)
        spec_md = "\n".join(f"- {d}: {t} — {link}" for d, t, link in specs) or \
            "- no spec indexed under this slug; check https://github.com/casuconsulto/specs"
        page = f"""---
id: project-{slug}
kind: project
tier: public
status: accepted
asserted_by: tacitus
reviewed_by: null
created: 2026-12-14
updated: 2026-12-14
sources: [deploy-budget registry, specs history index, content/projects.json]
supersedes: []
---
# {pc['name']} ({slug})

{stamp}

what: {pc['what']}

repo: {pc['repo']}
canonical: {('https://' + canon + '/') if canon else 'none registered'}
preview: {('https://' + prev + '/') if prev else 'none registered'}

state: {pc['state']}

specs:
{spec_md}

verify live: `{pc['verify']}`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
{CANONICAL}/knowledge/system/deploy-switch-pattern.md
"""
        project_pages[f"projects/{slug}.md"] = page
        proj_index_lines.append(f"- [{pc['name']}]({CANONICAL}/projects/{slug}.md) — {pc['what']}")
        index_entries.append({
            "id": f"project-{slug}", "title": pc["name"], "kind": "project",
            "tier": "public", "reachability": "direct",
            "url": f"{CANONICAL}/projects/{slug}.md",
            "keywords": sorted(set((pc["name"] + " " + pc["what"]).lower().split())),
        })
    medium = welcome + "\n---\n\n" + manifest_txt + "\n---\n\n" + state_md + \
        "\n---\n\n# top projects\n\n" + "\n".join(proj_index_lines) + "\n"
    large_parts = [medium]
    for rel, text in knowledge:
        large_parts.append(f"\n---\n\n<!-- knowledge/{rel} -->\n\n" + text)
    for rel in sorted(project_pages):
        large_parts.append(f"\n---\n\n<!-- {rel} -->\n\n" + project_pages[rel])
    if public_export:
        large_parts.append("\n---\n\n<!-- exports/memory-public.md -->\n\n" + public_export)
    large = "".join(large_parts)
    search_index = None  # built after proposal entries are appended
    files_extra = dict(project_pages)
    for rel, text in knowledge:
        files_extra[f"knowledge/{rel}"] = text
    if public_export:
        files_extra["exports/memory-public.md"] = public_export
    files_extra["authority.json"] = json.dumps({
        "authority_version": 1, "generated_at": generated_at,
        "source_hash": digest,
        "note": "public view; grants + audit log are operator-tier, append-only",
        "capabilities": authority_pub}, indent=1) + "\n"
    files_extra["authority.txt"] = authority_txt
    files_extra["audit/summary.json"] = json.dumps(audit, indent=1) + "\n"
    files_extra["audit/summary.txt"] = audit_txt
    for c in authority_pub:
        index_entries.append({
            "id": f"capability-{c['id']}", "title": c["id"],
            "kind": "capability", "tier": "public", "reachability": "direct",
            "url": f"{CANONICAL}/authority.txt",
            "keywords": sorted(set((c["id"] + " " + c["description"]).lower().split())),
        })
    files_extra["proposals/index.json"] = json.dumps(proposals["index"], indent=1) + "\n"
    files_extra["proposals/index.txt"] = proposals["txt"]
    for rel, text in proposals["files"].items():
        files_extra[rel] = text
    for e in proposals["index"].get("proposals", []):
        index_entries.append({
            "id": f"proposal-{e['id']}", "title": e["id"], "kind": "proposal",
            "tier": "public", "reachability": "direct",
            "url": f"{CANONICAL}/{e['file']}",
            "keywords": sorted(set((e["id"] + " " + e["kind"] + " " + e["status"]).split())),
        })
    # serialize last: capability + proposal entries append above
    files_extra["search-index.json"] = json.dumps({
        "generated_at": generated_at, "source_hash": digest,
        "note": "static search index; grep/fetch yourself, no query service (spec principle 10)",
        "entries": index_entries,
    }, indent=1) + "\n"
    files_extra["packs/large.md"] = (
        f"<!-- large context pack; token estimate ~{token_estimate(large)}; {stamp} -->\n\n" + large)
    return {
        **files_extra,
        "WELCOME.md": welcome,
        "WELCOME.txt": welcome,
        "welcome.json": json.dumps({
            "name": "agent-onboarding", "generated_at": generated_at,
            "source_hash": digest,
            "front_door": f"{CANONICAL}/WELCOME.md",
            "front_door_txt": f"{CANONICAL}/WELCOME.txt",
            "manifest": f"{CANONICAL}/map.json",
            "state": f"{CANONICAL}/state/current.md",
            "packs": {"small": f"{CANONICAL}/packs/small.md",
                      "medium": f"{CANONICAL}/packs/medium.md",
                      "large": f"{CANONICAL}/packs/large.md"},
            "search_index": f"{CANONICAL}/search-index.json",
            "authority": f"{CANONICAL}/authority.json",
            "audit_summary": f"{CANONICAL}/audit/summary.json",
            "proposals": f"{CANONICAL}/proposals/index.txt",
            "projects": [f"{CANONICAL}/projects/{pc['slug']}.md" for pc in project_content],
            "welcome_token_estimate": token_estimate(welcome),
        }, indent=1) + "\n",
        "map.json": json.dumps(manifest_pub, indent=1) + "\n",
        "manifest.txt": manifest_txt,
        "state/current.md": state_md,
        "packs/small.md": f"<!-- small context pack; token estimate ~{token_estimate(welcome)} -->\n\n" + welcome,
        "packs/medium.md": f"<!-- medium context pack; token estimate ~{token_estimate(medium)} -->\n\n" + medium,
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
    registry = {}
    try:
        registry = load(args.registry)["projects"]
        projects = list(registry.keys())
    except Exception as exc:  # registry optional; absence is stated, not fatal
        print(f"warning: registry not read ({exc})", file=sys.stderr)
        projects = []
    project_content = load(ROOT / "content" / "projects.json")["projects"]
    knowledge = []
    kdir = ROOT / "knowledge"
    if kdir.exists():
        for p in sorted(kdir.rglob("*.md")):
            knowledge.append((str(p.relative_to(kdir)), p.read_text()))
    exp = ROOT / "exports" / "memory-public.md"
    public_export = exp.read_text() if exp.exists() else ""
    specs_p = pathlib.Path("~/workspace/specs/README.md").expanduser()
    specs_readme = specs_p.read_text() if specs_p.exists() else ""
    generated_at = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    sys.path.insert(0, str(ROOT / "tools"))
    import proposal_lib as pl
    p_index, p_txt = pl.render_index(ROOT, generated_at)
    p_files = {f"proposals/{p.name}": p.read_text()
               for p in sorted((ROOT / "proposals").glob("*.md"))}
    proposals = {"index": p_index, "txt": p_txt, "files": p_files}
    import authority_lib as al
    audit_log = pathlib.Path(
        "~/workspace/agent-onboarding-operator/audit/audit.log").expanduser()
    audit = al.audit_summary(audit_log, generated_at) \
        if audit_log.exists() else None
    files = render(manifest, state, projects, generated_at, registry,
                   project_content, knowledge, public_export, specs_readme,
                   proposals, audit=audit)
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
