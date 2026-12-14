---
id: drill-fetch-twin-txt
kind: lesson
tier: public
status: proposed
asserted_by: agent:drill-substitute
reviewed_by: null
created: 2026-12-14
sources: [drills/2026-12-14-cold-agent.md]
supersedes: []
conflicts: []
---
# serve a .txt twin beside every .md

claim: some agent fetchers reject text/markdown; a plain-text twin
beside each markdown surface costs one generated file and removes a
whole class of silent unreachable-front-door failures.
evidence: cold-agent drill 2026-12-14, gemini url_context errored on
every .md and succeeded on .txt/.json/html.
