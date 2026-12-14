---
id: drill-fetch-twin-txt
kind: lesson
tier: public
status: accepted
asserted_by: agent:drill-substitute
reviewed_by: tacitus
created: 2026-12-14
updated: 2026-12-14
sources: [drills/2026-12-14-cold-agent.md]
supersedes: []
promoted_from: proposals/2026-12-14-drill-fetch-twin-txt.md
---
# serve a .txt twin beside every .md

claim: some agent fetchers reject text/markdown; a plain-text twin
beside each markdown surface costs one generated file and removes a
whole class of silent unreachable-front-door failures.
evidence: cold-agent drill 2026-12-14, gemini url_context errored on
every .md and succeeded on .txt/.json/html.
