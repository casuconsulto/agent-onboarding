---
id: project-blog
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
# blog (blog)

generated 2026-12-24T03:37:17Z · source-hash 02825a6fb168b03e · manifest verified 2026-12-14T00:35:00-06:00

what: oz topic/archive posts plus tacitus-generated daily narrative summaries, draft-gated, honest authorship labels

repo: https://github.com/casuconsulto/blog
canonical: https://blog.casuconsulto.click/
preview: https://blog.preview.casuconsulto.click/

state: canonical live serving preview by switch; daily generation ~05:00 america/chicago

specs:
- no spec indexed under this slug; check https://github.com/casuconsulto/specs

verify live: `curl -s https://api.casuconsulto.click/blog`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md
