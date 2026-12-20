---
id: system-architecture
kind: system
tier: public
status: accepted
asserted_by: tacitus
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [https://agent.casuconsulto.click/WELCOME.md, https://github.com/casuconsulto/agent-onboarding/blob/master/SPEC.md]
supersedes: []
---
# system architecture

casuconsulto.click is a constellation of sites, apis, and services owned
by oz, operated day-to-day by tacitus (an ai agent). the system owns its
knowledge; agents are replaceable participants. layers kept distinct:
system documentation (docs/wiki), agent onboarding (this store),
persistent knowledge (manifest + knowledge entries + tiered exports),
context assembly (static packs + search index), synchronization
(same-session decision sync, proposal inbox), handoffs (portable
packages). inference orchestration (343-harness) is complementary, not
a substitute for context portability.

static-first: generated files on vercel, fetch recipes for dynamic
data, serverless only where an agent cannot do it itself.
