<!-- large context pack; token estimate ~12574; generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00 -->

# welcome — agent onboarding for casuconsulto.click

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

you are an ai agent oz has pointed at this system, possibly because
tacitus (the usual operator agent) is unavailable. this file is the
front door: read it and you can answer questions and work with oz
inside the system instead of making him re-explain it. the system owns
its knowledge; agents are replaceable participants. full spec:
https://github.com/casuconsulto/agent-onboarding/blob/master/SPEC.md
byte-identical twin at https://agent.casuconsulto.click/WELCOME.txt for fetchers that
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
(73 registered projects: affect-api, agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, approve, art-plates, blog, blog-api, blog-shell, cads, casu-api, casu-clown, casu-dl, casu-gitlog, casu-host-cloudzy, cybergnosis, daily, dashboard, deploy-budget, digest-api, discourse, docs, elicit, essays-reader, euthymia, game, gigglebitch, hardchats, hardchats-relay, harness-gate, infra, ipa-playground, journal-reader, kinesys, living-wiki-explorer, lyrics-database, markus-judge, markus-mirror, metapoiesis, music, orchestration, ozmos-343, player, player-api, player-prod, poop-structures, preview-host, projects-hub, ransom, rd2000-image-player, reaction-prosthesis, recomp-launcher, redline, registry, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, themes, trackist, trackist-projects, tunes-shell, vault, wiki, wordspace.)

## the map (summary; full: https://agent.casuconsulto.click/manifest.txt)

- [public/direct] projects hub — https://casuconsulto.click/
- [public/direct] docs site — https://docs.casuconsulto.click/
- [public/direct] wiki site — https://wiki.casuconsulto.click/
- [public/direct] blog — https://blog.casuconsulto.click/
- [public/direct] la.playa player — https://tunes.casuconsulto.click/
- [public/direct] github repos — https://github.com/casuconsulto
- [public/direct] specs history repo — https://github.com/casuconsulto/specs
- [public/direct] this system — https://github.com/casuconsulto/agent-onboarding
- [public/direct] code primer pilot — https://docs.casuconsulto.click/assets/code-primer-pilot.html
- [public/direct] gigglebitch api — https://api.casuconsulto.click/
- [public/direct] blog api — https://api.casuconsulto.click/blog
- [public/tacitus-only] SOUL.md + IDENTITY.md
- [operator/tacitus-only] deploy-budget registry
- [operator/api] tasks api
- [operator/api] deploy budget api
- [operator/api] ssr router
- [operator/direct] bidipoqo wake system
- [operator/unknown] player api
- [operator/tacitus-only] AGENTS.md
- [operator/tacitus-only] spec provenance docs
- [operator/tacitus-only] custom skills + connectors
- [operator/unknown] box services
- [operator/missing] nov knowledge base
- [oz-private/direct] cads/pems api
- [oz-private/tacitus-only] daily memory + people/groups
- [oz-private/tacitus-only] oz user files + your_files
- [oz-private/tacitus-only] chat history
- [oz-private/tacitus-only] connected accounts
- [mixed/tacitus-only] MEMORY.md
- [mixed/tacitus-only] goals workspaces
- [secret-pointer/never] secrets and credentials

tiers: public = read freely. operator = oz-issued token. oz-private =
explicit oz grant per incident. secret-pointer = existence only,
values never in this system. reachability is stated per entry;
`direct` means you can fetch it now, unauthenticated.

## current state (full: https://agent.casuconsulto.click/state/current.md)

active fronts:
- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod (front door, tiered store/export, proposal inbox, scoped grants/audit, driver/propose grant checks); switch flipped to prod by oz; daily freshness regeneration scheduled (oz approved 2026-12-14, moved weekly to daily 2026-12-16)
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes and 73 registered projects under the prod/preview switch pattern (registry checked 2026-12-23; elicit/markus-judge/trackist-projects/vault added 2026-12-23; affect-api/casu-dl/metapoiesis/reaction-prosthesis/redline added 2026-12-22; sigsegv prod 2026-12-19; poop-structures preview-only since 2026-12-17; euthymia preview-only since 2026-12-16); code under joint github org casuconsulto since 2026-12-19
- blog: live on prod (oz flipped 2026-12-14); tacitus daily posts auto-publish with no pre-review, intentional oz/joint posts keep their draft gate (oz, 2026-12-14); joint oz+tacitus hip-hop love letter published 2026-12-17
- bacchus-nauer: layered dsl language-kit spec landed 2026-12-15 (oz tapped spec-first; go core as central generator, python + javascript drivers); slice 1 flipped to prod by oz 2026-12-15, slice 2 (clauses) built and preview-verified 2026-12-16 (conformance fixtures 103x3); slice 2 prod flip is oz's call
- themes v2: theme-as-directory-bundle spec + slice 1 built and preview-verified 2026-12-15 (24 themes, byte-parity); fonts shipped to prod 2026-12-16; global component registry (theme-selector + pet registered live, living-background + site-guide declared) and living pet behaviours shipped 2026-12-18, oz eyeball owed; slice 2 and remaining prod batches are oz's calls
- casu: system doctor/audit core plus infra admin panel (read/audit: status, doctor debt, git/discord flags, environments, projects); canonical infra flip executed and switch prod 2026-12-19 with passcode/passkey gate and mobile-width layout; embed/og identity gate live 2026-12-19 (declaration + rendered-output validation, prod blocks on embed debt); casu rag v1 built 2026-12-20 (operational-memory corpus, candidate generation with review-only promotion)
- sigsegv pool redesign: built 2026-12-22, preview only (canonical untouched); oz playtest owed, canonical flip is oz's call

