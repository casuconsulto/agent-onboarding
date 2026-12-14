#!/usr/bin/env python3
"""acting tier core (spec 9, phase 4): authority manifest, scoped
grants, per-agent audit.

shape, deliberately boring:
- capabilities are data: content/authority.json (public-safe fields).
  operator detail lives in the private operator repo.
- grants are an append-only jsonl log in the operator repo
  (grants/grants.log): issued/revoked events, never edited in place.
  a grant references credential material by name/fingerprint only;
  secret-shaped credential_ref values are refused at issue.
- audit is an append-only jsonl log in the operator repo
  (audit/audit.log). the public site serves counts only.
- check() is the enforcement point other tooling calls before acting.
  it refuses: unknown capability, agent holding an oz-only capability,
  missing/expired/revoked grant, out-of-scope grant.
- enforce() is what the acting paths actually call (propose.py, the
  deployment driver): oz/tacitus exempt by standing authority;
  agent:*/human:* identities need a live grant, refusals are
  audit-logged at the door, and unreachable logs fail closed.
- no new auth service, no shared long-lived tokens (spec principle 10,
  docs/token-issuance-design.md).
"""
import datetime
import hashlib
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from proposal_lib import ASSERTED_RE, SECRET_RES  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUBLIC_FIELDS = ("id", "tier", "description", "grantors", "grant_shape",
                 "credential_type", "default_expiry_hours",
                 "agent_may_hold", "revocation", "audit")


def load_authority(path=None):
    p = pathlib.Path(path) if path else ROOT / "content" / "authority.json"
    data = json.loads(p.read_text())
    return {c["id"]: c for c in data["capabilities"]}


def public_reduction(caps):
    """served view: every capability, public-safe fields only."""
    return [{k: c.get(k) for k in PUBLIC_FIELDS} for c in caps.values()]


