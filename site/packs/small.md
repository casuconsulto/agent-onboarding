<!-- small context pack; token estimate ~3999 -->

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
