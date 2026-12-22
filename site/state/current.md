# current state — public snapshot

generated 2026-12-22T22:04:52Z · source-hash 4ef1592a20e171e2 · manifest verified 2026-12-14T00:35:00-06:00
sources: manifest.json (phase 0 inventory, verified 2026-12-14T00:35:00-06:00),
deploy-budget registry (69 projects), content/public-state.json (curated).
stale_after: 7d — if generated-at is older, treat as history, not state.

## active fronts

- agent-onboarding baseline complete 2026-12-14: phases 0-4 + enforcement wiring live on prod (front door, tiered store/export, proposal inbox, scoped grants/audit, driver/propose grant checks); switch flipped to prod by oz; daily freshness regeneration scheduled (oz approved 2026-12-14, moved weekly to daily 2026-12-16)
- casuconsulto.click constellation: hub, docs, wiki, blog, tunes and 69 registered projects under the prod/preview switch pattern (registry checked 2026-12-22; affect-api/casu-dl/metapoiesis/reaction-prosthesis/redline added 2026-12-22; sigsegv prod 2026-12-19; poop-structures preview-only since 2026-12-17; euthymia preview-only since 2026-12-16); code under joint github org casuconsulto since 2026-12-19
- blog: live on prod (oz flipped 2026-12-14); tacitus daily posts auto-publish with no pre-review, intentional oz/joint posts keep their draft gate (oz, 2026-12-14); joint oz+tacitus hip-hop love letter published 2026-12-17
- bacchus-nauer: layered dsl language-kit spec landed 2026-12-15 (oz tapped spec-first; go core as central generator, python + javascript drivers); slice 1 flipped to prod by oz 2026-12-15, slice 2 (clauses) built and preview-verified 2026-12-16 (conformance fixtures 103x3); slice 2 prod flip is oz's call
- themes v2: theme-as-directory-bundle spec + slice 1 built and preview-verified 2026-12-15 (24 themes, byte-parity); fonts shipped to prod 2026-12-16; global component registry (theme-selector + pet registered live, living-background + site-guide declared) and living pet behaviours shipped 2026-12-18, oz eyeball owed; slice 2 and remaining prod batches are oz's calls
- casu: system doctor/audit core plus infra admin panel (read/audit: status, doctor debt, git/discord flags, environments, projects); canonical infra flip executed and switch prod 2026-12-19 with passcode/passkey gate and mobile-width layout; embed/og identity gate live 2026-12-19 (declaration + rendered-output validation, prod blocks on embed debt); casu rag v1 built 2026-12-20 (operational-memory corpus, candidate generation with review-only promotion)
- sigsegv pool redesign: built 2026-12-22, preview only (canonical untouched); oz playtest owed, canonical flip is oz's call

## blockers

- true foreign-agent acting proof still needs an oz-minted token + a write-capable foreign agent; mechanics proven with simulated identity, enforcement binds declared identity until credential scoping lands
- task-write path for foreign agents is not wired yet; proposals are the write-back route today

## decisions (provenance-labeled)

- 2026-12-22 (oz): no mockup wording in production ui: prod chrome never narrates how it is built; plain canonical/preview + generated local time; dev/preview exempt
- 2026-12-22 (oz): no over-explaining copy in production: prod copy does not do the reader's concluding; dev exempt
- 2026-12-22 (oz): passkeys are per-host rp (supersedes 2026-12-20 one-credential-everywhere): rp = property host, residentKey required, internal+hybrid, shared store keyed by rp_id, re-enroll once per surface
- 2026-12-21 (oz): verify first, always: where a check exists (registry, source, live endpoint, git log), verify before asserting; memory is a pointer, never the check
- 2026-12-20 (oz): mobile-first + sensible desktop on every project: mobile shows the core surface only, plumbing behind expandables, no overflow at 390px

## owed verifications

- manifest reachability re-verified from outside tacitus's environment
- player api namespace pin-down (404 at /player/ on 2026-12-14)
- next cold-agent drill: task forcing manifest+state fetch; monthly cadence still owed (daily freshness regeneration scheduled, first run 2026-12-15)
- open oz calls: cads public description/counts intended? code-primer listed in map or kept unlisted?

## registered projects

69 registered projects: affect-api, agenda, agent-onboarding, ai-or-nah, aohell, aohell-shell, approve, art-plates, blog, blog-api, blog-shell, cads, casu-api, casu-clown, casu-dl, casu-gitlog, casu-host-cloudzy, cybergnosis, daily, dashboard, deploy-budget, digest-api, discourse, docs, essays-reader, euthymia, game, gigglebitch, hardchats, hardchats-relay, harness-gate, infra, ipa-playground, journal-reader, kinesys, living-wiki-explorer, lyrics-database, markus-mirror, metapoiesis, music, orchestration, ozmos-343, player, player-api, player-prod, poop-structures, preview-host, projects-hub, ransom, rd2000-image-player, reaction-prosthesis, recomp-launcher, redline, registry, retention-pond, retention-pond-page, rhymecrafter, rng, roland-rack, sigsegv, ssr-host, suno-explorer, tacitus, tasks, themes, trackist, tunes-shell, wiki, wordspace

## unknown / not checked

- live switch modes and deploy ledger (operator api, token required; not in this public snapshot)
- box service health beyond public surfaces (not probed for this snapshot)
- anything in operator or oz-private tiers: absent here by design, not by omission
