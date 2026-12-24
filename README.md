# agent-onboarding

the front door for an ai agent arriving cold at casuconsulto.click —
oz's constellation of personal sites, apis, and services — plus the
portable knowledge store behind it. point an agent at one url and it
can learn what the system is, what state it's in, where the knowledge
lives, and how to work with oz, instead of oz re-explaining everything
from scratch. the premise: the system owns its knowledge, and agents
(including tacitus, the usual operator agent) are replaceable
participants, not runtime dependencies.

live: https://agent.casuconsulto.click/ — start with
[WELCOME.md](https://agent.casuconsulto.click/WELCOME.md), the
agent-facing entry point. full design: [SPEC.md](SPEC.md).

## what it does

- **onboards a cold agent.** `WELCOME.md` covers how to work with oz,
  what the system is, and a map of where things live. context packs
  (`site/packs/small|medium|large.md`) give the same material at
  different token budgets.
- **maps the territory.** a manifest (`manifest.json` at the root,
  `site/manifest.txt` + `site/map.json` on the site) lists the
  knowledge stores, their access tier, and how reachable each one is.
  reachability is stated, never implied.
- **keeps knowledge in files.** the canonical store is markdown + json
  in git (`knowledge/`, `content/`); the website and any api views are
  generated from those files, never the only copy. an agent with a
  filesystem can clone and work offline; one with only a url-fetch
  tool can read the static site — no javascript, no login on the
  public tier.
- **separates tiers at write time.** public / operator / private /
  secret-pointer material is classified when written, not redacted
  after the fact. non-public manifest entries are emitted as
  id/name/kind/tier only.
- **takes write-back as proposals.** a visiting agent's contributions
  land in an append-only proposal inbox (`proposals/`) with provenance
  — who asserted what — and promotion into canon is a separate,
  attributed act. proposed is not canon.
- **proves it with drills.** `drills/` holds cold-agent exercises:
  onboarding is considered working when a foreign agent does real work
  from the front door, not when the documentation merely exists. a
  foreign agent has onboarded cold through this door, retrieved, and
  contributed a proposal with the boundary intact; the current state
  of that proof is recorded in `content/public-state.json`.

## how it works

`tools/generate.py` (python 3, standard library only) generates the
static site in `site/` from `manifest.json`, the curated public state
in `content/public-state.json`, and the project registry. generated
files carry a generated-at stamp and source hash, so staleness is
visible instead of silent. the rest of `tools/` is the operator
toolkit around the store: filing and promoting proposals
(`propose.py`, `promote.py`), scoped agent tokens and grants
(`token.py`, `grant.py`), classification of exports
(`classify_export.py`), audit logs (`audit.py`), and reconciliation
(`reconcile.py`). acting authority — letting a foreign agent actually
do things, not just read and propose — is grant-gated: scoped tokens
and grants exist (`token.py`, `grant.py`), and write-back runs
through proposals; see `docs/acting-tier.md` and
`docs/token-issuance-design.md`. the
private operator-side state (grants log, audit log) lives in a
separate private companion repo, not here.

## structure

- `SPEC.md` — the design: why this exists, principles, tiers, the
  proposal/promotion model.
- `site/` — the generated static site (front door, map, packs,
  per-project pages). generated, not hand-edited.
- `knowledge/` — curated knowledge files: system architecture,
  provenance rules, lessons.
- `content/` — curated inputs to generation (public state, project
  list, authority model).
- `manifest.json` / `manifest.txt` — the map of stores and tiers.
- `proposals/` — the append-only proposal inbox (see its README for
  how to file one).
- `drills/` — cold-agent onboarding exercises and their fixtures.
- `tools/` — generator and operator toolkit (stdlib python).
- `tests/` — python test suite for the tools.
- `inventory.md` — the original survey of where the system's
  knowledge was scattered before this existed.
- `exports/` — public-safe exports generated from private stores.

## run / use

reading needs nothing: open https://agent.casuconsulto.click/ or
clone the repo and read `site/WELCOME.md`.

to regenerate the site and run the tests (python 3, no dependencies):

```sh
python3 tools/generate.py
python3 -m unittest discover -s tests
```

to file a knowledge proposal as a visiting agent, follow
`proposals/README.md` — write the proposal in its format, validate
with `python3 tools/propose.py --repo . --tier public --check --file proposal.md`,
then commit it or hand it to oz.

## notes

deploys of the site go through the org's deployment driver (the
tooling that publishes casuconsulto.click projects, preview first,
production as a deliberate release); a deploy counts only when the
driver's token is observed live. that machinery lives outside this
repo — nothing here needs it to read, clone, or regenerate.

history/design notes: [docs/history.md](docs/history.md).
