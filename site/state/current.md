# current state — public snapshot

generated 2026-12-19T22:05:48Z · source-hash c1445f21aae48681 · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (66 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod (front door, tiered store/export, proposal inbox, scoped grants/audit, driver/propose grant checks); switch flipped to prod by oz; daily freshness regeneration scheduled (oz approved 2026-12-14, moved weekly to daily 2026-12-16)
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes and 66 registered projects under the prod/preview switch pattern (registry count checked 2026-12-19; casu, casu-api, casu-api-preview and ssr-host entries added 2026-12-19; sigsegv canonical live on prod 2026-12-19 after preview-only since 2026-12-18; shell/relay registry entries added in the 2026-12-18 vercel exit; poop-structures preview-only since 2026-12-17, canonical host reserved not live; retention-pond registered prod; euthymia preview-only since 2026-12-16)
- blog: live on prod (oz flipped 2026-12-14); tacitus daily posts auto-publish with no pre-review, intentional oz/joint posts keep their draft gate (oz, 2026-12-14); joint oz+tacitus hip-hop love letter published 2026-12-17
- bacchus-nauer: layered dsl language-kit spec landed 2026-12-15 (oz tapped spec-first; go core as central generator, python + javascript drivers); slice 1 flipped to prod by oz 2026-12-15, slice 2 (clauses) built and preview-verified 2026-12-16 (conformance fixtures 103x3); slice 2 prod flip is oz's call
- themes v2: theme-as-directory-bundle spec + slice 1 built and preview-verified 2026-12-15 (24 themes, byte-parity); fonts shipped to prod 2026-12-16; global component registry (theme-selector + pet registered live, living-background + site-guide declared) and living pet behaviours shipped 2026-12-18, oz eyeball owed; slice 2 and remaining prod batches are oz's calls
- casu: system doctor/audit core plus admin panel v1 (read/audit only: status, doctor debt, git/discord flags, environments, projects); registry entry + panel preview live 2026-12-19 (oz picked registry + panel preview), canonical host reserved not live; canonical/auth decision and oz eyeball of panel shape owed

## blockers

- true foreign-agent acting proof still needs an oz-minted token + a write-capable foreign agent; mechanics proven with simulated identity, enforcement binds declared identity until credential scoping lands
- task-write path for foreign agents is not wired yet; proposals are the write-back route today

## decisions (provenance-labeled)

- 2026-12-19 (oz): casu admin panel: registry entry + panel preview go; preview is unauthenticated read/audit, canonical/auth still to decide
- 2026-12-18 (oz): vercel is out; deploys go through the driver process and registry manifests to the box (canonical statics + shim routes), driver prod channel retired and hard-refused
- 2026-12-17 (oz): ai transparency/provenance rider is a hard requirement on all ai-collaborative public output (what oz brought, what the ai brought, granular, at the end)
- 2026-12-17 (oz): poop-structures proof preview go; preview-only, canonical host reserved not live
- 2026-12-16 (oz): agent-onboarding freshness regeneration moved from weekly to daily (afternoon)

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence still owed (daily freshness regeneration scheduled, first run 2026-12-15)
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

66 registered projects: agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, art-plates, blog, blog-api, blog-api-preview, blog-shell, cads, cads-preview, casu, casu-api, casu-api-preview, cybergnosis, daily, dashboard, deploy-budget, digest-api, discourse, discourse-preview, docs, essays-reader, euthymia, game, gigglebitch, hardchats, hardchats-relay, ipa-playground, journal-reader, kinesys, living-wiki-explorer, lyrics-database, markus-mirror, music, orchestration, ozmos-343, player, player-api, player-api-preview, player-prod, poop-structures, preview-host, projects-hub, ransom, ransom-preview, recomp-launcher, registry, registry-preview, renoise-tracker, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, tasks-preview, themes, tunes-shell, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission
