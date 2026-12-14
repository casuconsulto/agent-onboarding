#!/usr/bin/env python3
"""proposal inbox core (spec 8): parse, validate, index, promote, reconcile.

append-only rules enforced here:
- a proposal file, once filed, is never edited or overwritten;
- status is forced to `proposed` at filing; self-accepted is refused;
- promotion/rejection/unresolved are append-only log events with
  attribution (proposals/promotions.log, one json object per line);
  current status is derived from the log, never stored in the file;
- conflicts are declared in frontmatter (`conflicts: [ids]`), both
  sides stay visible; no last-writer-wins;
- denylist (people + recovery/health terms, shared with the export
  classifier) and secret patterns are refused at the door for both
  public and operator inboxes. oz-private content has no inbox here.
"""
import datetime
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from classify_export import HEALTH_TERMS, _hits, people_denylist  # noqa: E402

KINDS = {"system", "project", "decision", "lesson", "procedure", "state", "handoff"}
TIERS = {"public", "operator"}
ASSERTED_RE = re.compile(r"^(oz|tacitus|agent:[a-z0-9][a-z0-9_-]*|human:[a-z0-9][a-z0-9_-]*)$")
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,80}$")
SECRET_RES = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\bbearer\s+[A-Za-z0-9._-]{20,}", re.I),
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),  # email
]
HANDOFF_REQUIRED = ("objective", "state", "next actions")


def parse_proposal(text):
    """frontmatter (simple yaml subset) + body. raises ValueError."""
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter")
    end = text.find("\n---", 4)
    if end < 0:
        raise ValueError("unterminated frontmatter")
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"bad frontmatter line: {line!r}")
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if v.startswith("[") and v.endswith("]"):
            meta[k] = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
        elif v in ("null", "~", ""):
            meta[k] = None
        else:
            meta[k] = v.strip("'\"")
    return meta, text[end + 4:].lstrip("\n")


def denylist():
    idx = pathlib.Path("~/memory/people/INDEX.md").expanduser()
    return people_denylist(idx) + HEALTH_TERMS


def validate(text, inbox_tier, deny=None):
    """return (meta, body, errors). errors empty = fileable."""
    errors = []
    try:
        meta, body = parse_proposal(text)
    except ValueError as exc:
        return {}, "", [str(exc)]
    if inbox_tier not in TIERS:
        errors.append(f"unknown inbox tier {inbox_tier!r}")
    pid = meta.get("id", "")
    if not ID_RE.match(pid or ""):
        errors.append("id must be a stable slug [a-z0-9-]")
    if meta.get("kind") not in KINDS:
        errors.append(f"kind must be one of {sorted(KINDS)}")
    if meta.get("tier") != inbox_tier:
        errors.append(
            f"tier {meta.get('tier')!r} does not match {inbox_tier} inbox; "
            "oz-private content has no inbox in this system")
    if meta.get("status") != "proposed":
        errors.append("status is forced to 'proposed' at filing; "
                      "self-accepted proposals are refused")
    if not ASSERTED_RE.match(meta.get("asserted_by") or ""):
        errors.append("asserted_by must be oz | tacitus | agent:<name> | human:<name>")
    if meta.get("reviewed_by") not in (None,):
        errors.append("reviewed_by must be null at filing; review is the promotion act")
    created = meta.get("created") or ""
    try:
        datetime.date.fromisoformat(created)
    except ValueError:
        errors.append("created must be an iso date")
    if not meta.get("sources"):
        errors.append("sources required (urls, repo@commit, dates) — provenance is not optional")
    if len(body.strip()) < 40:
        errors.append("body too thin: state the claim, reasoning, evidence")
    if meta.get("kind") == "handoff":
        low = body.lower()
        for req in HANDOFF_REQUIRED:
            if req not in low:
                errors.append(f"handoff body missing '{req}' section (spec 7)")
    deny = denylist() if deny is None else deny
    hits = _hits(deny, text.lower())
    if hits:
        errors.append(f"denylist hit(s) {hits[:5]}: people/recovery/health "
                      "material is oz-private and refused at this door")
    for rx in SECRET_RES:
        if rx.search(text):
            errors.append(f"secret-shaped content refused ({rx.pattern[:30]}...)")
            break
    return meta, body, errors


def inbox_dir(repo, tier):
    return pathlib.Path(repo) / "proposals"


def load_inbox(repo):
    """all proposals + derived status from promotions.log."""
    d = inbox_dir(repo, None)
    proposals = []
    if d.exists():
        for p in sorted(d.glob("*.md")):
            if p.name == "README.md":
                continue
            try:
                meta, body = parse_proposal(p.read_text())
            except ValueError:
                continue
            meta["_file"] = p.name
            meta["_body"] = body
            proposals.append(meta)
    events = load_log(repo)
    latest = {}
    for ev in events:
        latest[ev["id"]] = ev
    by_id = {p["id"]: p for p in proposals}
    for p in proposals:
        ev = latest.get(p["id"])
        p["_status"] = ev["action"] if ev else "proposed"
        p["_event"] = ev
        p["_conflicts_with"] = [c for c in (p.get("conflicts") or []) if c in by_id]
    # symmetric conflict links
    for p in proposals:
        for c in p["_conflicts_with"]:
            if p["id"] not in by_id[c]["_conflicts_with"]:
                by_id[c]["_conflicts_with"].append(p["id"])
    return proposals, events


def load_log(repo):
    log = inbox_dir(repo, None) / "promotions.log"
    if not log.exists():
        return []
    return [json.loads(l) for l in log.read_text().splitlines() if l.strip()]


