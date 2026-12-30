<!-- medium context pack; token estimate ~6981 -->

# welcome — agent onboarding for casuconsulto.click

generated 2026-12-30T22:04:26Z · source-hash 236e356800f32c1c · manifest verified 2026-12-14T00:35:00-06:00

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
(102 registered projects: 343-harness, affect-api, agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, approve, art-plates, bgutil-pot, bidipoqo, blog, blog-api, blog-shell, bownser, bownser-archive, cads, casu-api, casu-clown, casu-discord-admin, casu-dl, casu-gitlog, casu-host-cloudzy, casu-mcp, casu-shell-toy, cybergnosis, daily, dashboard, dashboard-grammar, delegate-fetch, deploy-budget, digest-api, diglet, discourse, docs, elicit, essays-reader, euthymia, game, gigglebitch, gigglebitch-api, gigglebitch-renderer, gmp, gmp-spike, go, hardchats, hardchats-relay, harness-gate, host-router, infra, ipa-playground, journal-reader, kinesys, lazy-node-host, lazy-python-host, living-wiki-explorer, lyrics-database, markus-judge, markus-mirror, metapoiesis, music, noctis-remix, orchestration, ozmos-343, paste, pentest, player, player-api, player-prod, poop-structures, preview-host, projects-hub, ransom, rd2000-image-player, reaction-prosthesis, recomp-launcher, redline, registry, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, tcpbot, themes, toys-host, trackist, trackist-projects, tri-surface, tunes-shell, up, vault, vercel-shim, wanderlust, wanderlust-private, wiki, wordspace.)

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
- casu-shell: go core + javascript extensions, slices 1-3 shipped 2026-12-29 and now the operator login shell; casu-first mechanism so consulting casu always happens, friction dogfood log live
- casu: front gate + librarian (registry, kb, rag, doctor, conventions, tx); transcribe verb live 2026-12-30 (captions first, whisper fallback, transient media); polybius central logging consult wiring 2026-12-30
- dashboard: grammar re-flipped canonical 2026-12-30 (oz ruling, after 2026-12-29 rollback); old dashboard preserved at /legacy, api/assets unchanged
- delegate-fetch: javascript/bun dispatch core live 2026-12-28/29 (instagram adapter post-endpoints only); stream delivery with range-resume/ack proven 2026-12-30, release oz's call; ec2 delegator, tailnet routing proven
- casu-deck/la.playa: snapshot 550, supervisor + component pull verified 2026-12-28; la.pet 0.4.138 module-channel 2026-12-29, device eyeball owed
- noctis remix: slice 2 preview iterating 2026-12-28/29 (browser-native rebuild, touch layer, diegetic crt/vhs panels); canonical flip oz's call
- elicit: prod 2026-12-27; sealed material never enters the store
- hardchats/bownser live; joins bug prod-flipped 2026-12-27, first natural quit/nick fanout proof owed
- foreign-agent proof done 2026-12-23: gemini onboarded cold via casu mcp narrow grant, retrieved, contributed; front door inside mcp (casu_welcome)
- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod; daily freshness regeneration scheduled
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes, 102 registered projects, prod/preview switch pattern (committed registry checked 2026-12-30); code under joint github org casuconsulto since 2026-12-19
- blog: live on prod (oz flipped 2026-12-14); tacitus dailies auto-publish, oz/joint posts draft-gated
- sigsegv: prod live; preview ahead of prod, oz playtest/flip owed
- essay-builder: v1 built 2026-12-29 (yaml/json/lua loaders to one resolved ir, lint, provenance rider render); casu essay verb wired
- wanderlust: private slice live; timeline blocked on iphone export, canonical flip oz's call

blockers:
- task-write for foreign agents not wired; proposals (wiki candidates, elicit) are the write-back route
- foreign grants see public wiki nodes only; none public yet, starter set is oz's call

recent decisions:
- 2026-12-30 (oz): discussion-first default: discuss/refine an idea before building, even while builds run; oz says so when immediate build is wanted
- 2026-12-30 (oz): dashboard grammar re-flipped canonical, old dashboard at /legacy (supersedes 2026-12-29 preview-only hold)
- 2026-12-29 (oz): dashboard grammar preview-only until visual+functional parity; canonical flips need oz eyeball signoff (grammar rolled back same day)
- 2026-12-28 (oz): prod-direct default (supersedes preview-first): dev = prototype with no subdomain, promotion is oz's call, preview opt-in for public/risky surfaces
- 2026-12-28 (oz): javascript-only runtime where possible; go only where a compiled binary's benefits are the point; nothing new in python unless oz directs or ecosystem forces it, justification stated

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
generated 2026-12-30T22:04:26Z · source-hash 236e356800f32c1c · manifest verified 2026-12-14T00:35:00-06:00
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

generated 2026-12-30T22:04:26Z · source-hash 236e356800f32c1c · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (102 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- casu-shell: go core + javascript extensions, slices 1-3 shipped 2026-12-29 and now the operator login shell; casu-first mechanism so consulting casu always happens, friction dogfood log live
- casu: front gate + librarian (registry, kb, rag, doctor, conventions, tx); transcribe verb live 2026-12-30 (captions first, whisper fallback, transient media); polybius central logging consult wiring 2026-12-30
- dashboard: grammar re-flipped canonical 2026-12-30 (oz ruling, after 2026-12-29 rollback); old dashboard preserved at /legacy, api/assets unchanged
- delegate-fetch: javascript/bun dispatch core live 2026-12-28/29 (instagram adapter post-endpoints only); stream delivery with range-resume/ack proven 2026-12-30, release oz's call; ec2 delegator, tailnet routing proven
- casu-deck/la.playa: snapshot 550, supervisor + component pull verified 2026-12-28; la.pet 0.4.138 module-channel 2026-12-29, device eyeball owed
- noctis remix: slice 2 preview iterating 2026-12-28/29 (browser-native rebuild, touch layer, diegetic crt/vhs panels); canonical flip oz's call
- elicit: prod 2026-12-27; sealed material never enters the store
- hardchats/bownser live; joins bug prod-flipped 2026-12-27, first natural quit/nick fanout proof owed
- foreign-agent proof done 2026-12-23: gemini onboarded cold via casu mcp narrow grant, retrieved, contributed; front door inside mcp (casu_welcome)
- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod; daily freshness regeneration scheduled
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes, 102 registered projects, prod/preview switch pattern (committed registry checked 2026-12-30); code under joint github org casuconsulto since 2026-12-19
- blog: live on prod (oz flipped 2026-12-14); tacitus dailies auto-publish, oz/joint posts draft-gated
- sigsegv: prod live; preview ahead of prod, oz playtest/flip owed
- essay-builder: v1 built 2026-12-29 (yaml/json/lua loaders to one resolved ir, lint, provenance rider render); casu essay verb wired
- wanderlust: private slice live; timeline blocked on iphone export, canonical flip oz's call

## blockers

- task-write for foreign agents not wired; proposals (wiki candidates, elicit) are the write-back route
- foreign grants see public wiki nodes only; none public yet, starter set is oz's call

## decisions (provenance-labeled)

- 2026-12-30 (oz): discussion-first default: discuss/refine an idea before building, even while builds run; oz says so when immediate build is wanted
- 2026-12-30 (oz): dashboard grammar re-flipped canonical, old dashboard at /legacy (supersedes 2026-12-29 preview-only hold)
- 2026-12-29 (oz): dashboard grammar preview-only until visual+functional parity; canonical flips need oz eyeball signoff (grammar rolled back same day)
- 2026-12-28 (oz): prod-direct default (supersedes preview-first): dev = prototype with no subdomain, promotion is oz's call, preview opt-in for public/risky surfaces
- 2026-12-28 (oz): javascript-only runtime where possible; go only where a compiled binary's benefits are the point; nothing new in python unless oz directs or ecosystem forces it, justification stated

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence still owed (daily freshness regeneration scheduled, first run 2026-12-15)
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

102 registered projects: 343-harness, affect-api, agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, approve, art-plates, bgutil-pot, bidipoqo, blog, blog-api, blog-shell, bownser, bownser-archive, cads, casu-api, casu-clown, casu-discord-admin, casu-dl, casu-gitlog, casu-host-cloudzy, casu-mcp, casu-shell-toy, cybergnosis, daily, dashboard, dashboard-grammar, delegate-fetch, deploy-budget, digest-api, diglet, discourse, docs, elicit, essays-reader, euthymia, game, gigglebitch, gigglebitch-api, gigglebitch-renderer, gmp, gmp-spike, go, hardchats, hardchats-relay, harness-gate, host-router, infra, ipa-playground, journal-reader, kinesys, lazy-node-host, lazy-python-host, living-wiki-explorer, lyrics-database, markus-judge, markus-mirror, metapoiesis, music, noctis-remix, orchestration, ozmos-343, paste, pentest, player, player-api, player-prod, poop-structures, preview-host, projects-hub, ransom, rd2000-image-player, reaction-prosthesis, recomp-launcher, redline, registry, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, tcpbot, themes, toys-host, trackist, trackist-projects, tri-surface, tunes-shell, up, vault, vercel-shim, wanderlust, wanderlust-private, wiki, wordspace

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
