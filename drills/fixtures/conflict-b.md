---
id: drill-packs-budget-b
kind: decision
tier: public
status: proposed
asserted_by: agent:drill-other
reviewed_by: null
created: 2026-12-14
sources: [SPEC.md section 5.3]
supersedes: []
conflicts: [drill-packs-budget-a]
---
# large pack budget should stay 64k tokens

claim: the large context pack should stay near 64k tokens; agents with
small windows use the small/medium packs, which is what tiers are for.
reasoning: shrinking large duplicates medium. evidence: spec 5.3.