def file_proposal(repo, tier, text, deny=None):
    """validate + append to inbox. returns path. raises ValueError."""
    meta, _body, errors = validate(text, tier, deny=deny)
    if errors:
        raise ValueError("; ".join(errors))
    d = inbox_dir(repo, tier)
    d.mkdir(parents=True, exist_ok=True)
    existing, _ = load_inbox(repo)
    if any(p["id"] == meta["id"] for p in existing):
        raise ValueError(f"proposal id {meta['id']!r} already filed; "
                         "supersede with a new id, never overwrite")
    dest = d / f"{meta['created']}-{meta['id']}.md"
    if dest.exists():
        raise ValueError(f"{dest.name} exists; append-only, refusing overwrite")
    dest.write_text(text if text.endswith("\n") else text + "\n")
    return dest


def act(repo, pid, action, by, reason, at=None):
    """promote | reject | unresolved. appends log event; on promote,
    writes canon knowledge entry. proposal file untouched."""
    if action not in ("promoted", "rejected", "unresolved"):
        raise ValueError("action must be promoted|rejected|unresolved")
    if by not in ("oz", "tacitus"):
        raise ValueError("promotion is oz's or tacitus's act, attributed")
    if action == "rejected" and not reason:
        raise ValueError("rejection requires a reason")
    proposals, _ = load_inbox(repo)
    match = [p for p in proposals if p["id"] == pid]
    if not match:
        raise ValueError(f"no proposal {pid!r} in inbox")
    p = match[0]
    if p["_status"] in ("promoted", "rejected"):
        raise ValueError(f"{pid} already {p['_status']}; supersede, don't re-decide")
    at = at or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    canon_path = None
    if action == "promoted":
        kind_dir = {"system": "system", "project": "projects", "lesson": "lessons",
                    "decision": "decisions", "procedure": "procedures",
                    "state": "state", "handoff": "handoffs"}[p["kind"]]
        dest_dir = pathlib.Path(repo) / "knowledge" / kind_dir
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / f"{pid}.md"
        if dest.exists():
            raise ValueError(f"canon entry {dest} exists; refusing overwrite")
        fm = ["---", f"id: {pid}", f"kind: {p['kind']}", f"tier: {p['tier']}",
              "status: accepted", f"asserted_by: {p['asserted_by']}",
              f"reviewed_by: {by}", f"created: {p['created']}",
              f"updated: {at[:10]}",
              f"sources: [{', '.join(p.get('sources') or [])}]",
              f"supersedes: [{', '.join(p.get('supersedes') or [])}]",
              f"promoted_from: proposals/{p['_file']}", "---", ""]
        dest.write_text("\n".join(fm) + p["_body"])
        canon_path = str(dest.relative_to(pathlib.Path(repo)))
    ev = {"id": pid, "action": action, "by": by, "reason": reason or "",
          "at": at, "canon": canon_path}
    log = inbox_dir(repo, None) / "promotions.log"
    with log.open("a") as fh:
        fh.write(json.dumps(ev) + "\n")
    return ev


def render_index(repo, generated_at):
    proposals, events = load_inbox(repo)
    entries = []
    for p in proposals:
        entries.append({
            "id": p["id"], "kind": p["kind"], "tier": p["tier"],
            "status": p["_status"], "asserted_by": p["asserted_by"],
            "created": p["created"], "file": f"proposals/{p['_file']}",
            "conflicts_with": p["_conflicts_with"],
            "event": p["_event"],
        })
    index = {"generated_at": generated_at,
             "note": "proposed is not canon; status derived from promotions.log",
             "proposals": entries, "events": events}
    lines = ["proposal inbox index", f"generated {generated_at}",
             "proposed is not canon; promotion is a separate attributed act.", ""]
    for e in entries:
        lines.append(f"- [{e['status']}] {e['id']} ({e['kind']}/{e['tier']}, "
                     f"by {e['asserted_by']}, {e['created']}) {e['file']}"
                     + (f" conflicts: {', '.join(e['conflicts_with'])}"
                        if e["conflicts_with"] else ""))
    if not entries:
        lines.append("(inbox empty)")
    return index, "\n".join(lines) + "\n"


def reconcile(repo, since):
    """outage report: proposals created >= since (iso date/datetime)."""
    proposals, events = load_inbox(repo)
    since_date = since[:10]
    sel = [p for p in proposals if (p.get("created") or "") >= since_date]
    lines = [f"# reconciliation — proposals since {since}", ""]
    if not sel:
        lines.append("nothing filed in this window.")
    for p in sel:
        ev = p["_event"]
        lines.append(f"## {p['id']} — {p['_status']}")
        lines.append(f"asserted_by: {p['asserted_by']} · kind: {p['kind']} · "
                     f"tier: {p['tier']} · created: {p['created']}")
        if p["_conflicts_with"]:
            lines.append(f"conflicts with: {', '.join(p['_conflicts_with'])} "
                         "(both visible until adjudicated)")
        if ev:
            lines.append(f"{ev['action']} by {ev['by']} at {ev['at']}"
                         + (f": {ev['reason']}" if ev.get("reason") else "")
                         + (f" -> {ev['canon']}" if ev.get("canon") else ""))
        else:
            lines.append("pending review — no promotion event yet.")
        lines.append("")
    counts = {}
    for p in sel:
        counts[p["_status"]] = counts.get(p["_status"], 0) + 1
    lines.append("summary: " + (", ".join(f"{k}={v}" for k, v in sorted(counts.items()))
                                 or "empty"))
    return "\n".join(lines) + "\n"
