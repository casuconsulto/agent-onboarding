# current state — public snapshot

generated 2026-12-27T22:06:28Z · source-hash b39c511ac834bfa1 · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (95 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- casu-deck core extraction specced 2026-12-27: module owns its domain, shared logic gets a broker module (la.broker capability matching), core holds only shell; la.playa becomes its own module; build not started, surfaces/supervisor specs in parallel
- gmod media player: slice 1 proven end-to-end on device 2026-12-26, jellyfin/library slice built, oz test owed; backend runs on host, joiners install nothing
- foreign-agent proof done 2026-12-23: gemini onboarded cold via casu mcp narrow grant, retrieved, contributed; front door inside mcp (casu_welcome)
- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod; daily freshness regeneration scheduled
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes, 95 registered projects, prod/preview switch pattern (registry checked 2026-12-27); code under joint github org casuconsulto since 2026-12-19
- blog: live on prod (oz flipped 2026-12-14); tacitus dailies auto-publish, oz/joint posts draft-gated; joint hip-hop love letter published 2026-12-17
- bacchus-nauer dsl kit: slice 1 prod 2026-12-15, slice 2 preview, flip oz's call; themes v2: 24 themes, slice 2/flips oz's calls
- casu: doctor/audit core + infra admin panel (canonical prod 2026-12-19); embed/og deploy gate live; rag v1 built 2026-12-20 (review-only promotion); friction-five slice-1 builds preview-deployed 2026-12-26, no canonical flips
- sigsegv: prod live; pool redesign preview only, oz playtest owed, pool flip is oz's call
- diglet: file-forensics tool live 2026-12-24 (magic-first, stateless api); canonical=preview, prod flip oz's call
- essay pipeline ruled 2026-12-25 (research, structuring, rendering, publishing; venue adapters, dry-run default, blog canonical); first piece on blog + substack 2026-12-25
- ai-music detector: spec 2026-12-24, probe built and 10/10 blind; why-notes owed
- one-box migration: waves 0-4 landed 2026-12-25/26; tenants on lazy hosts, rollback units retained
- wanderlust: preview slice live 2026-12-26 plus private authenticated slice; timeline export owed, canonical flip oz's call

## blockers

- task-write for foreign agents not wired; proposals (wiki candidates, elicit) are the write-back route
- foreign grants see public wiki nodes only; none public yet, starter set is oz's call

## decisions (provenance-labeled)

- 2026-12-27 (oz): casu-deck module owns its domain, core is not a parking lot: single-module logic lives in that module, shared logic gets a broker module/contract, shell core holds only shell
- 2026-12-27 (oz): la.broker capability matching: modules declare provides/needs/wants with provide/receive methods and name capabilities, never providers
- 2026-12-26 (oz): silence holds last non-empty state: empty/fragment input never blanks accumulated context; label estimates/staleness, replace only on new content
- 2026-12-26 (oz): open sets get dispatch tables, never hardcoded switches; unknown values fail loud, never silent fall-through
- 2026-12-26 (oz): updating one casu-deck module never drags a shell download; shell update is its own explicit action

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence still owed (daily freshness regeneration scheduled, first run 2026-12-15)
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

95 registered projects: 343-harness, affect-api, agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, approve, art-plates, bgutil-pot, bidipoqo, blog, blog-api, blog-shell, bownser, bownser-archive, cads, casu-api, casu-clown, casu-discord-admin, casu-dl, casu-gitlog, casu-host-cloudzy, casu-mcp, cybergnosis, daily, dashboard, deploy-budget, digest-api, diglet, discourse, docs, elicit, essays-reader, euthymia, game, gigglebitch, gigglebitch-api, gigglebitch-renderer, gmp, gmp-spike, hardchats, hardchats-relay, harness-gate, host-router, infra, ipa-playground, journal-reader, kinesys, lazy-node-host, lazy-python-host, living-wiki-explorer, lyrics-database, markus-judge, markus-mirror, metapoiesis, music, orchestration, ozmos-343, pentest, player, player-api, player-prod, poop-structures, preview-host, projects-hub, ransom, rd2000-image-player, reaction-prosthesis, recomp-launcher, redline, registry, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, tcpbot, themes, toys-host, trackist, trackist-projects, tunes-shell, up, vault, vercel-shim, wanderlust, wanderlust-private, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission
