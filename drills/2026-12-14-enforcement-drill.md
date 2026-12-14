# enforcement drill — 2026-12-14

oz approved building the enforcement wiring named by the phase 4
drill proposal `drill-grant-enforcement-wiring` (promoted to canon
`knowledge/lessons/drill-grant-enforcement-wiring.md` by tacitus,
oz-approved build). this drill re-runs the acting mechanics
against the wired doors: the tools themselves refuse, no manual
check() step anywhere.

honest split, same as phase 4: identity `agent:drill-substitute`
simulated (tacitus executed locally, no credential minted, grant
records say so); mechanics, refusals, audit, and deploy real.

## sequence (all times utc, audit log is the record)

1. **pre-grant filing refused by propose.py** 08:43:13 — same
   proposal file, exit 1, `no live propose grant ... scope=public`,
   refusal audit-logged automatically. nothing filed.
2. grants issued: propose `g-e63974f5d0e3` scope `public`,
   preview-deploy `g-86286385f089` scope `agent-onboarding`, 2h.
3. **filing passes through the door** 08:43:18 —
   `drill-enforcement-door-live` filed, audit `ok` with grant id,
   committed/pushed @ 0957928.
4. **preview deploy through the door** 08:43:54 — driver
   `--as agent:drill-substitute`, authority allowed with grant id
   in the result json, ledger requester = the agent identity,
   deploy token `agent-or564qjayckktq2ovbmjkxm7m4` observed live,
   audit `ok` appended by the driver itself.
5. both grants revoked.
6. **post-revoke filing refused by propose.py** 08:44:00 — exit 1,
   `grant g-e63974f5d0e3 revoked`, audit-logged.
7. **post-revoke deploy refused by the driver** 08:44:02 — exit 8,
   `grant g-86286385f089 revoked`, audit-logged, nothing deployed
   (dry-run probe; enforcement runs before dry-run handling).
8. **prod channel refused always** 08:44:04 — exit 8, oz-approved
   capability, audit-logged under prod-deploy.

## test evidence (before commit/deploy)

- agent-onboarding suite 45/45, incl. 7 new enforcement tests
  (no-grant, missing-log fail-closed, expired, wrong-scope, valid,
  revoked-after-pass, operator-exempt) driving propose.py as a
  subprocess.
- deploy-budget: 8 new driver authority tests (no-grant, valid,
  expired/revoked, out-of-scope, prod-even-with-oz-grant,
  fail-closed, default-tacitus-unchanged, ingest refusal) +
  existing driver+ingest suites 70/70.

## verdict

enforcement is mechanical for propose + preview-deploy, with
prod/service/ingest refusing non-operators always, fail-closed
log semantics, and automatic audit on every door event. remaining
limits, stated: identity is declared (credential scoping is the
hard boundary), task-write path not yet wired, true foreign
acting test still needs an oz-minted token + write-capable agent.