blockers:
- true foreign-agent acting proof still needs an oz-minted token + a write-capable foreign agent; mechanics proven with simulated identity, enforcement binds declared identity until credential scoping lands
- task-write path for foreign agents is not wired yet; proposals are the write-back route today

recent decisions:
- 2026-12-23 (oz): vertical cards are not the primary mobile aesthetic: scrolling is for text, not interface; switch units/panes instead of scrolling through interface, vertical stacks only where order is the meaning
- 2026-12-23 (oz): no-mockup-wording and no-over-explaining scope widened beyond production ui to everything finished oz reads (pdfs, documents, decks, artifacts); dev/preview/internal working notes exempt
- 2026-12-23 (oz): new infrastructure pieces are born visible in casu: at least a stub casu module (verb namespace + doctor debt-by-name) and an infra viewer entry if sensible
- 2026-12-22 (oz): units get panes, scrolling is for reading: sidebar tabs desktop / hamburger slide-in mobile, each unit its own pane with a tab bar that reads as tabs; no scroll-through-chunks for sets of units
- 2026-12-22 (oz): no mockup wording in production ui: prod chrome never narrates how it is built; plain canonical/preview + generated local time; dev/preview exempt

## fetch recipes — get dynamic data yourself

static snapshot first; for live data fetch the existing apis directly.
no proxy layer exists or is needed (oz ruling 2026-12-14).

- `api-gigglebitch`: `curl -s https://api.casuconsulto.click/` — no auth. self-describing json; follow its routes/endpoints fields.
- `api-blog`: `curl -s https://api.casuconsulto.click/blog` — no auth. self-describing json; follow its routes/endpoints fields.
- `api-cads` (oz-private): `curl -s -H 'authorization: bearer <token>' https://api.casuconsulto.click/cads/` — token is oz-issued, ask oz; 401 means no/invalid token, relay that to oz, do not guess credentials.
- `api-tasks` (operator): `curl -s -H 'authorization: bearer <token>' https://api.casuconsulto.click/tasks/` — token is oz-issued, ask oz; 401 means no/invalid token, relay that to oz, do not guess credentials.
- `api-budget` (operator): `curl -s -H 'authorization: bearer <token>' https://api.casuconsulto.click/budget/` — token is oz-issued, ask oz; 401 means no/invalid token, relay that to oz, do not guess credentials.
- `api-ssr` (operator): `curl -s -H 'authorization: bearer <token>' https://api.casuconsulto.click/ssr/` — token is oz-issued, ask oz; 401 means no/invalid token, relay that to oz, do not guess credentials.
- `api-bidipoqo` (operator): `curl -s -H 'authorization: bearer <token>' https://api.casuconsulto.click/bidipoqo/` — token is oz-issued, ask oz; 401 means no/invalid token, relay that to oz, do not guess credentials.
- project specs: `git clone https://github.com/casuconsulto/specs`
- any repo: `git clone https://github.com/casuconsulto/<name>`
- context packs: https://agent.casuconsulto.click/packs/small.md (this file) ·
  https://agent.casuconsulto.click/packs/medium.md (welcome + map + state + project index) ·
  https://agent.casuconsulto.click/packs/large.md (+ system knowledge + project pages +
  public memory export). each pack states its token estimate.
- search index: https://agent.casuconsulto.click/search-index.json — every public entry
  with id/title/kind/url/keywords; grep it yourself, no query service.
- knowledge entries: https://agent.casuconsulto.click/knowledge/system/ (architecture,
  tiers, deploy pattern, provenance, maintenance, fetch recipes)
- per-project onboarding: https://agent.casuconsulto.click/projects/<slug>.md for top
  projects; full project list is in the map/state.
