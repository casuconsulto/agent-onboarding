---
id: project-projects-hub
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
# projects hub (projects-hub)

generated 2026-12-24T03:37:17Z · source-hash 02825a6fb168b03e · manifest verified 2026-12-14T00:35:00-06:00

what: card grid front door for the casuconsulto.click constellation, living-background identity, theme selector

repo: https://github.com/casuconsulto/projects-hub
canonical: https://casuconsulto.click/
preview: https://hub.preview.casuconsulto.click/

state: live at apex; registry-driven cards

specs:
- 2026-11-22: hub contents proposal — 2026-11-22 — [specs/projects-hub/hub-contents-proposal.md](specs/projects-hub/hub-contents-proposal.md)
- 2026-12-11: the programmatic hub — design — [specs/projects-hub/PROGRAMMATIC.md](specs/projects-hub/PROGRAMMATIC.md)

verify live: `curl -sI https://casuconsulto.click/`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md