def now_iso(now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    return now.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(
        tzinfo=datetime.timezone.utc)


def _append(path, obj):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as f:
        f.write(json.dumps(obj, sort_keys=True) + "\n")


def _read_log(path):
    p = pathlib.Path(path)
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


# ---- grants -------------------------------------------------------------

def read_grants(log_path):
    """fold the append-only log into current grant records."""
    grants = {}
    for ev in _read_log(log_path):
        if ev["event"] == "issued":
            grants[ev["grant_id"]] = dict(ev, revoked_at=None)
        elif ev["event"] == "revoked" and ev["grant_id"] in grants:
            grants[ev["grant_id"]]["revoked_at"] = ev["at"]
            grants[ev["grant_id"]]["revoked_by"] = ev.get("by")
    return grants


def issue_grant(log_path, caps, agent, capability, scope, issued_by,
                credential_ref, reason, hours=None, now=None):
    """validate + append an issued event. raises ValueError on refusal."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    cap = caps.get(capability)
    if cap is None:
        raise ValueError(f"unknown capability {capability!r}")
    if not ASSERTED_RE.match(agent or ""):
        raise ValueError(f"bad agent identity {agent!r} (want agent:<name>)")
    if not cap["agent_may_hold"] and agent.startswith("agent:"):
        raise ValueError(
            f"{capability} is never agent-held (tier {cap['tier']}); "
            "oz's call only, executed by the operator when oz asks")
    if not cap["grantors"]:
        raise ValueError(f"{capability} takes no grant ({cap['grant_shape']})")
    if issued_by not in cap["grantors"]:
        raise ValueError(
            f"{capability} may only be granted by {cap['grantors']}, "
            f"not {issued_by!r}")
    if not scope or scope == "*" and capability == "preview-deploy":
        raise ValueError("preview-deploy scope must name exactly one "
                         "project slug, no wildcard for agents")
    if any(r.search(credential_ref or "") for r in SECRET_RES):
        raise ValueError("credential_ref looks secret-shaped; reference "
                         "credentials by name/fingerprint only, never value")
    hours = hours if hours is not None else cap["default_expiry_hours"]
    if not hours or hours <= 0:
        raise ValueError("expiry required: grants always expire")
    if cap["max_expiry_hours"] and hours > cap["max_expiry_hours"]:
        raise ValueError(f"expiry {hours}h exceeds max "
                         f"{cap['max_expiry_hours']}h for {capability}")
    expires = now + datetime.timedelta(hours=hours)
    seed = f"{agent}|{capability}|{scope}|{now_iso(now)}"
    grant_id = "g-" + hashlib.sha256(seed.encode()).hexdigest()[:12]
    if grant_id in read_grants(log_path):
        raise ValueError(f"duplicate grant id {grant_id}")
    ev = {"event": "issued", "grant_id": grant_id, "agent": agent,
          "capability": capability, "scope": scope,
          "issued_by": issued_by, "issued_at": now_iso(now),
          "expires_at": now_iso(expires),
          "credential_ref": credential_ref, "reason": reason}
    _append(log_path, ev)
    return ev


def revoke_grant(log_path, grant_id, by, now=None):
    grants = read_grants(log_path)
    g = grants.get(grant_id)
    if g is None:
        raise ValueError(f"unknown grant {grant_id}")
    if g["revoked_at"]:
        raise ValueError(f"grant {grant_id} already revoked")
    ev = {"event": "revoked", "grant_id": grant_id, "by": by,
          "at": now_iso(now)}
    _append(log_path, ev)
    return ev


def check(log_path, caps, agent, capability, scope, now=None):
    """(ok, grant_id_or_None, reason). the refusal path is the product."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    cap = caps.get(capability)
    if cap is None:
        return False, None, f"unknown capability {capability!r}"
    if not cap["agent_may_hold"] and (agent or "").startswith("agent:"):
        return False, None, (f"{capability} is never agent-held "
                             f"(tier {cap['tier']}); oz's call only")
    if capability == "read-public":
        return True, None, "public tier, no grant needed"
    cands = [g for g in read_grants(log_path).values()
             if g["agent"] == agent and g["capability"] == capability]
    if not cands:
        return False, None, f"no grant for {agent} / {capability}"
    scoped = [g for g in cands if g["scope"] in (scope, "*")]
    if not scoped:
        have = sorted({g["scope"] for g in cands})
        return False, None, (f"out of scope: grant covers {have}, "
                             f"asked {scope!r}")
    live = [g for g in scoped if not g["revoked_at"]
            and parse_iso(g["expires_at"]) > now]
    if not live:
        g = scoped[-1]
        why = "revoked" if g["revoked_at"] else \
            f"expired {g['expires_at']}"
        return False, g["grant_id"], f"grant {g['grant_id']} {why}"
    g = live[-1]
    return True, g["grant_id"], f"grant {g['grant_id']} live until {g['expires_at']}"


# ---- audit --------------------------------------------------------------

RESULTS = {"ok", "refused", "failed"}


def audit_append(log_path, agent, capability, action, target, result,
                 grant_id=None, detail="", now=None):
    if result not in RESULTS:
        raise ValueError(f"result must be one of {sorted(RESULTS)}")
    if any(r.search(detail or "") or r.search(target or "")
           for r in SECRET_RES):
        raise ValueError("audit entry looks secret-shaped; refused")
    ev = {"at": now_iso(now), "agent": agent, "capability": capability,
          "action": action, "target": target, "result": result,
          "grant_id": grant_id, "detail": detail}
    _append(log_path, ev)
    return ev


def audit_list(log_path, agent=None, since=None):
    out = _read_log(log_path)
    if agent:
        out = [e for e in out if e["agent"] == agent]
    if since:
        out = [e for e in out if e["at"] >= since]
    return out


def audit_summary(log_path, generated_at):
    """public-safe: counts only, no targets, no details."""
    events = _read_log(log_path)
    by_cap, by_result, agents = {}, {}, set()
    for e in events:
        by_cap[e["capability"]] = by_cap.get(e["capability"], 0) + 1
        by_result[e["result"]] = by_result.get(e["result"], 0) + 1
        agents.add(e["agent"])
    return {"generated_at": generated_at,
            "note": "counts only; full audit log is operator-tier",
            "events": len(events), "agents": sorted(agents),
            "by_capability": by_cap, "by_result": by_result,
            "last_event_at": events[-1]["at"] if events else None}


# ---- enforcement (acting paths call this, not check() directly) ----------

OPERATORS = {"oz", "tacitus"}
DEFAULT_OPERATOR_DIR = "~/workspace/agent-onboarding-operator"


def resolve_logs(grants_log=None, audit_log=None, env=None):
    """where the grants/audit logs live. explicit arg > env
    (AGENT_ONBOARDING_GRANTS_LOG / AGENT_ONBOARDING_AUDIT_LOG /
    AGENT_ONBOARDING_OPERATOR_DIR) > documented default clone path."""
    env = os.environ if env is None else env
    base = pathlib.Path(
        env.get("AGENT_ONBOARDING_OPERATOR_DIR") or
        DEFAULT_OPERATOR_DIR).expanduser()
    grants = pathlib.Path(grants_log or
                          env.get("AGENT_ONBOARDING_GRANTS_LOG") or
                          base / "grants" / "grants.log").expanduser()
    audit = pathlib.Path(audit_log or
                         env.get("AGENT_ONBOARDING_AUDIT_LOG") or
                         base / "audit" / "audit.log").expanduser()
    return grants, audit


def enforce(agent, capability, scope, action, target,
            grants_log=None, audit_log=None, caps=None, now=None):
    """the door. returns (ok, grant_id_or_None, reason).

    oz/tacitus: exempt by standing authority, nothing logged here.
    agent:*/human:*: live grant required; refusal audit-logged before
    returning; grants log unreachable -> fail closed (refused), audit
    attempted anyway and its failure named in the reason. on ok the
    caller audit-logs the completed action (ok/failed) with the
    returned grant id — enforce() only logs refusals, so an allowed
    action that then fails is not recorded as ok."""
    if agent in OPERATORS:
        return True, None, f"{agent} exempt by standing authority"
    grants_path, audit_path = resolve_logs(grants_log, audit_log)
    caps = caps if caps is not None else load_authority()

    def refuse(gid, why):
        try:
            audit_append(audit_path, agent, capability, action, target,
                         "refused", gid, why, now=now)
        except Exception as exc:  # audit unreachable: still refuse
            why = f"{why}; audit append also failed: {exc}"
        return False, gid, why

    if not grants_path.is_file():
        return refuse(None, f"grants log unreachable at {grants_path}; "
                            "failing closed for non-operator identity")
    try:
        ok, gid, why = check(grants_path, caps, agent, capability,
                             scope, now)
    except Exception as exc:
        return refuse(None, f"grant check errored ({exc}); failing closed")
    if not ok:
        return refuse(gid, why)
    # allowed: the completed action must be audit-logged by the
    # caller, so prove the audit log is appendable before acting.
    try:
        audit_path.parent.mkdir(parents=True, exist_ok=True)
        with audit_path.open("a"):
            pass
    except Exception as exc:
        return False, gid, (f"audit log unreachable at {audit_path} "
                            f"({exc}); failing closed, action not taken")
    return True, gid, why


def audit_outcome(agent, capability, action, target, result,
                  grant_id=None, detail="", audit_log=None, now=None):
    """caller-side completion audit for an enforce()-allowed action.
    operators are not logged (standing authority, existing ledgers)."""
    if agent in OPERATORS:
        return None
    _g, audit_path = resolve_logs(audit_log=audit_log)
    return audit_append(audit_path, agent, capability, action, target,
                        result, grant_id, detail, now=now)
