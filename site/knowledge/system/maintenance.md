---
id: maintenance-practices
kind: procedure
tier: public
status: accepted
asserted_by: tacitus
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [SPEC.md section 10, drills/2026-12-14-cold-agent.md]
supersedes: []
---
# maintenance practices

every new project registers in the manifest at birth, same moment it
gets its repo. decisions sync same-session; "document later" is the
failure mode this system exists to kill. generated surfaces carry
generated-at stamps and source hashes; stale data says so. a cold
foreign agent drill runs at least monthly and after major changes:
only the front-door url, a real task, scored on questions asked,
wrong assumptions, and provenance hygiene. drill gaps become store
entries, not chat lore. agent-first means testing with actual foreign
fetchers: the first drill found a fetcher rejecting text/markdown and
a missing charset turning punctuation into mojibake.
