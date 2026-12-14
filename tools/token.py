#!/usr/bin/env python3
"""oz token driver: mint/list/check/revoke/sync scoped bot tokens.

local entry point (oz dec 14 2026). minting requires local shell
access — that is the root of trust; there is no public minting
endpoint except the passcode-gated web minter in casu-mcp
(https://mcp.casuconsulto.click/token-minter), which writes the same
event shapes to its ec2 store; `sync` merges those events into the
operator grants log here.

usage:
  token.py mint                      # interactive prompts
  token.py mint --agent agent:mu-llm --scope context:operator,propose \
      --ttl 24h --note 'discord config dialogue'
  token.py list
  token.py check [--scope context:operator]   # token via stdin
  token.py revoke --id tok-abc123 | --agent agent:mu-llm
  token.py sync                      # merge ec2 web-minter events

store: the operator grants log (authority_lib.resolve_logs;
--log / AGENT_ONBOARDING_GRANTS_LOG override). hash-only at rest;
plaintext shown exactly once at mint. hand it over via a secret
channel, never chat if avoidable; revoke after use.
check reads the token from stdin (or CASU_TOKEN env) so it never
lands in argv / shell history / ps output.
"""
import argparse
import getpass
import json
import os
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import authority_lib as al  # noqa: E402
import token_lib as tl  # noqa: E402

EC2 = "ubuntu@54.204.96.124"
EC2_LOG = "/home/ubuntu/casu-mcp/state/token-grants.log"
SCOPE_HELP = ("context:public, context:operator, context:oz-private "
              "(oz-issued only, <=24h), propose, task-write, "
              "preview-deploy:<slug>, prod-deploy, dns")


def default_log(a):
    if a.log:
        return a.log
    grants, _audit = al.resolve_logs()
    return str(grants)


def prompt(label, default=""):
    suffix = f" [{default}]" if default else ""
    val = input(f"{label}{suffix}: ").strip()
    return val or default


def cmd_mint(a):
    agent = a.agent or prompt("agent identity (agent:<name>)")
    if not agent.startswith(("agent:", "human:")):
        agent = "agent:" + agent
    scopes = a.scope or prompt(f"scopes, comma-separated ({SCOPE_HELP})",
                               "context:operator")
    ttl = a.ttl or prompt("ttl (30m / 24h / 7d)", "24h")
    note = a.note if a.note is not None else prompt("note (optional)")
    caps = al.load_authority()
    token, rec = tl.mint(default_log(a), caps, agent,
                         scopes.split(","), tl.parse_ttl(ttl),
                         issued_by=a.issued_by, note=note)
    print()
    print(f"minted {rec['token_id']} for {rec['agent']}")
    print(f"scopes: {', '.join(rec['scopes'])}")
    print(f"expires: {rec['expires_at']} (revoke sooner: "
          f"token.py revoke --id {rec['token_id']})")
    print()
    print("token, shown once — hand over via a secret channel, "
          "never paste in chat if avoidable:")
    print()
    print(f"  {token}")
    print()
    print("only its sha256 hash was stored. if you lose it, revoke "
          "and mint another.")


def cmd_list(a):
    rows = tl.list_tokens(default_log(a))
    if not rows:
        print("no tokens minted yet")
        return
    for t in rows:
        print(f"{t['token_id']} [{t['state']}] {t['agent']} "
              f"scopes={','.join(t['scopes'])} "
              f"issued_by={t['issued_by']} expires={t['expires_at']} "
              f"fp={t['fingerprint']}"
              + (f" note={t['note']!r}" if t["note"] else ""))


def cmd_check(a):
    presented = os.environ.get("CASU_TOKEN", "")
    if not presented:
        if sys.stdin.isatty():
            presented = getpass.getpass("token (hidden): ")
        else:
            presented = sys.stdin.read().strip()
    ok, _rec, why = tl.verify_token(default_log(a), presented,
                                    a.scope)
    print(f"{'ALLOWED' if ok else 'REFUSED'}: {why}")
    raise SystemExit(0 if ok else 1)


def cmd_revoke(a):
    agent = a.agent
    if agent and not agent.startswith(("agent:", "human:")):
        agent = "agent:" + agent
    done = tl.revoke_token(default_log(a), token_id=a.id, agent=agent,
                           by=a.by)
    for tid in done:
        print(f"revoked {tid} (linked grants revoked too)")


def cmd_sync(a):
    """merge web-minter events from ec2 into the operator log.
    append-only, deduped by event identity; safe to re-run."""
    remote = subprocess.run(
        ["ssh", "-i", "/home/hatch/.ssh/id_ed25519",
         "-o", "IdentitiesOnly=yes",
         "-o", "StrictHostKeyChecking=accept-new",
         "-o", "ProxyCommand=none", EC2, f"cat {EC2_LOG} 2>/dev/null || true"],
        capture_output=True, text=True)
    if remote.returncode != 0:
        print(f"sync: ec2 read failed: {remote.stderr.strip()}",
              file=sys.stderr)
        raise SystemExit(1)
    local_path = default_log(a)
    have = set()
    for ev in al._read_log(local_path):
        have.add(json.dumps(ev, sort_keys=True))
    added = 0
    for line in remote.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        ev = json.loads(line)
        if json.dumps(ev, sort_keys=True) in have:
            continue
        al._append(local_path, ev)
        added += 1
    print(f"sync: {added} new event(s) merged from ec2 web minter "
          f"into {local_path}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--log", help="grants log path (default: operator "
                    "repo grants/grants.log)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("mint", help="mint a token (interactive if "
                       "flags absent)")
    m.add_argument("--agent")
    m.add_argument("--scope", help=f"comma-separated: {SCOPE_HELP}")
    m.add_argument("--ttl", help="30m / 24h / 7d (default 24h)")
    m.add_argument("--note")
    m.add_argument("--issued-by", default="oz",
                   help="oz (default) or tacitus; oz-private and "
                   "prod/dns scopes refuse tacitus")
    sub.add_parser("list", help="metadata only, never token material")
    c = sub.add_parser("check", help="verify a token from stdin/env")
    c.add_argument("--scope", help="required scope")
    r = sub.add_parser("revoke")
    r.add_argument("--id")
    r.add_argument("--agent")
    r.add_argument("--by", default="oz")
    sub.add_parser("sync", help="merge ec2 web-minter events here")
    a = ap.parse_args()
    try:
        {"mint": cmd_mint, "list": cmd_list, "check": cmd_check,
         "revoke": cmd_revoke, "sync": cmd_sync}[a.cmd](a)
    except ValueError as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
