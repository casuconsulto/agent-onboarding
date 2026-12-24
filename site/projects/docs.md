---
id: project-docs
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
# docs + wiki (docs)

generated 2026-12-24T22:05:00Z · source-hash 1845bfb4dd5cc3ae · manifest verified 2026-12-14T00:35:00-06:00

what: docs = how the machine runs (operators manual); wiki = the person running it; one renderer, two faces

repo: https://github.com/casuconsulto/docs-site
canonical: https://docs.casuconsulto.click/
preview: https://docs.preview.casuconsulto.click/

state: live; code-primer pilot published unlisted under docs assets

specs:
- no spec indexed under this slug; check https://github.com/casuconsulto/specs

verify live: `curl -sI https://docs.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md
