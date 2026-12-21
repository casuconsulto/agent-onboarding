---
id: project-agent-onboarding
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
# agent onboarding (agent-onboarding)

generated 2026-12-21T22:04:26Z · source-hash eacc948cdf11da54 · manifest verified 2026-12-14T00:35:00-06:00

what: front door (WELCOME.md) + map + portable knowledge store so any agent can onboard when tacitus is unavailable

repo: https://github.com/casuconsulto/agent-onboarding
canonical: https://agent.casuconsulto.click/
preview: https://agent.preview.casuconsulto.click/

state: phase 2: store + index + packs; canonical serving preview by switch, prod flip is oz's

specs:
- 2026-12-14: agent onboarding + portable knowledge store — [specs/agent-onboarding/SPEC.md](specs/agent-onboarding/SPEC.md)

verify live: `curl -s https://agent.casuconsulto.click/WELCOME.md`
conventions: born-preview switch pattern; deploys via driver only,
token-observed = success; prod flip is oz's call. see
https://agent.casuconsulto.click/knowledge/system/deploy-switch-pattern.md