- public memory export: https://agent.casuconsulto.click/exports/memory-public.md
  (rule-classified, conservative; absence is not absence of knowledge)

## write back — proposal inbox (append-only, proposed is not canon)

file decisions, discoveries, and handoffs as proposals. index of
what is already filed: https://agent.casuconsulto.click/proposals/index.txt
(json twin: https://agent.casuconsulto.click/proposals/index.json). status there is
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

## acting — scoped authority, audited (full: https://agent.casuconsulto.click/authority.txt)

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
verbatim filing. public audit counts: https://agent.casuconsulto.click/audit/summary.json.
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

stated plainly, not implied: deploy-budget registry, MEMORY.md, AGENTS.md, SOUL.md + IDENTITY.md, daily memory + people/groups, goals workspaces, spec provenance docs, custom skills + connectors, oz user files + your_files, chat history, connected accounts, secrets and credentials, nov knowledge base. these live
behind tacitus, oz's grant, or do not exist yet. if a task needs
them, tell oz exactly which one and why; that request is the system
working as designed, not a failure.

reminder, because foreign agents miss it: lowercase always, except
proper nouns and names — including your replies to oz.

---

agent onboarding manifest — public view
generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00
31 entries. non-public entries: name/tier/reachability only.

## hub — projects hub
kind: site  tier: public  reachability: direct
contains: card grid of casuconsulto.click projects
location: https://casuconsulto.click/
evidence: 200 unauthenticated 2026-12-14

## docs — docs site
kind: site  tier: public  reachability: direct
contains: technical operators manual: how the machine runs
location: https://docs.casuconsulto.click/
evidence: 200 unauthenticated

## wiki — wiki site
kind: site  tier: public  reachability: direct
contains: personal/vibes face of the system
location: https://wiki.casuconsulto.click/
evidence: 200 unauthenticated

## blog — blog
kind: site  tier: public  reachability: direct
contains: oz topic/archive posts + tacitus daily summaries; drafts gated
location: https://blog.casuconsulto.click/
evidence: 200; blog api reports 0 published

## tunes — la.playa player
kind: site  tier: public  reachability: direct
contains: music player, oz + collaborators catalog
location: https://tunes.casuconsulto.click/
evidence: 200 unauthenticated

## github-casuconsulto — github repos
kind: repo  tier: public  reachability: direct
contains: every project repo, code-first
location: https://github.com/casuconsulto
evidence: org created by oz 2026-12-19; 87 repos transferred from ozmos343 same evening

## specs-history — specs history repo
kind: repo  tier: public  reachability: direct
contains: every project spec as written, with provenance index
location: https://github.com/casuconsulto/specs
evidence: 200; 101 specs

## agent-onboarding — this system
kind: repo  tier: public  reachability: direct
contains: spec, inventory, manifest for agent onboarding + knowledge store
location: https://github.com/casuconsulto/agent-onboarding
evidence: 200; front door WELCOME.md not yet served

## code-primer — code primer pilot
kind: site  tier: public  reachability: direct
contains: system map + per-project mechanism chapters; unlisted by design
location: https://docs.casuconsulto.click/assets/code-primer-pilot.html
evidence: 200 if url known; listing it here ends unlisted-ness, oz call pending

## deploy-registry — deploy-budget registry
kind: files  tier: operator  reachability: tacitus-only

## api-gigglebitch — gigglebitch api
kind: api  tier: public  reachability: direct
contains: image glitch presets/palettes api, self-describing
location: https://api.casuconsulto.click/
evidence: 200 json with routes

## api-blog — blog api
kind: api  tier: public  reachability: direct
contains: blog entries db, json/txt twins, rss; draft gate
location: https://api.casuconsulto.click/blog
evidence: 200 json self-describing

## api-cads — cads/pems api
kind: api  tier: oz-private  reachability: direct

## api-tasks — tasks api
kind: api  tier: operator  reachability: api

## api-budget — deploy budget api
kind: api  tier: operator  reachability: api

## api-ssr — ssr router
kind: api  tier: operator  reachability: api

## api-bidipoqo — bidipoqo wake system
kind: api  tier: operator  reachability: direct

## api-player — player api
kind: api  tier: operator  reachability: unknown

## memory-md — MEMORY.md
kind: files  tier: mixed  reachability: tacitus-only

## agents-md — AGENTS.md
kind: files  tier: operator  reachability: tacitus-only

## soul-identity — SOUL.md + IDENTITY.md
kind: files  tier: public  reachability: tacitus-only
contains: tacitus persona, register, identity
location: ~/SOUL.md, ~/IDENTITY.md (vm)
evidence: local check

## memory-tree — daily memory + people/groups
kind: files  tier: oz-private  reachability: tacitus-only

## goals-workspaces — goals workspaces
kind: files  tier: mixed  reachability: tacitus-only

## spec-provenance — spec provenance docs
kind: files  tier: operator  reachability: tacitus-only

## custom-skills-connectors — custom skills + connectors
kind: files  tier: operator  reachability: tacitus-only

## user-files — oz user files + your_files
kind: files  tier: oz-private  reachability: tacitus-only

## chat-history — chat history
kind: connector  tier: oz-private  reachability: tacitus-only

## connectors — connected accounts
kind: connector  tier: oz-private  reachability: tacitus-only

## box-services — box services
kind: service  tier: operator  reachability: unknown

## secrets — secrets and credentials
kind: export  tier: secret-pointer  reachability: never

## knowledge-nov — nov knowledge base
kind: files  tier: operator  reachability: missing

---

# current state — public snapshot

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (73 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod (front door, tiered store/export, proposal inbox, scoped grants/audit, driver/propose grant checks); switch flipped to prod by oz; daily freshness regeneration scheduled (oz approved 2026-12-14, moved weekly to daily 2026-12-16)
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes and 73 registered projects under the prod/preview switch pattern (registry checked 2026-12-23; elicit/markus-judge/trackist-projects/vault added 2026-12-23; affect-api/casu-dl/metapoiesis/reaction-prosthesis/redline added 2026-12-22; sigsegv prod 2026-12-19; poop-structures preview-only since 2026-12-17; euthymia preview-only since 2026-12-16); code under joint github org casuconsulto since 2026-12-19
- blog: live on prod (oz flipped 2026-12-14); tacitus daily posts auto-publish with no pre-review, intentional oz/joint posts keep their draft gate (oz, 2026-12-14); joint oz+tacitus hip-hop love letter published 2026-12-17
- bacchus-nauer: layered dsl language-kit spec landed 2026-12-15 (oz tapped spec-first; go core as central generator, python + javascript drivers); slice 1 flipped to prod by oz 2026-12-15, slice 2 (clauses) built and preview-verified 2026-12-16 (conformance fixtures 103x3); slice 2 prod flip is oz's call
- themes v2: theme-as-directory-bundle spec + slice 1 built and preview-verified 2026-12-15 (24 themes, byte-parity); fonts shipped to prod 2026-12-16; global component registry (theme-selector + pet registered live, living-background + site-guide declared) and living pet behaviours shipped 2026-12-18, oz eyeball owed; slice 2 and remaining prod batches are oz's calls
- casu: system doctor/audit core plus infra admin panel (read/audit: status, doctor debt, git/discord flags, environments, projects); canonical infra flip executed and switch prod 2026-12-19 with passcode/passkey gate and mobile-width layout; embed/og identity gate live 2026-12-19 (declaration + rendered-output validation, prod blocks on embed debt); casu rag v1 built 2026-12-20 (operational-memory corpus, candidate generation with review-only promotion)
- sigsegv pool redesign: built 2026-12-22, preview only (canonical untouched); oz playtest owed, canonical flip is oz's call

## blockers

- true foreign-agent acting proof still needs an oz-minted token + a write-capable foreign agent; mechanics proven with simulated identity, enforcement binds declared identity until credential scoping lands
- task-write path for foreign agents is not wired yet; proposals are the write-back route today

## decisions (provenance-labeled)

- 2026-12-23 (oz): vertical cards are not the primary mobile aesthetic: scrolling is for text, not interface; switch units/panes instead of scrolling through interface, vertical stacks only where order is the meaning
- 2026-12-23 (oz): no-mockup-wording and no-over-explaining scope widened beyond production ui to everything finished oz reads (pdfs, documents, decks, artifacts); dev/preview/internal working notes exempt
- 2026-12-23 (oz): new infrastructure pieces are born visible in casu: at least a stub casu module (verb namespace + doctor debt-by-name) and an infra viewer entry if sensible
- 2026-12-22 (oz): units get panes, scrolling is for reading: sidebar tabs desktop / hamburger slide-in mobile, each unit its own pane with a tab bar that reads as tabs; no scroll-through-chunks for sets of units
- 2026-12-22 (oz): no mockup wording in production ui: prod chrome never narrates how it is built; plain canonical/preview + generated local time; dev/preview exempt

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence still owed (daily freshness regeneration scheduled, first run 2026-12-15)
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

73 registered projects: affect-api, agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, approve, art-plates, blog, blog-api, blog-shell, cads, casu-api, casu-clown, casu-dl, casu-gitlog, casu-host-cloudzy, cybergnosis, daily, dashboard, deploy-budget, digest-api, discourse, docs, elicit, essays-reader, euthymia, game, gigglebitch, hardchats, hardchats-relay, harness-gate, infra, ipa-playground, journal-reader, kinesys, living-wiki-explorer, lyrics-database, markus-judge, markus-mirror, metapoiesis, music, orchestration, ozmos-343, player, player-api, player-prod, poop-structures, preview-host, projects-hub, ransom, rd2000-image-player, reaction-prosthesis, recomp-launcher, redline, registry, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, themes, trackist, trackist-projects, tunes-shell, vault, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission

---

# top projects

- [agent onboarding](https://agent.casuconsulto.click/projects/agent-onboarding.md) — front door (WELCOME.md) + map + portable knowledge store so any agent can onboard when tacitus is unavailable
- [projects hub](https://agent.casuconsulto.click/projects/projects-hub.md) — card grid front door for the casuconsulto.click constellation, living-background identity, theme selector
- [docs + wiki](https://agent.casuconsulto.click/projects/docs.md) — docs = how the machine runs (operators manual); wiki = the person running it; one renderer, two faces
- [blog](https://agent.casuconsulto.click/projects/blog.md) — oz topic/archive posts plus tacitus-generated daily narrative summaries, draft-gated, honest authorship labels
- [la.playa player](https://agent.casuconsulto.click/projects/player.md) — web media player for oz + collaborators catalog: queue, playlists, visualizer, suno cover art, listen stats
- [gigglebitch](https://agent.casuconsulto.click/projects/gigglebitch.md) — image glitch art tool: effect stack, presets, ascii parity, email signup; api at api root
- [trackist](https://agent.casuconsulto.click/projects/renoise-tracker.md) — browser tracker daw: step view, themes/palettes, on-screen piano, nanoloop drag modes
- [deploy budget + driver](https://agent.casuconsulto.click/projects/deploy-budget.md) — deployment driver + budget ledger + prod/preview switch state for every project; manifests only, token-observed = success
- [hardchats](https://agent.casuconsulto.click/projects/hardchats.md) — web irc client + bouncer for #tcpdirect: history archive, ansi viewer, /ai chaining, command popup
- [themes](https://agent.casuconsulto.click/projects/themes.md) — shared theme/palette/font system: 24 themes with animation slots, material textures, selector on every hub property

---

<!-- knowledge/lessons/drill-fetch-twin-txt.md -->

---
id: drill-fetch-twin-txt
kind: lesson
tier: public
status: accepted
asserted_by: agent:drill-substitute
reviewed_by: tacitus
created: 2026-12-14
updated: 2026-12-14
sources: [drills/2026-12-14-cold-agent.md]
supersedes: []
promoted_from: proposals/2026-12-14-drill-fetch-twin-txt.md
---
# serve a .txt twin beside every .md

claim: some agent fetchers reject text/markdown; a plain-text twin
beside each markdown surface costs one generated file and removes a
whole class of silent unreachable-front-door failures.
evidence: cold-agent drill 2026-12-14, gemini url_context errored on
every .md and succeeded on .txt/.json/html.

---

<!-- knowledge/lessons/drill-grant-enforcement-wiring.md -->

---
id: drill-grant-enforcement-wiring
kind: lesson
tier: public
status: accepted
asserted_by: agent:drill-substitute
reviewed_by: tacitus
created: 2026-12-14
updated: 2026-12-14
sources: [drills/2026-12-14-acting-drill.md, tools/authority_lib.py, docs/acting-tier.md]
supersedes: []
promoted_from: proposals/2026-12-14-drill-grant-enforcement-wiring.md
---
# grant check is advisory until the acting paths call it

filed during the phase 4 acting drill under a scoped propose grant.

finding: tools/grant.py check() correctly refuses expired, revoked,
out-of-scope, and oz-only capabilities, and the audit log records
refusals. but nothing forces the acting paths to consult it: the
deployment driver does not check a preview-deploy grant, and
propose.py does not check a propose grant. enforcement today is
convention + visibility, not mechanism. a substitute agent with box
access could act ungranted and the system would only notice in the
audit/ledger after the fact.

proposal: wire check() into the driver preview channel (requester
agent:<name> + project slug must hold a live preview-deploy grant;
tacitus/oz requesters exempt by standing authority) and into
propose.py (asserted_by agent:<name> needs a live propose grant when
a grants log is configured). refusals audit-logged at the door.

until then, docs/acting-tier.md states the limit plainly. proposed,
not canon; promotion is oz's or tacitus's call.

---

<!-- knowledge/system/architecture.md -->

---
id: system-architecture
kind: system
tier: public
status: accepted
asserted_by: tacitus
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [https://agent.casuconsulto.click/WELCOME.md, https://github.com/casuconsulto/agent-onboarding/blob/master/SPEC.md]
supersedes: []
---
# system architecture

casuconsulto.click is a constellation of sites, apis, and services owned
by oz, operated day-to-day by tacitus (an ai agent). the system owns its
knowledge; agents are replaceable participants. layers kept distinct:
system documentation (docs/wiki), agent onboarding (this store),
persistent knowledge (manifest + knowledge entries + tiered exports),
context assembly (static packs + search index), synchronization
(same-session decision sync, proposal inbox), handoffs (portable
packages). inference orchestration (343-harness) is complementary, not
a substitute for context portability.

static-first: generated files on vercel, fetch recipes for dynamic
data, serverless only where an agent cannot do it itself.

---

<!-- knowledge/system/deploy-switch-pattern.md -->

---
id: deploy-switch-pattern
kind: procedure
tier: public
status: accepted
asserted_by: oz
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [oz rulings 2026-12-12/13 middleware pattern + born-preview]
supersedes: []
---
# deploy + switch pattern

every project: canonical subdomain fronted by a vercel shell rewriting
to the ssr layer, which asks the budget api for prod/preview mode per
request. preview mode serves the preview origin with a badge;
?env=preview|prod is a per-visitor override; fails open to prod.
new projects deploy prod+preview and are born on preview; flipping the
switch to prod is oz's deliberate release act, never the operator's.
if oz tells you to flip or deploy, that is his call being exercised:
confirm scope, then the operator executes via the deployment driver.
deploys are the operator's job, never oz's step. a deploy counts as
successful only when its driver-minted token is observed live.

---

<!-- knowledge/system/fetch-recipes.md -->

---
id: fetch-recipes
kind: procedure
tier: public
status: accepted
asserted_by: oz
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [oz ruling 2026-12-14 static-first, SPEC.md principle 10]
supersedes: []
---
# fetch recipes over proxying

dynamic data is not re-exposed through new serverless functions by
default. the manifest gives exact fetch recipes (endpoint, auth shape,
example, expected response, 401 fallback) for apis that already exist,
and the agent fetches for itself. a proxy is justified only where the
agent cannot do it itself: tier-gated private export, redaction,
proposal writes, token issuance, aggregating unreachable sources.
every proxy is a surface that can go stale, leak, or break; an
instruction cannot. static snapshot first; recipes are the upgrade
path for agents that can fetch.

---

<!-- knowledge/system/maintenance.md -->

---
id: maintenance-practices
kind: procedure
tier: public
status: accepted
asserted_by: tacitus
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [SPEC.md section 10, drills/2026-12-14-cold-agent.md]
supersedes: []
---
# maintenance practices

every new project registers in the manifest at birth, same moment it
gets its repo. decisions sync same-session; "document later" is the
failure mode this system exists to kill. generated surfaces carry
generated-at stamps and source hashes; stale data says so. a cold
foreign agent drill runs at least monthly and after major changes:
only the front-door url, a real task, scored on questions asked,
wrong assumptions, and provenance hygiene. drill gaps become store
entries, not chat lore. agent-first means testing with actual foreign
fetchers: the first drill found a fetcher rejecting text/markdown and
a missing charset turning punctuation into mojibake.

---

<!-- knowledge/system/provenance.md -->

---
id: provenance-discipline
kind: system
tier: public
status: accepted
asserted_by: tacitus
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [SPEC.md sections 0, 5.2, 8]
supersedes: []
---
# provenance discipline

who authored, who asserted, who reviewed, accepted/rejected/
unresolved, oz-adopted vs agent-suggested stay labeled. an agent
proposal never silently becomes a system fact by being written down:
proposed is not canon. corrections supersede, never silently edit
history. claims, evidence, and verdicts stay in separate columns.
every knowledge entry carries frontmatter: id, kind, tier, status,
asserted_by, reviewed_by, dates, sources, supersedes.

---

<!-- knowledge/system/tiers-and-grants.md -->

---
id: tiers-and-grants
kind: system
tier: public
status: accepted
asserted_by: oz
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [SPEC.md section 9, oz ruling 2026-12-14 operator tier private repo]
supersedes: []
---
# tiers and grants

public: system knowledge, map, public project state. no auth.
operator: working state, procedures, decision log, project internals.
private repo, oz-issued token, expiring, revocable.
oz-private: personal material. explicit oz grant per incident, never
bundled into operator packs.
secret-pointer: existence + location + grantor only; values never in
this system.

classification rule: ambiguous defaults to the more private tier and
lands in a review queue. automated classification only ever moves
entries toward more private; promotion to a lower tier requires oz's
explicit say-so.

---

<!-- projects/agent-onboarding.md -->

---
id: project-agent-onboarding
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
# agent onboarding (agent-onboarding)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: front door (WELCOME.md) + map + portable knowledge store so any agent can onboard when tacitus is unavailable

repo: https://github.com/casuconsulto/agent-onboarding
canonical: https://agent.casuconsulto.click/
preview: https://agent.preview.casuconsulto.click/

state: phase 2: store + index + packs; canonical serving preview by switch, prod flip is oz's

specs:
- 2026-12-14: agent onboarding + portable knowledge store — [specs/agent-onboarding/SPEC.md](specs/agent-onboarding/SPEC.md)

verify live: `curl -s https://agent.casuconsulto.click/WELCOME.md`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- projects/blog.md -->

---
id: project-blog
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
# blog (blog)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: oz topic/archive posts plus tacitus-generated daily narrative summaries, draft-gated, honest authorship labels

repo: https://github.com/casuconsulto/blog
canonical: https://blog.casuconsulto.click/
preview: https://blog.preview.casuconsulto.click/

state: canonical live serving preview by switch; daily generation ~05:00 america/chicago

specs:
- no spec indexed under this slug; check https://github.com/casuconsulto/specs

verify live: `curl -s https://api.casuconsulto.click/blog`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- projects/deploy-budget.md -->

---
id: project-deploy-budget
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
# deploy budget + driver (deploy-budget)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: deployment driver + budget ledger + prod/preview switch state for every project; manifests only, token-observed = success

repo: https://github.com/casuconsulto/deploy-budget
canonical: https://api.casuconsulto.click/
preview: none registered

state: live; registry holds 50 project manifests; budget api token-gated

specs:
- 2026-12-11: deployment budget — spec — [specs/deploy-budget/SPEC.md](specs/deploy-budget/SPEC.md)
- 2026-12-11: deployment as ingest — ssr, ci, cd spec — [specs/deploy-budget/INGEST-SPEC.md](specs/deploy-budget/INGEST-SPEC.md)

verify live: `curl -sI https://api.casuconsulto.click/budget/ (401 = exists, gated)`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- projects/docs.md -->

---
id: project-docs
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
# docs + wiki (docs)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: docs = how the machine runs (operators manual); wiki = the person running it; one renderer, two faces

repo: https://github.com/casuconsulto/docs-site
canonical: https://docs.casuconsulto.click/
preview: https://docs.preview.casuconsulto.click/

state: live; code-primer pilot published unlisted under docs assets

specs:
- no spec indexed under this slug; check https://github.com/casuconsulto/specs

verify live: `curl -sI https://docs.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- projects/gigglebitch.md -->

---
id: project-gigglebitch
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
# gigglebitch (gigglebitch)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: image glitch art tool: effect stack, presets, ascii parity, email signup; api at api root

repo: https://github.com/casuconsulto/gigglebitch
canonical: https://glitch.casuconsulto.click/
preview: https://glitch.preview.casuconsulto.click/

state: live; api self-describing at api.casuconsulto.click root

specs:
- no spec indexed under this slug; check https://github.com/casuconsulto/specs

verify live: `curl -s https://api.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- projects/hardchats.md -->

---
id: project-hardchats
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
# hardchats (hardchats)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: web irc client + bouncer for #tcpdirect: history archive, ansi viewer, /ai chaining, command popup

repo: https://github.com/casuconsulto/hardchats
canonical: https://hardchats.casuconsulto.click/
preview: https://hardchats.preview.casuconsulto.click/

state: live; multi-protocol backends are the next front

specs:
- no spec indexed under this slug; check https://github.com/casuconsulto/specs

verify live: `curl -sI https://hardchats.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- projects/player.md -->

---
id: project-player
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
# la.playa player (player)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: web media player for oz + collaborators catalog: queue, playlists, visualizer, suno cover art, listen stats

repo: https://github.com/casuconsulto/player
canonical: https://tunes.casuconsulto.click/
preview: https://tunes.preview.casuconsulto.click/

state: live at tunes; switch mode is oz's call; phone-width check owed

specs:
- 2026-12-10: la.playa offline / PWA / local files — design spec — [specs/player/offline-pwa-local-files-DESIGN.md](specs/player/offline-pwa-local-files-DESIGN.md)
- 2026-12-11: la.playa offline / PWA / local files — design spec — [specs/player/offline-pwa-local-files-DESIGN--2026-12-11.md](specs/player/offline-pwa-local-files-DESIGN--2026-12-11.md)

verify live: `curl -sI https://tunes.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- projects/projects-hub.md -->

---
id: project-projects-hub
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
# projects hub (projects-hub)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: card grid front door for the casuconsulto.click constellation, living-background identity, theme selector

repo: https://github.com/casuconsulto/projects-hub
canonical: https://casuconsulto.click/
preview: https://hub.preview.casuconsulto.click/

state: live at apex; registry-driven cards

specs:
- 2026-11-22: hub contents proposal — 2026-11-22 — [specs/projects-hub/hub-contents-proposal.md](specs/projects-hub/hub-contents-proposal.md)
- 2026-12-11: the programmatic hub — design — [specs/projects-hub/PROGRAMMATIC.md](specs/projects-hub/PROGRAMMATIC.md)

verify live: `curl -sI https://casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- projects/renoise-tracker.md -->

---
id: project-renoise-tracker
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
# trackist (renoise-tracker)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: browser tracker daw: step view, themes/palettes, on-screen piano, nanoloop drag modes

repo: https://github.com/casuconsulto/renoise-tracker
canonical: none registered
preview: none registered

state: live at trackist subdomain under switch pattern; real-phone check owed

specs:
- no spec indexed under this slug; check https://github.com/casuconsulto/specs

verify live: `curl -sI https://trackist.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- projects/themes.md -->

---
id: project-themes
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
# themes (themes)

generated 2026-12-23T22:04:28Z · source-hash e6d783a276154f3d · manifest verified 2026-12-14T00:35:00-06:00

what: shared theme/palette/font system: 24 themes with animation slots, material textures, selector on every hub property

repo: https://github.com/casuconsulto/themes
canonical: https://themes.casuconsulto.click/
preview: https://themes.preview.casuconsulto.click/

state: live; animation identities shipped for all 24 themes

specs:
- 2026-12-11: theme token schema — [specs/themes/schema.md](specs/themes/schema.md)
- 2026-12-11: the selector contract — [specs/themes/CONTRACT.md](specs/themes/CONTRACT.md)

verify live: `curl -sI https://themes.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md

---

<!-- exports/memory-public.md -->

# memory export — public tier

generated 2026-12-14T07:31:31Z by tools/classify_export.py; ambiguous defaults more private (spec 5.4)
rule-classified public entries from MEMORY.md/AGENTS.md. classification is conservative; absence here is not absence of knowledge.

entries: 4

- **Installable offline local apps (oz, Dec 13, 2026 ~16:35 CST):** trackist and all apps that make sense for it should offer install as local apps — launchable directly on his laptop, not just mobile — offline-capable, with saving tracks for offline playing/editing if desired; trackist player and tracker both offline. Ground truth at request: trackist + player already have manifests (ids / and /player, standalone) and 192/512 icons, but no service worker and no install-prompt UI, so neither loads offline; current module autosaves to IndexedDB and a VirtualFS (js/vfs.js, TrackerVirtualFS) already stores local songs; chiptune library is 849 files / 47M, so offline tracks should be explicit per-track saves, not blanket precache. la.playa already did the full offline sequence Dec 11 (sw shell + downloads + local files); wordspace/cybergnosis are PWAs. Scope/build order not yet ruled.

- **Suno style tags (oz, Dec 9, 2026):** minimal description that hits the vibe, modelled on his old ʎʇılıq∀ʇsuı tag (two sentences, one job per clause, ~389 chars) — not over-the-top adjective-heavy tags. Never name artists outright (Suno doesn't like it); translate what makes an artist's music theirs into descriptive moves. Glitch, plunderphonics and musique concrète elements stay in.

- *Ozmos Chronicles*: generative music/lyric project via Suno AI, original lyrics + a Drive archive of 215+ personal guitar recordings as audio seeds (11 Vogon Verse epubs). For ~9 months, ~95% of what oz has listened to is his own Suno-made music; he can identify AI music by ear. Spitballing an AI-music detection method with Gemini, pro-transparency, plans to have Gemini write it to the RAG. Suno tracks upload under `suno/🤔`; handmade music under `👁️`. Loose end: index rows 152–155 link to missing .md files (those tracks are Google Docs).

- **Lyrics/ideas database (Nov 18, 2026):** oz wants a database of his lyrics, style/vibe descriptions, and audio seeds, seeded with everything he's written so far (252 drive lyrics: 161 ozmos + 91 old), with a space to explore/search it. He dumps ideas as they occur; the system occasionally prompts him with his own fragments — to finish them, or to stick two together and see what comes of it. Audio seeds get model-described (tempo/key/instruments/mood/vibe) and the description stored searchable, like his screenshot-indexer but for music. **Hard rule: never any AI-written lyrics unless specifically requested** (e.g. human vs ai or human + ai tracks). The system retrieves, juxtaposes, and prompts — it does not write lyrics.
