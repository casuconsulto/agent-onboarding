---
id: acting-tier
kind: procedure
tier: public
status: accepted
asserted_by: tacitus
reviewed_by: null
created: 2026-12-14
sources: [SPEC.md sections 9, 11 phase 4, docs/token-issuance-design.md, oz phase-4 go-ahead 2026-12-14]
supersedes: []
---
# acting tier — scoped credentials + per-agent audit (phase 4)

context is not hands. phase 4 gives a substitute agent a way to act
inside the system under scoped, expiring, revocable, audited authority
— without a new auth service and without shared long-lived tokens.

## pieces

- **authority manifest**: `content/authority.json` is canonical
  (capability, tier, grantors, grant shape, credential type, expiry,
  revocation, audit). public-safe reduction served at
  `https://agent.casuconsulto.click/authority.json` (+ `.txt` twin)
  and embedded in `map.json`. operator detail (credential locations,
  minting steps) lives in the private operator repo `authority.md`.
- **grants log**: append-only jsonl in the operator repo
  (`grants/grants.log`). issued/revoked events, never edited. a grant
  records agent, capability, scope, issued_by, issued_at, expires_at,
  credential_ref (name/fingerprint only — secret-shaped values are
  refused by tooling), reason. tooling: `tools/grant.py
  issue|revoke|list|check`. check enforces expiry, revocation, scope,
  and the never-agent-held capabilities.
- **audit log**: append-only jsonl in the operator repo
  (`audit/audit.log`): at, agent, capability, action, target, result
  (ok|refused|failed), grant_id, detail. tooling: `tools/audit.py
  append|list|summary`. the public site serves counts only
  (`audit/summary.json`); targets and details stay operator-tier.
- **credential material** stays in existing systems: github
  fine-grained tokens oz mints, existing api bearers oz hands over out
  of band, driver/box access held by the operator environment. the
  grant record is the authorization ledger; it never holds a value.

## capabilities (summary; authority.json is canonical)

read-public (no grant) · read-operator · propose · preview-deploy
(scope = exactly one project slug, no wildcard) · task-write ·
switch-flip (oz-only, never agent-held; oz asking is the call being
exercised — confirm scope, operator executes, audit it) · prod-deploy
(oz-approved, grantor oz only) · dns (oz-approved, grantor oz only) ·
secrets (never agent-held raw; secret-pointer only).

## how a substitute agent requests authority

1. state exactly: capability, scope, why, for how long. in chat with
   oz, or as a proposal of kind `state` if oz is not present.
2. oz (or tacitus under standing rules, where the manifest allows)
   issues the grant record and hands over credential material out of
   band. never ask oz to paste a secret into chat if a safer channel
   exists; if chat is the channel, rotate after the incident.
3. act through the sanctioned paths with your identity declared
   (`propose.py` as `agent:<name>`, driver `--as agent:<name>`):
   the tools check the grant mechanically and audit-log the
   outcome, refusals included. `tools/grant.py check` remains as a
   pre-flight probe.
4. when done or expired, the grant is revoked and the token deleted.
   revocation stops future reads; it cannot un-read. scope as if
   anything read is retained by the agent's provider.

## oz steps: mint a github fine-grained token for a substitute agent

oz does this himself; agents never create tokens. ~2 minutes.

read-operator (read the private operator repo):
1. github.com → settings → developer settings → personal access
   tokens → fine-grained tokens → generate new token.
2. name it for the agent + incident, e.g. `agent-drill-substitute-2026-12-14`.
3. expiration: shortest useful, default 1 day (custom, max per
   manifest). resource owner: ozmos343.
4. repository access: only select repositories →
   `agent-onboarding-operator` (add `agent-onboarding` only if the
   agent must push proposals there).
5. permissions: repository → contents: read-only. everything else
   no access. (metadata read is automatic.)
6. generate, copy once, hand to the agent out of band. record the
   grant (`tools/grant.py issue --credential-ref 'github fine-grained
   token: <name>'`) — name only, never the value.
7. after the incident: delete the token in the same settings page,
   revoke the grant record.

propose-write variant: contents read-and-write, and the agent works
on a `proposals/<agent>` branch or opens a pr — never direct canon
writes, never force-push. same expiry/revocation discipline.

## enforcement (mechanical since 2026-12-14, oz approved)

the phase 4 drill proposal (`drill-grant-enforcement-wiring`,
promoted to canon) named the gap: check() existed but the acting
paths didn't call it. now they do, via `authority_lib.enforce()`:

- **propose.py**: filing as `agent:<name>`/`human:<name>` requires
  a live `propose` grant with scope = inbox tier (`public` or
  `operator`). refusal exits 1, files nothing, audit-logs itself.
  successful filing audit-logs `ok` with the grant id; a filing
  that fails after the door audit-logs `failed`. oz/tacitus exempt.
  agents without a grant use the chat-filing route (oz/tacitus
  files verbatim). `--check` stays pure validation.
- **deploy driver**: `--as <identity>` (default `tacitus`, exempt,
  default path unchanged). non-operator preview deploys require a
  live `preview-deploy` grant scoped to exactly that project slug,
  checked before anything deploys (dry-run included — it is the
  grant probe; an allowed dry-run audit-logs nothing). prod and
  service channels refuse non-operator identities always
  (oz-approved; operator executes). refusal exits 8, deploys
  nothing, audit-logs itself; completed agent deploys audit-log
  `ok`/`failed` automatically. ledger requester becomes the
  `--as` identity unless `--requester` was set explicitly.
- **ingest**: mutating commands (ship/submit/activate/rollback)
  refuse non-operator `--as` (or an `agent:`/`human:` requester)
  always, exit 8, audit-logged. local `bundle` builds ungated.
- **fail closed**: grants/audit logs or authority tooling
  unreachable for a non-operator identity = refused, never
  waved through. log locations: `$AGENT_ONBOARDING_GRANTS_LOG` /
  `$AGENT_ONBOARDING_AUDIT_LOG` / `$AGENT_ONBOARDING_OPERATOR_DIR`,
  default `~/workspace/agent-onboarding-operator`; driver finds
  the tools via `$AGENT_ONBOARDING_TOOLS`, default
  `~/workspace/agent-onboarding/tools`.
- no manual audit step remains on the propose/driver paths.

## honest limits

- enforcement binds the declared identity (`asserted_by`, `--as`).
  a determined agent with box access can lie about identity or
  bypass the tools entirely — git history, the driver ledger, and
  the audit log make that visible, not impossible. credential
  scoping (github tokens, box access) is the hard boundary; this
  is the mechanical door + visibility layer.
- task-write and other api capabilities are not yet wired into
  their acting paths; propose + preview-deploy + prod/ingest
  refusal are.
- reads via github are not fully loggable; stated, not hidden.
- no self-serve issuance. oz-issued manually (spec 13.5 default).
