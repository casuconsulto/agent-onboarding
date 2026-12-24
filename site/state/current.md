# current state — public snapshot

generated 2026-12-24T22:05:00Z · source-hash 1845bfb4dd5cc3ae · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (88 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- foreign-agent proof done 2026-12-23: gemini onboarded cold via casu mcp narrow grant, retrieved, contributed; boundary clean, front door inside mcp (casu_welcome)
- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod (front door, tiered store/export, proposal inbox, scoped grants/audit, driver/propose grant checks); switch flipped to prod by oz; daily freshness regeneration scheduled (oz approved 2026-12-14, moved weekly to daily 2026-12-16)
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes, 88 registered projects, prod/preview switch pattern (registry checked 2026-12-24); code under joint github org casuconsulto since 2026-12-19
- blog: live on prod (oz flipped 2026-12-14); tacitus daily posts auto-publish with no pre-review, intentional oz/joint posts keep their draft gate (oz, 2026-12-14); joint oz+tacitus hip-hop love letter published 2026-12-17
- bacchus-nauer: layered dsl language-kit spec landed 2026-12-15 (oz tapped spec-first; go core as central generator, python + javascript drivers); slice 1 flipped to prod by oz 2026-12-15, slice 2 (clauses) built and preview-verified 2026-12-16 (conformance fixtures 103x3); slice 2 prod flip is oz's call
- themes v2: theme-as-directory-bundle spec + slice 1 built and preview-verified 2026-12-15 (24 themes, byte-parity); fonts shipped to prod 2026-12-16; global component registry (theme-selector + pet registered live, living-background + site-guide declared) and living pet behaviours shipped 2026-12-18, oz eyeball owed; slice 2 and remaining prod batches are oz's calls
- casu: system doctor/audit core plus infra admin panel (read/audit: status, doctor debt, git/discord flags, environments, projects); canonical infra flip executed and switch prod 2026-12-19 with passcode/passkey gate and mobile-width layout; embed/og identity gate live 2026-12-19 (declaration + rendered-output validation, prod blocks on embed debt); casu rag v1 built 2026-12-20 (operational-memory corpus, candidate generation with review-only promotion)
- sigsegv pool redesign: built 2026-12-22, preview only (canonical untouched); oz playtest owed, canonical flip is oz's call

## blockers

- task-write for foreign agents not wired; proposals (wiki candidates, elicit) are the write-back route
- foreign grants see public wiki nodes only; none public yet, starter set is oz's call

## decisions (provenance-labeled)

- 2026-12-24 (oz): lookup-first default for everything checkable: verify registry/source/live endpoint before asserting
- 2026-12-23 (oz): laziness default backend: lazy modules, idle eviction, shared host, static-first; always-on needs a named registry reason
- 2026-12-23 (oz): commits batched per feature set (tests green, deployable alone), not per-tweak; push at settle
- 2026-12-23 (oz): vertical cards are not the primary mobile aesthetic: scrolling is for text, not interface; switch units/panes instead of scrolling through interface, vertical stacks only where order is the meaning
- 2026-12-23 (oz): no-mockup-wording and no-over-explaining scope widened beyond production ui to everything finished oz reads (pdfs, documents, decks, artifacts); dev/preview/internal working notes exempt

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence still owed (daily freshness regeneration scheduled, first run 2026-12-15)
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

88 registered projects: 343-harness, affect-api, agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, approve, art-plates, bgutil-pot, bidipoqo, blog, blog-api, blog-shell, bownser, bownser-archive, cads, casu-api, casu-clown, casu-discord-admin, casu-dl, casu-gitlog, casu-host-cloudzy, casu-mcp, cybergnosis, daily, dashboard, deploy-budget, digest-api, discourse, docs, elicit, essays-reader, euthymia, game, gigglebitch, gigglebitch-api, gigglebitch-renderer, hardchats, hardchats-relay, harness-gate, host-router, infra, ipa-playground, journal-reader, kinesys, living-wiki-explorer, lyrics-database, markus-judge, markus-mirror, metapoiesis, music, orchestration, ozmos-343, pentest, player, player-api, player-prod, poop-structures, preview-host, projects-hub, ransom, rd2000-image-player, reaction-prosthesis, recomp-launcher, redline, registry, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, tcpbot, themes, toys-host, trackist, trackist-projects, tunes-shell, up, vault, vercel-shim, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission
