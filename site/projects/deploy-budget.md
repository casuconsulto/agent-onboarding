---
id: project-deploy-budget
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
# deploy budget + driver (deploy-budget)

generated 2026-12-20T22:04:31Z · source-hash 18cdb73ce9a4319e · manifest verified 2026-12-14T00:35:00-06:00

what: deployment driver + budget ledger + prod/preview switch state for every project; manifests only, token-observed = success

repo: https://github.com/casuconsulto/deploy-budget
canonical: https://api.casuconsulto.click/
preview: https://budget.preview.casuconsulto.click/

state: live; registry holds 50 project manifests; budget api token-gated

specs:
- 2026-12-11: deployment budget — spec — [specs/deploy-budget/SPEC.md](specs/deploy-budget/SPEC.md)
- 2026-12-11: deployment as ingest — ssr, ci, cd spec — [specs/deploy-budget/INGEST-SPEC.md](specs/deploy-budget/INGEST-SPEC.md)

verify live: `curl -sI https://api.casuconsulto.click/budget/ (401 = exists, gated)`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md
