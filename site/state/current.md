# current state — public snapshot

generated 2026-12-14T08:11:48Z · source-hash aa133e6b54b8ed18 · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (50 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- agent-onboarding phase 2: knowledge store + search index + packs + tiered memory export, static-first; operator tier in a private repo (oz ruling 2026-12-14)
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes and ~48 registered projects under the prod/preview switch pattern
- blog: daily generated post + oz topic/archive posts, draft-gated, switch on preview until oz flips prod

## blockers

- canonical agent.casuconsulto.click is live serving preview by switch; prod flip is oz’s call
- operator-tier and oz-private knowledge have no foreign-agent access path yet (phase 2+); the map says so plainly

## decisions (provenance-labeled)

- 2026-12-14 (oz): phase 2 go: store + query as static index/packs, tiered memory export with denylist gate
- 2026-12-14 (oz): front door is WELCOME.md, not start.txt
- 2026-12-14 (oz): static-first: instructions/fetch recipes over proxying; no new api service in phase 1
- 2026-12-14 (oz): operator tier in a private repo; public repo holds schema + public tier + map only
- 2026-12-13 (oz): new projects deploy prod+preview, switch defaults to preview; flipping to prod is oz's call

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch, acting-tier proof (phase 4)

## registered projects

50 registered projects: agenda, agent-onboarding, aohell, art-plates, baph, blog, blog-api, blog-api-preview, cybergnosis, daily, dashboard, deploy-budget, digest-api, discourse, discourse-preview, docs, essays-reader, game, gigglebitch, hardchats, ipa-playground, journal-reader, kinesys, living-wiki-explorer, lyrics-database, markus-mirror, music, orchestration, ozmos-343, player, player-api, player-api-preview, preview-host, projects-hub, ransom, ransom-preview, recomp-launcher, registry, registry-preview, renoise-tracker, retention-pond-page, rhymecrafter, rng, roland-rack, suno-explorer, tasks, tasks-preview, themes, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission
