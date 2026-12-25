---
id: project-hardchats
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
# hardchats (hardchats)

generated 2026-12-25T22:04:34Z · source-hash e108e400b759c69f · manifest verified 2026-12-14T00:35:00-06:00

what: web irc client + bouncer for #tcpdirect: history archive, ansi viewer, /ai chaining, command popup

repo: https://github.com/casuconsulto/hardchats
canonical: https://hardchats.casuconsulto.click/
preview: https://hardchats.preview.casuconsulto.click/

state: live; multi-protocol backends are the next front

specs:
- no spec indexed under this slug; check https://github.com/casuconsulto/specs

verify live: `curl -sI https://hardchats.casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md
