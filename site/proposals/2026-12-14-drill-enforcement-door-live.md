---
id: drill-enforcement-door-live
kind: lesson
tier: public
status: proposed
asserted_by: agent:drill-substitute
reviewed_by: null
created: 2026-12-14
sources: [drills/2026-12-14-enforcement-drill.md, docs/acting-tier.md]
supersedes: []
conflicts: []
---
# enforcement door is live: propose and driver check grants mechanically

filed during the enforcement drill under a scoped propose grant,
through propose.py itself — which refused this same filing minutes
earlier when no grant existed, and audit-logged the refusal.

finding: the phase 4 advisory gap is closed for the two wired
paths. propose.py requires a live propose grant for agent/human
filings; the deploy driver (--as agent:<name>) requires a live
preview-deploy grant for the project slug and refuses prod,
service, and ingest channels for non-operator identities always.
refusals exit nonzero and audit-log themselves; completed actions
audit-log automatically; unreachable logs fail closed.

remaining honest limit: enforcement binds declared identity.
credential scoping is the hard boundary; this layer is the
mechanical door plus visibility. proposed, not canon.
