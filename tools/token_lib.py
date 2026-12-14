#!/usr/bin/env python3
"""oz token minter core (spec 9; oz dec 14 2026).

a token is credential material for the grants system, not a parallel
universe: minting appends, into the same append-only operator grants
log grant.py uses,

- one {"event": "token_minted", ...} record holding only the sha256
  hash of the token plus metadata (agent, scopes, issued, expiry), and
- one ordinary grant "issued" event per capability scope, with
  credential_ref naming the token by id + fingerprint, so the
  existing check()/enforce() doors work unchanged.

revoking a token appends token_revoked plus a grant "revoked" event
for each linked grant. the plaintext token is returned by mint()
exactly once and is never written anywhere by this module.

scope vocabulary (comma-separated at the cli):
  context:public      read-public tier (no grant needed; recorded)
  context:operator    -> read-operator capability, scope *
  context:oz-private  oz-related context gate; no capability exists
                      for it by design (spec 9: explicit oz grant
                      per incident). token-record scope only,
                      issued_by must be oz, ttl capped at 24h.
  <capability>        any agent-holdable capability id from
                      content/authority.json (propose, task-write,
                      read-operator, prod-deploy, dns, ...)
  <capability>:<x>    capability with grant scope x
                      (preview-deploy:<project-slug> is the shape;
                      preview-deploy without a slug is refused by
                      issue_grant, as before)

verification contract for consumers (discord control surface, apis):
  verify_token(log_path, presented, required_scope=None)
    -> (ok, record_or_None, reason)
  hash the presented token with sha256, constant-time compare
  against stored hashes, then enforce revoked/expiry/scope. a
  consumer in another language needs only: sha256 hex of the exact
  token string, lookup in the token_minted records of the grants
  log, expiry + revoked + scope checks. never log the presented
  token; log token_id + fingerprint instead.
"""
import datetime
import hashlib
import hmac
import secrets

import authority_lib as al

TOKEN_PREFIX = "casu_tok_"
OZ_PRIVATE_SCOPE = "context:oz-private"
OZ_PRIVATE_MAX_HOURS = 24
CONTEXT_SCOPES = {
    "context:public": ("read-public", "*"),
    "context:operator": ("read-operator", "*"),
    OZ_PRIVATE_SCOPE: (None, None),
}


def _hash(token):
    return hashlib.sha256(token.encode()).hexdigest()


def fingerprint(token_hash):
    return token_hash[:12]


def parse_ttl(s):
    """'24h' / '30m' / '7d' / bare hours -> hours (float)."""
    if s is None:
        return 24.0
    s = str(s).strip().lower()
    mult = {"m": 1 / 60, "h": 1.0, "d": 24.0}
    if s and s[-1] in mult:
        return float(s[:-1]) * mult[s[-1]]
    return float(s)


def resolve_scopes(scope_strs, caps):
    """['context:operator', 'preview-deploy:blog'] ->
    [(scope_str, capability_or_None, grant_scope_or_None), ...]
    raises ValueError on unknown / never-agent-held scopes."""
    out = []
    for raw in scope_strs:
        s = raw.strip()
        if not s:
            continue
        if s in CONTEXT_SCOPES:
            cap, gscope = CONTEXT_SCOPES[s]
            out.append((s, cap, gscope))
            continue
        cap_id, _, gscope = s.partition(":")
        cap = caps.get(cap_id)
        if cap is None:
            raise ValueError(
                f"unknown scope {s!r}; known: context:public, "
                "context:operator, context:oz-private, or a capability "
                f"id from authority.json {sorted(caps)}")
        if not cap["agent_may_hold"]:
            raise ValueError(
                f"{cap_id} is never agent-held (tier {cap['tier']}); "
                "no token scope can carry it")
        if not cap["grantors"] and cap_id != "read-public":
            raise ValueError(f"{cap_id} takes no grant")
        out.append((s, cap_id, gscope or "*"))
    if not out:
        raise ValueError("at least one scope required")
    return out


def read_tokens(log_path):
    """fold token_minted/token_revoked events into current records."""
    tokens = {}
    for ev in al._read_log(log_path):
        if ev.get("event") == "token_minted":
            tokens[ev["token_id"]] = dict(ev, revoked_at=None)
        elif ev.get("event") == "token_revoked" \
                and ev["token_id"] in tokens:
            tokens[ev["token_id"]]["revoked_at"] = ev["at"]
            tokens[ev["token_id"]]["revoked_by"] = ev.get("by")
    return tokens


def mint(log_path, caps, agent, scope_strs, ttl_hours=24.0,
         issued_by="oz", note="", now=None):
    """mint one token. returns (plaintext_token, record).
    plaintext exists only in the return value; store holds hash only.
    raises ValueError on any refusal (nothing appended on refusal:
    all validation happens before the first append)."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    if not al.ASSERTED_RE.match(agent or "") or \
            not agent.startswith(("agent:", "human:")):
        raise ValueError(
            f"bad agent identity {agent!r} (want agent:<name> or "
            "human:<name>; operators hold standing authority and "
            "never need tokens)")
    if not ttl_hours or ttl_hours <= 0:
        raise ValueError("expiry required: tokens always expire")
    resolved = resolve_scopes(scope_strs, caps)
    # validate every capability grant up front so a refusal midway
    # cannot leave a half-minted token in the log.
    for s, cap_id, gscope in resolved:
        if s == OZ_PRIVATE_SCOPE:
            if issued_by != "oz":
                raise ValueError(
                    "context:oz-private is oz-issued only, per "
                    "incident (spec 9); tacitus cannot mint it")
            if ttl_hours > OZ_PRIVATE_MAX_HOURS:
                raise ValueError(
                    f"context:oz-private ttl capped at "
                    f"{OZ_PRIVATE_MAX_HOURS}h (shortest useful)")
            continue
        cap = caps[cap_id]
        if cap_id == "read-public":
            continue
        if issued_by not in cap["grantors"]:
            raise ValueError(
                f"{cap_id} may only be granted by {cap['grantors']}, "
                f"not {issued_by!r}")
        if cap["max_expiry_hours"] and ttl_hours > cap["max_expiry_hours"]:
            raise ValueError(
                f"ttl {ttl_hours}h exceeds max "
                f"{cap['max_expiry_hours']}h for {cap_id}")
        if cap_id == "preview-deploy" and gscope == "*":
            raise ValueError(
                "preview-deploy scope must name exactly one project "
                "slug: preview-deploy:<slug>")
    token = TOKEN_PREFIX + secrets.token_urlsafe(32)
    thash = _hash(token)
    token_id = "tok-" + thash[:12]
    if token_id in read_tokens(log_path):
        raise ValueError("token id collision; mint again")
    expires = now + datetime.timedelta(hours=ttl_hours)
    grant_ids = []
    for s, cap_id, gscope in resolved:
        if cap_id is None or cap_id == "read-public":
            continue
        ev = al.issue_grant(
            log_path, caps, agent, cap_id, gscope, issued_by,
            f"casu token {token_id} sha256:{fingerprint(thash)}",
            note or f"token {token_id} scope {s}", ttl_hours, now=now)
        grant_ids.append(ev["grant_id"])
    record = {"event": "token_minted", "token_id": token_id,
              "agent": agent, "scopes": [s for s, _, _ in resolved],
              "sha256": thash, "issued_by": issued_by,
              "issued_at": al.now_iso(now),
              "expires_at": al.now_iso(expires),
              "grant_ids": grant_ids, "note": note}
    al._append(log_path, record)
    return token, dict(record, revoked_at=None)


def verify_token(log_path, presented, required_scope=None, now=None):
    """the consumer contract. (ok, record_or_None, reason).
    constant-time hash comparison; expiry/revoked/scope enforced.
    reason never contains token material."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    if not presented or not presented.startswith(TOKEN_PREFIX):
        return False, None, "not a casu token (bad prefix)"
    phash = _hash(presented.strip())
    record = None
    for rec in read_tokens(log_path).values():
        if hmac.compare_digest(rec["sha256"], phash):
            record = rec
    if record is None:
        return False, None, "unknown token"
    if record["revoked_at"]:
        return False, record, f"token {record['token_id']} revoked"
    if al.parse_iso(record["expires_at"]) <= now:
        return False, record, \
            f"token {record['token_id']} expired {record['expires_at']}"
    if required_scope and required_scope not in record["scopes"]:
        return False, record, (
            f"out of scope: token covers {record['scopes']}, "
            f"asked {required_scope!r}")
    return True, record, (
        f"token {record['token_id']} for {record['agent']} live "
        f"until {record['expires_at']}")


def revoke_token(log_path, token_id=None, agent=None, by="oz", now=None):
    """revoke by id, or every live token for an agent. also revokes
    linked grants so check()/enforce() refuse immediately.
    returns list of revoked token_ids."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    tokens = read_tokens(log_path)
    if token_id:
        targets = [tokens[token_id]] if token_id in tokens else []
        if not targets:
            raise ValueError(f"unknown token {token_id}")
    elif agent:
        targets = [t for t in tokens.values()
                   if t["agent"] == agent and not t["revoked_at"]]
        if not targets:
            raise ValueError(f"no live tokens for {agent}")
    else:
        raise ValueError("revoke needs --id or --agent")
    grants = al.read_grants(log_path)
    done = []
    for t in targets:
        if t["revoked_at"]:
            raise ValueError(f"token {t['token_id']} already revoked")
        for gid in t["grant_ids"]:
            if gid in grants and not grants[gid]["revoked_at"]:
                al.revoke_grant(log_path, gid, by, now=now)
        al._append(log_path, {"event": "token_revoked",
                              "token_id": t["token_id"], "by": by,
                              "at": al.now_iso(now)})
        done.append(t["token_id"])
    return done


def list_tokens(log_path, now=None):
    """metadata only; hash reduced to fingerprint."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    out = []
    for t in read_tokens(log_path).values():
        if t["revoked_at"]:
            state = "revoked"
        elif al.parse_iso(t["expires_at"]) <= now:
            state = "expired"
        else:
            state = "live"
        out.append({"token_id": t["token_id"], "agent": t["agent"],
                    "scopes": t["scopes"], "state": state,
                    "issued_by": t["issued_by"],
                    "issued_at": t["issued_at"],
                    "expires_at": t["expires_at"],
                    "fingerprint": fingerprint(t["sha256"]),
                    "note": t.get("note", "")})
    return sorted(out, key=lambda t: t["issued_at"])
