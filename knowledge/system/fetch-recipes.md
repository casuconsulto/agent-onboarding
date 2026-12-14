---
id: fetch-recipes
kind: procedure
tier: public
status: accepted
asserted_by: oz
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [oz ruling 2026-12-14 static-first, SPEC.md principle 10]
supersedes: []
---
# fetch recipes over proxying

dynamic data is not re-exposed through new serverless functions by
default. the manifest gives exact fetch recipes (endpoint, auth shape,
example, expected response, 401 fallback) for apis that already exist,
and the agent fetches for itself. a proxy is justified only where the
agent cannot do it itself: tier-gated private export, redaction,
proposal writes, token issuance, aggregating unreachable sources.
every proxy is a surface that can go stale, leak, or break; an
instruction cannot. static snapshot first; recipes are the upgrade
path for agents that can fetch.
