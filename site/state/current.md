# current state — public snapshot

generated 2026-12-16T22:03:49Z · source-hash 60d73aee8381d36e · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (55 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod (front door, tiered store/export, proposal inbox, scoped grants/audit, driver/propose grant checks); switch flipped to prod by oz; daily freshness regeneration scheduled (oz approved 2026-12-14, moved weekly to daily 2026-12-16)
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes and 55 registered projects under the prod/preview switch pattern (registry count checked 2026-12-16; euthymia added preview-only 2026-12-16, canonical host reserved not live)
- blog: live on prod (oz flipped 2026-12-14); tacitus daily posts auto-publish with no pre-review, intentional oz/joint posts keep their draft gate (oz, 2026-12-14)
- bacchus-nauer: layered dsl language-kit spec landed 2026-12-15 (oz tapped spec-first; go core as central generator, python + javascript drivers); slice 1 and slice 2 built and preview-verified 2026-12-15/16 (conformance fixtures 103x3, preview up); prod/canonical flips are oz's calls
- themes v2: theme-as-directory-bundle spec + slice 1 built and preview-verified 2026-12-15 (24 themes, byte-parity, prod untouched); slice 2 and prod batches are oz's calls

## blockers

- true foreign-agent acting proof still needs an oz-minted token + a write-capable foreign agent; mechanics proven with simulated identity, enforcement binds declared identity until credential scoping lands
- task-write path for foreign agents is not wired yet; proposals are the write-back route today

## decisions (provenance-labeled)

- 2026-12-16 (oz): agent-onboarding freshness regeneration moved from weekly to daily (afternoon)
- 2026-12-15 (oz): bacchus-nauer dsl kit: go core as central generator with python + javascript drivers (ts reference declined); definition is the only authored artifact
- 2026-12-14 (oz): weekly freshness regeneration for agent-onboarding approved; token minting built (local driver + passcode-gated web minter), oz-minted token still owed for foreign acting proof
- 2026-12-14 (oz): flip agent-onboarding switch to prod
- 2026-12-14 (oz): WELCOME.md stays the front door; WELCOME.txt is a byte-identical twin for fetchers that reject .md, rename only if .md becomes a problem

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence still owed (daily freshness regeneration scheduled, first run 2026-12-15)
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

55 registered projects: agenda, agent-onboarding, ai-or-nah, aohell, art-plates, baph, blog, blog-api, blog-api-preview, cads, cads-preview, cybergnosis, daily, dashboard, deploy-budget, digest-api, discourse, discourse-preview, docs, essays-reader, euthymia, game, gigglebitch, hardchats, ipa-playground, journal-reader, kinesys, living-wiki-explorer, lyrics-database, markus-mirror, music, orchestration, ozmos-343, player, player-api, player-api-preview, preview-host, projects-hub, ransom, ransom-preview, recomp-launcher, registry, registry-preview, renoise-tracker, retention-pond-page, rhymecrafter, rng, roland-rack, suno-explorer, tacitus, tasks, tasks-preview, themes, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission
