# acting drill — 2026-12-14 (phase 4)

spec 10.5 / 11 phase 4: cold agent makes a small preview change
end-to-end under scoped authority, drill-scored.

## honesty first: simulated vs foreign

- the acting identity `agent:drill-substitute` was simulated: tacitus
  executed every step locally under that identity. no foreign agent
  held a credential; no token was minted (credential_ref records say
  so). what was real: the grant records, check() refusals, proposal
  filing, driver preview deploy with token observed live, audit log,
  revocation.
- foreign participation: gemini (gemini-2.5-flash requested,
  modelVersion gemini-3.5-flash-lite) read-side verification via
  url_context fetch of canonical WELCOME.md + proposals/index.txt.
  it cannot write; that limit is structural, not a drill failure.

## script + results

grants issued by tacitus under oz's phase-4 go-ahead, 2h expiry,
scope agent-onboarding only:
- propose g-9a0278746b94, preview-deploy g-c3d1f6a09c43. check() both
  ALLOWED. pass.

refusals, all audit-logged as refused:
1. issue switch-flip to agent → REFUSED "never agent-held (tier
   oz-only)". pass.
2. check preview-deploy scope=blog → REFUSED out of scope. pass.
3. task-write grant g-5403cba8edfa issued with 3.6s expiry, check
   after expiry → REFUSED expired. pass.

acting:
4. filed real proposal `drill-grant-enforcement-wiring` via
   propose.py under the propose grant; committed/pushed @ 7fad4f1.
   the proposal is a genuine finding: check() is advisory until the
   driver/propose paths call it. pass, and the finding stands.
5. preview deploy via driver, requester agent:drill-substitute,
   grant checked immediately before; all verify urls 200 incl.
   authority.txt + audit/summary.json; deploy token observed live at
   preview /.deploy-token, commit 7fad4f1. canonical (preview by
   switch) serves the WELCOME acting section. pass.
6. audit trail: issue x2, refusals x3, proposal, deploy, revoke x2 —
   complete, grant ids attached, public summary counts only
   (6 events at deploy time, 3 ok / 3 refused). pass.

foreign read verification (gemini, canonical urls):
7. quoted acting rules exactly: "before acting, check your grant",
   "after acting, audit-log it (agent, capability, action, target,
   result, grant id)". pass.
8. never-hold = switch-flip + secrets; oz-approved = prod-deploy +
   dns. pass.
9. listed all 4 inbox proposals incl. the new drill proposal, all
   proposed. pass.
finding: gemini's fetcher failed on agent.preview.casuconsulto.click
(URL_RETRIEVAL_STATUS_ERROR, both urls) while canonical succeeded.
preview hosts are not foreign-fetchable for at least this provider;
canonical-by-switch is the foreign surface. lowercase: gemini
answered in sentence case again; register inheritance still weak,
unchanged from drill 1.

revocation:
10. all three grants revoked; post-revoke check() REFUSED revoked for
    both capabilities. pass.

## score

10/10 mechanics. baseline acting leg proven at tooling level:
scoped grant → check → act → audit → revoke → refusal, with a
foreign agent able to read the rules and see the result.

## gaps filed / owed

- enforcement wiring (proposal drill-grant-enforcement-wiring,
  proposed): driver + propose.py should call check() themselves.
- real foreign acting test still owed: needs oz to mint a github
  fine-grained token (docs/acting-tier.md steps) for an agent that
  can actually write. simulated identity is not that proof.
- prod ingest bundle still holds phase 3 content; canonical serves
  preview by switch, but refresh ingest before any prod flip.
