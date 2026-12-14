# phase 0 inventory — 2026-12-14

status: phase 0 deliverable. verified 2026-12-14 ~00:35 cst from the vm
(local filesystem checks + unauthenticated https probes + gh cli).
proof level: local disk + curl-equivalent probes. not a foreign-agent
drill; reachability claims are "reachable unauthenticated from here",
which phase 1 must re-verify from outside tacitus's environment.

## headline findings

1. **the knowledge exists; the map doesn't.** at least 25 distinct
   stores hold system knowledge. none is indexed by a single
   agent-facing manifest. a substitute agent tonight would have found
   the public sites and repos and missed everything that makes tacitus
   tacitus.
2. **the most valuable stores are tacitus-only.** MEMORY.md (252kb),
   ~/memory/ (125 files, 22mb), AGENTS.md (44kb), people/groups pages
   (79 files), goals workspaces, chat history, and every connector
   (gmail, calendar, drive, messenger, ...) are reachable only through
   tacitus/muse today. this is the single-agent dependency, measured.
3. **tier mixing is real and structural.** MEMORY.md interleaves public
   system facts, operator procedures, and oz-private material in one
   file. it cannot be exported as-is at any tier. classification is
   the hard core of phase 2, not a detail.
4. **public surface is healthy.** hub, docs, wiki, blog, tunes all
   200 unauthenticated. specs + agent-onboarding repos public. gh
   lists 66 public repos under ozmos343.
5. **api surface is partially self-describing.** api root (gigglebitch),
   /cads/, /blog return json service descriptions unauthenticated.
   /tasks/, /budget/, /ssr/ return 401 json (exist, gated — correct).
   /player/ 404s at that path (player api exists elsewhere; exact
   namespace to pin down). /onboard/ does not exist yet (404, expected).
   agent.casuconsulto.click does not resolve/serve yet (expected).
6. **deploy registry is the best existing manifest.** 48 projects,
   manifest_version 1, declarative, with canonical/preview hosts and
   verify urls. phase 1 should generate project entries from it, not
   hand-write a parallel list.
7. **~/knowledge/ is gone from the vm.** the nov knowledge-base
   (falsifiable insight entries) does not exist here. either it lives
   on the laptop or it died. spec section 5.1 revives the shape;
   phase 0 flags the original as missing, not assumed.
8. **goals workspaces are huge and mixed.** ~/workspace/goals is
   4,912 files / 3.2gb including media and build artifacts. knowledge
   is in there (GOAL.md files, specs) but inseparable from bulk
   without an index. export = GOAL.md + named docs, never the tree.

## store-by-store

tier = classification of contents. reachability = for a foreign agent
today, unauthenticated, no oz grant. sizes verified 2026-12-14.

| store | tier | reachability | evidence |
|---|---|---|---|
| casuconsulto.click (hub) | public | direct | 200 |
| docs.casuconsulto.click | public | direct | 200 |
| wiki.casuconsulto.click | public | direct | 200 |
| blog.casuconsulto.click | public (drafts gated) | direct | 200, 0 published |
| tunes.casuconsulto.click | public | direct | 200 |
| github ozmos343 (66 public repos) | public | direct | gh list |
| specs history repo | public | direct | 200, 101 specs |
| agent-onboarding repo (this) | public | direct | 200 |
| code-primer pilot page | public, unlisted | direct if url known | 200 |
| deploy-budget registry.json (48 projects) | operator | tacitus-only (vm file); switch state via budget api 401 | local, 55 files |
| api root / gigglebitch api | public | direct | 200 json, self-describing |
| api /blog | public read, gated drafts | direct | 200 json |
| api /cads | oz-private contents, public description | direct (redaction exists) | 200 json, 27 entries |
| api /tasks | operator/oz-private | api, token required | 401 json |
| api /budget | operator | api, token required | 401 json |
| api /ssr | operator | api, token required | 401 json |
| api /bidipoqo | operator | direct description, signed writes | 200 json |
| api /player | operator | unknown namespace | 404 at /player/ |
| MEMORY.md 252kb | mixed all tiers | tacitus-only | local |
| AGENTS.md 44kb | operator (+ oz rules) | tacitus-only | local |
| SOUL.md / IDENTITY.md | public-safe persona | tacitus-only | local |
| USER.md | oz-private-ish | tacitus-only | local |
| ~/memory/ 125 files 22mb | mixed, mostly oz-private | tacitus-only | local |
| people/ 70 + groups/ 9 pages | oz-private | tacitus-only | local |
| goals workspaces 3.2gb | mixed | tacitus-only | local |
| spec-provenance 21 files 758kb | operator, publishable after review | tacitus-only | local |
| code-primer source 4 files | public-ish | snapshot-only (unlisted page) | local |
| custom skills 259 files | operator | tacitus-only | local |
| custom connectors 42 files | operator | tacitus-only | local |
| ~/workspace/user 379mb | oz-private | tacitus-only | local |
| ~/workspace/your_files 163mb | mixed | tacitus-only | local |
| chat history (main + side chats) | oz-private | tacitus-only | muse only |
| connectors: gmail/calendar/drive/messenger/instagram/etc | oz-private | tacitus-only | muse only |
| box services (cloudzy/ec2: bownser, tcpbot, pond, daemons) | operator | api/snapshot per service, undocumented centrally | known, not probed |
| secrets: vault, tokens, keys, .env files | secret-pointer | never | by design |
| ~/knowledge/ (nov) | operator | missing | not on vm |

## gaps, in the order they bite during an outage

1. no front door. nothing to paste into a foreign ai. (phase 1)
2. no map. even public stores aren't enumerated anywhere agent-first.
   the hub is a human card grid; the registry is a vm file. (phase 1)
3. no current-state snapshot outside tacitus's head/memory. (phase 1)
4. memory export doesn't exist and MEMORY.md can't be exported raw.
   tier classification pipeline is phase 2's real work.
5. connector knowledge (calendar, mail, messages) has no snapshot
   export at any tier. calendar busy/free + upcoming events is the
   obvious first scoped export; raw mail/messages stay never.
6. player api namespace unpinned; box services undocumented centrally.
   manifest entries need a verification pass per service.
7. write-back doesn't exist; a substitute agent's work tonight would
   have lived and died in its chat. (phase 3)

## decisions phase 0 surfaces for oz

- operator-tier content in the public repo, or private repo with
  public export? inventory says: registry, AGENTS.md, skills, and
  decision log are operator-tier and currently unpublished. publishing
  them is a real disclosure decision, not a default. recommendation:
  public repo holds schema + public tier + map; operator tier in a
  private repo, exported to token holders. (spec section 13.2)
- cads api description + counts are public unauthenticated today.
  entries are redacted, but confirm that's intended at this tier.
- code-primer unlisted-but-public: map entry would list it, ending
  the unlisted-ness for agents. list it, or keep it out of the map?
