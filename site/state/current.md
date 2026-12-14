# current state — public snapshot

generated 2026-12-14T18:35:39Z · source-hash 50d7ed3c43e9d012 · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (51 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod (front door, tiered store/export, proposal inbox, scoped grants/audit, driver/propose grant checks); switch flipped to prod by oz
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes and 50 registered projects under the prod/preview switch pattern
- blog: daily generated post + oz topic/archive posts, draft-gated

## blockers

- true foreign-agent acting proof still needs an oz-minted token + a write-capable foreign agent; mechanics proven with simulated identity, enforcement binds declared identity until credential scoping lands
- task-write path for foreign agents is not wired yet; proposals are the write-back route today

## decisions (provenance-labeled)

- 2026-12-14 (oz): flip agent-onboarding switch to prod
- 2026-12-14 (oz): WELCOME.md stays the front door; WELCOME.txt is a byte-identical twin for fetchers that reject .md, rename only if .md becomes a problem
- 2026-12-14 (oz): phase 4 go: scoped acting credentials + acting drill; enforcement wiring after (driver/propose check grants mechanically)
- 2026-12-14 (oz): phase 3 go: append-only proposal inbox + promotion flow; proposed is never canon
- 2026-12-14 (oz): phase 2 go: store + query as static index/packs, tiered memory export with denylist gate

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence + freshness regeneration not yet scheduled
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

51 registered projects: agenda, agent-onboarding, aohell, art-plates, baph, blog, blog-api, blog-api-preview, cybergnosis, daily, dashboard, deploy-budget, digest-api, discourse, discourse-preview, docs, essays-reader, game, gigglebitch, hardchats, ipa-playground, journal-reader, kinesys, living-wiki-explorer, lyrics-database, markus-mirror, music, orchestration, ozmos-343, player, player-api, player-api-preview, preview-host, projects-hub, ransom, ransom-preview, recomp-launcher, registry, registry-preview, renoise-tracker, retention-pond-page, rhymecrafter, rng, roland-rack, suno-explorer, tacitus, tasks, tasks-preview, themes, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission
