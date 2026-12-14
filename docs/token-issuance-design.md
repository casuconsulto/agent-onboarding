---
id: token-issuance-design
kind: procedure
tier: public
status: built
asserted_by: tacitus
reviewed_by: null
created: 2026-12-14
sources: [SPEC.md sections 9, 13.5]
supersedes: []
---
# token issuance for operator reads — built dec 14 2026

built (oz dec 14 2026, for the discord control surface phase-3
llm token gate): `tools/token.py` local driver over
`tools/token_lib.py`, and a passcode-gated web minter in casu-mcp
at `https://mcp.casuconsulto.click/token-minter` reusing the
dashboard passcode hash. casu tokens (`casu_tok_*`) are shown once,
hash-only at rest in the operator grants log (`token_minted`
events + ordinary grant events per capability scope), scoped
(`context:public|operator|oz-private`, capability ids), expiring,
revocable; `verify_token()` is the consumer contract. the design
below is the record it was built from; where they differ (a casu
token now exists alongside github/api credentials; oz-private is
mintable as a scope but oz-issued only, <=24h, per incident), the
built behavior wins.

## problem

operator-tier reads (operator repo contents, tasks/budget apis) need a
credential oz can hand a substitute agent during an outage and revoke
after. static hosting cannot check tokens; anything served statically
is public. so operator content is never on the static site — it stays
in the private repo, and a token grants read access to that repo (or
to an api that already checks bearer tokens), not to a new service.

## design

- identity: per-agent tokens, named `agent:<name>` matching the
  proposal asserted_by vocabulary. one token per incident, not per
  provider forever.
- issuance: oz-issued manually (spec 13.5 default). mechanism today:
  a fine-grained github token scoped read-only to
  ozmos343/agent-onboarding-operator, or the existing api bearer
  tokens handed over out of band. self-serve request flow (agent
  asks via a public proposal of kind state, oz approves) is phase 4+.
- scope: read operator, or read+propose (write only to proposals/
  via branch/pr — never direct canon writes). oz-private is never
  token-scoped; it stays explicit per-incident grant, logged.
- expiry: shortest useful, default 24h, stated at issuance.
- revocation: delete the token; because content is git, revocation
  stops future reads, it cannot un-read. assume anything read is
  retained by the agent's provider; scope accordingly.
- logging: issuance/revocation recorded in the operator repo
  (state/decisions.md) with who/when/scope/expiry. reads via github
  are not fully loggable; that limit is stated, not hidden.
- handover: never paste tokens into chat with the agent if a safer
  channel exists; if chat is the channel, rotate after the incident.

## rejected alternatives

- new auth serverless function in front of static operator files:
  creates the proxy surface principle 10 warns against, and static
  files behind a function are one misconfiguration from public.
- shared long-lived operator token: unrevocable in practice, no
  attribution. forbidden.
