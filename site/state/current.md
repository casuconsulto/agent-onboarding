# current state — public snapshot

generated 2026-12-20T22:04:31Z · source-hash 18cdb73ce9a4319e · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (68 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod (front door, tiered store/export, proposal inbox, scoped grants/audit, driver/propose grant checks); switch flipped to prod by oz; daily freshness regeneration scheduled (oz approved 2026-12-14, moved weekly to daily 2026-12-16)
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes and 68 registered projects under the prod/preview switch pattern (registry count checked 2026-12-20; infra panel entry renamed from casu and casu-host-cloudzy added 2026-12-19, casu-clown service entry added 2026-12-20; sigsegv canonical live on prod 2026-12-19; poop-structures preview-only since 2026-12-17, canonical host reserved not live; retention-pond registered prod; euthymia preview-only since 2026-12-16); code lives under the joint github org casuconsulto since the 2026-12-19 transfer of 87 repos from ozmos343 (new repos go under the org)
- blog: live on prod (oz flipped 2026-12-14); tacitus daily posts auto-publish with no pre-review, intentional oz/joint posts keep their draft gate (oz, 2026-12-14); joint oz+tacitus hip-hop love letter published 2026-12-17
- bacchus-nauer: layered dsl language-kit spec landed 2026-12-15 (oz tapped spec-first; go core as central generator, python + javascript drivers); slice 1 flipped to prod by oz 2026-12-15, slice 2 (clauses) built and preview-verified 2026-12-16 (conformance fixtures 103x3); slice 2 prod flip is oz's call
- themes v2: theme-as-directory-bundle spec + slice 1 built and preview-verified 2026-12-15 (24 themes, byte-parity); fonts shipped to prod 2026-12-16; global component registry (theme-selector + pet registered live, living-background + site-guide declared) and living pet behaviours shipped 2026-12-18, oz eyeball owed; slice 2 and remaining prod batches are oz's calls
- casu: system doctor/audit core plus infra admin panel (read/audit: status, doctor debt, git/discord flags, environments, projects); canonical infra flip executed and switch prod 2026-12-19 with passcode/passkey gate and mobile-width layout; embed/og identity gate live 2026-12-19 (declaration + rendered-output validation, prod blocks on embed debt); casu rag v1 built 2026-12-20 (operational-memory corpus, candidate generation with review-only promotion)

## blockers

- true foreign-agent acting proof still needs an oz-minted token + a write-capable foreign agent; mechanics proven with simulated identity, enforcement binds declared identity until credential scoping lands
- task-write path for foreign agents is not wired yet; proposals are the write-back route today

## decisions (provenance-labeled)

- 2026-12-20 (oz): casu rag v1 go: operational-memory corpus built first with candidate generation and review-only promotion; nothing auto-promotes to canon
- 2026-12-20 (oz): tacitus may fix verified defects unprompted when a fix is identified in version-controlled work (commit/push/report); uncertain ideas still discussion-first, canonical prod flips still oz's call
- 2026-12-19 (oz): joint github org casuconsulto: 87 repos transferred from ozmos343, tacitus343 stays org owner (oz confirmed 2026-12-19), new repos go under the org
- 2026-12-19 (oz): embed/og identity is a deploy gate: web projects declare title/description/og/favicon/canonical up front; doctor/deploy validates declaration and rendered output, prod blocks on embed debt
- 2026-12-19 (oz): casu admin panel: registry entry + panel preview go; preview is unauthenticated read/audit, canonical/auth still to decide

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence still owed (daily freshness regeneration scheduled, first run 2026-12-15)
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

68 registered projects: agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, art-plates, blog, blog-api, blog-api-preview, blog-shell, cads, cads-preview, casu-api, casu-api-preview, casu-clown, casu-host-cloudzy, cybergnosis, daily, dashboard, deploy-budget, digest-api, discourse, discourse-preview, docs, essays-reader, euthymia, game, gigglebitch, hardchats, hardchats-relay, infra, ipa-playground, journal-reader, kinesys, living-wiki-explorer, lyrics-database, markus-mirror, music, orchestration, ozmos-343, player, player-api, player-api-preview, player-prod, poop-structures, preview-host, projects-hub, ransom, ransom-preview, recomp-launcher, registry, registry-preview, renoise-tracker, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, tasks-preview, themes, tunes-shell, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission
