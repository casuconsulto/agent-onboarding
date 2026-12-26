# current state — public snapshot

generated 2026-12-26T22:06:05Z · source-hash c769a8cac2d2e9ca · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (92 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- foreign-agent proof done 2026-12-23: gemini onboarded cold via casu mcp narrow grant, retrieved, contributed; front door inside mcp (casu_welcome)
- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod; daily freshness regeneration scheduled
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes, 92 registered projects, prod/preview switch pattern (registry checked 2026-12-26); code under joint github org casuconsulto since 2026-12-19
- blog: live on prod (oz flipped 2026-12-14); tacitus dailies auto-publish, oz/joint posts draft-gated (oz, 2026-12-14); joint oz+tacitus hip-hop love letter published 2026-12-17
- bacchus-nauer: layered dsl language-kit (go core, python + javascript drivers); slice 1 prod 2026-12-15, slice 2 preview, flip oz's call
- themes v2: 24 themes, slice 1 preview 2026-12-15, fonts prod 2026-12-16, component registry + pet behaviours 2026-12-18; slice 2/flips oz's calls
- casu: doctor/audit core + infra admin panel (canonical prod 2026-12-19); embed/og deploy gate live 2026-12-19; rag v1 built 2026-12-20 (review-only promotion)
- sigsegv pool redesign: built 2026-12-22, preview only (canonical untouched); oz playtest owed, canonical flip is oz's call
- diglet: file-forensics tool live 2026-12-24 (magic-first, exif/strings/containers, stateless api); canonical=preview, prod flip oz's call
- essay pipeline ruled 2026-12-25 (research, structuring, rendering, publishing; venue adapters, dry-run default, blog canonical); first piece on blog + substack 2026-12-25
- ai-music detector: spec 2026-12-24 (ai/human/uncertain + calibrated confidence + per-signal evidence); build pending
- one-box migration: waves 0-4 landed 2026-12-25/26; tenants on lazy hosts, rollback units retained
- wanderlust: walking/timeline tracker slice 1 live on preview 2026-12-26 (synthetic demo only); canonical flip oz's call

## blockers

- task-write for foreign agents not wired; proposals (wiki candidates, elicit) are the write-back route
- foreign grants see public wiki nodes only; none public yet, starter set is oz's call

## decisions (provenance-labeled)

- 2026-12-26 (oz): open sets get dispatch tables, never hardcoded switches; unknown values fail loud, never silent fall-through
- 2026-12-26 (oz): updating one casu-deck module never drags a shell download; shell update is its own explicit action
- 2026-12-25 (oz): new casu-deck modules are injectable modules from day one; host supervises declared dependencies; standalone-first retired
- 2026-12-25 (oz): essay pipeline shape: research to structuring to rendering to publishing, venue registry/adapters, dry-run default, blog canonical; per-venue approval except blog + living-wiki raw
- 2026-12-24 (oz): lookup-first default for everything checkable: verify registry/source/live endpoint before asserting

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence still owed (daily freshness regeneration scheduled, first run 2026-12-15)
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

92 registered projects: 343-harness, affect-api, agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, approve, art-plates, bgutil-pot, bidipoqo, blog, blog-api, blog-shell, bownser, bownser-archive, cads, casu-api, casu-clown, casu-discord-admin, casu-dl, casu-gitlog, casu-host-cloudzy, casu-mcp, cybergnosis, daily, dashboard, deploy-budget, digest-api, diglet, discourse, docs, elicit, essays-reader, euthymia, game, gigglebitch, gigglebitch-api, gigglebitch-renderer, hardchats, hardchats-relay, harness-gate, host-router, infra, ipa-playground, journal-reader, kinesys, lazy-node-host, lazy-python-host, living-wiki-explorer, lyrics-database, markus-judge, markus-mirror, metapoiesis, music, orchestration, ozmos-343, pentest, player, player-api, player-prod, poop-structures, preview-host, projects-hub, ransom, rd2000-image-player, reaction-prosthesis, recomp-launcher, redline, registry, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, tcpbot, themes, toys-host, trackist, trackist-projects, tunes-shell, up, vault, vercel-shim, wanderlust, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission
