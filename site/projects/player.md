---
id: project-player
kind: project
tier: public
status: accepted
asserted_by: tacitus
reviewed_by: null
created: 2026-12-14
updated: 2026-12-14
sources: [deploy-budget registry, specs history index, content/projects.json]
supersedes: []
---
# la.playa player (player)

generated 2026-12-22T22:06:41Z · source-hash 4ef1592a20e171e2 · manifest verified 2026-12-14T00:35:00-06:00

what: web media player for oz + collaborators catalog: queue, playlists, visualizer, suno cover art, listen stats

repo: https://github.com/casuconsulto/player
canonical: https://tunes.casuconsulto.click/
preview: https://tunes.preview.casuconsulto.click/

state: live at tunes; switch mode is oz's call; phone-width check owed

specs:
- 2026-12-10: la.playa offline / PWA / local files — design spec — [specs/player/offline-pwa-local-files-DESIGN.md](specs/player/offline-pwa-local-files-DESIGN.md)
- 2026-12-11: la.playa offline / PWA / local files — design spec — [specs/player/offline-pwa-local-files-DESIGN--2026-12-11.md](specs/player/offline-pwa-local-files-DESIGN--2026-12-11.md)

verify live: `curl -sI https://tunes.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md
