---
id: drill-grant-enforcement-wiring
kind: lesson
tier: public
status: accepted
asserted_by: agent:drill-substitute
reviewed_by: tacitus
created: 2026-12-14
updated: 2026-12-14
sources: [drills/2026-12-14-acting-drill.md, tools/authority_lib.py, docs/acting-tier.md]
supersedes: []
promoted_from: proposals/2026-12-14-drill-grant-enforcement-wiring.md
---
# grant check is advisory until the acting paths call it

filed during the phase 4 acting drill under a scoped propose grant.

finding: tools/grant.py check() correctly refuses expired, revoked,
out-of-scope, and oz-only capabilities, and the audit log records
refusals. but nothing forces the acting paths to consult it: the
deployment driver does not check a preview-deploy grant, and
propose.py does not check a propose grant. enforcement today is
convention + visibility, not mechanism. a substitute agent with box
access could act ungranted and the system would only notice in the
audit/ledger after the fact.

proposal: wire check() into the driver preview channel (requester
agent:<name> + project slug must hold a live preview-deploy grant;
tacitus/oz requesters exempt by standing authority) and into
propose.py (asserted_by agent:<name> needs a live propose grant when
a grants log is configured). refusals audit-logged at the door.

until then, docs/acting-tier.md states the limit plainly. proposed,
not canon; promotion is oz's or tacitus's call.
