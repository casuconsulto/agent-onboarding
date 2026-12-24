---
id: project-themes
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
# themes (themes)

generated 2026-12-24T22:05:00Z · source-hash 1845bfb4dd5cc3ae · manifest verified 2026-12-14T00:35:00-06:00

what: shared theme/palette/font system: 24 themes with animation slots, material textures, selector on every hub property

repo: https://github.com/casuconsulto/themes
canonical: https://themes.casuconsulto.click/
preview: https://themes.preview.casuconsulto.click/

state: live; animation identities shipped for all 24 themes

specs:
- 2026-12-11: theme token schema — [specs/themes/schema.md](specs/themes/schema.md)
- 2026-12-11: the selector contract — [specs/themes/CONTRACT.md](specs/themes/CONTRACT.md)

verify live: `curl -sI https://themes.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md
