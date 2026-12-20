#!/usr/bin/env python3
"""tiered memory export classifier (spec 5.4, 13.4, 14).

reads ~/MEMORY.md + ~/AGENTS.md bullets, classifies each into
public / operator / oz-private with rules, ambiguous -> more private.
outputs:
  exports/memory-public.md          (public repo, committed)
  <operator-repo>/exports/memory-operator.md
  <operator-repo>/exports/review-queue.md      (ambiguous, titles+reasons)
  <operator-repo>/exports/classifier-report.json
  ~/workspace/agent-onboarding-private/memory-oz-private.md  (local only)

denylist gate: people names (from ~/memory/people/INDEX.md) +
recovery/health terms must not appear in public or operator exports.
any entry hitting the denylist is forced oz-private by construction;
the gate re-scans the written files and fails loudly if anything slips.

when unsure, withhold. over-withholding is annoying and visible;
leaking down-tier is the unforgivable direction.
"""
import argparse
import collections
import datetime
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOME = pathlib.Path.home()

# --- denylist -------------------------------------------------------------
HEALTH_TERMS = [
    "sponsor", "craving", "cravings", "sobriety", "sober since", "relapse",
    "recovery meeting", "alumni meeting", "iop", "counselor", "therapist",
    "medication", "diagnosis", "clinic", "hospital", "narcan", "meth",
    "using years", "step 4", "step work", "inventory prayer", "pems",
    "cads", "anxiety score", "depression score", "daughter", "mother",
    "roommate", "jail", "prison", "probation", "snap benefits", "medicaid",
    "health insurance", "doctor appointment", "residential treatment",
    "therapeutic", "meditations", "private file", "letter to", "letters to",
    "weekly letter", "sober", "abstinence", "detox",
]
# words too generic to denylist as people names
GENERIC = {"sky", "joe", "dj", "nik", "ej", "steve", "thomas", "jordan",
           "derrick", "megan", "hannah", "tracy", "pamela", "emily",
           "gerald", "matthew", "samuel", "breyana", "trisha", "arza",
           "dan", "lisa", "donna", "sabrina", "kayos"}


def people_denylist(index_path):
    """full names + distinctive tokens from the people index."""
    if not index_path.exists():
        return []
    names = re.findall(r"^- \*\*([^*]+)\*\*", index_path.read_text(), re.M)
    terms = set()
    for raw in names:
        clean = re.sub(r'\(.*?\)', '', raw).strip().strip('"')
        if len(clean) >= 5 and ' ' in clean:
            terms.add(clean.lower())
        for tok in re.findall(r"[A-Za-z][a-z]{3,}", clean):
            if tok.lower() not in GENERIC and len(tok) >= 6:
                terms.add(tok.lower())
    return sorted(terms)


# --- classification rules ---------------------------------------------------
PRIVATE_SIGNALS = HEALTH_TERMS + [
    "oz's daughter", "oz's mother", "oz's sponsor", "oz's counselor",
    "oz's roommate", "oz's mentor", "personal goal", "in jail",
    "messenger contact", "facebook contact", "phone number",
    "home address", "date of birth", "bank account", "password is",
]
OPERATOR_SIGNALS = [
    "deploy", "driver", "registry", "vercel", "preview", "prod flip",
    "switch", "ssh", "cloudzy", "ec2", "box ", "caddy", "systemd",
    "cron", "token-verified", "ingest", "ssr", "porkbun", "dns",
    "repo", "commit", "push", "branch", "api.casuconsulto",
    "casuconsulto.click", "spec", "manifest", "subagent", "browser task",
    "connector", "muse ", "vm ", "workspace/", "~/", "localhost",
    "127.0.0.1", "endpoint", "bearer", "webhook", "daemon", "bouncer",
]
PUBLIC_SIGNALS = [
    "casuconsulto.click", "github.com/ozmos343", "github.com/casuconsulto", "open source",
    "public repo", "blog", "essay", "journal", "music", "album",
    "track", "song", "lyrics", "suno", "soundcloud", "spotify",
    "gigglebitch", "trackist", "etymography", "wordspace", "hub",
    "docs.casuconsulto", "wiki.casuconsulto", "tunes.casuconsulto",
]
# first-person / personal-life markers push private
PERSONAL_SIGNALS = [
    "oz felt", "oz feels", "oz said he", "oz wants to", "oz decided to stay",
    "oz is happy", "oz is tired", "oz slept", "oz woke", "oz ate",
    "oz's health", "oz's body", "oz's family", "oz's friend",
    "his daughter", "his mother", "his sponsor", "his counselor",
]


def parse_entries(path):
    """top-level '- ' bullets with indented continuations, under headings."""
    entries, cur, heading = [], None, ""
    for line in path.read_text().splitlines():
        if line.startswith("##"):
            heading = line.lstrip("# ").strip()
        elif line.startswith("- "):
            if cur:
                entries.append(cur)
            cur = {"source": path.name, "heading": heading, "lines": [line]}
        elif cur and (line.startswith("  ") or line.startswith("\t")):
            cur["lines"].append(line)
        elif cur and line.strip() == "":
            entries.append(cur)
            cur = None
    if cur:
        entries.append(cur)
    for e in entries:
        e["text"] = "\n".join(e["lines"]).strip()
        m = re.match(r"- \*\*([^*]+)\*\*", e["text"])
        e["title"] = (m.group(1).strip() if m else e["text"][2:80]).rstrip(":")
    return entries


def people_first_names(index_path):
    if not index_path.exists():
        return set()
    names = re.findall(r"^- \*\*([^*]+)\*\*", index_path.read_text(), re.M)
    out = set()
    for raw in names:
        clean = re.sub(r"\(.*?\)", "", raw).strip().strip('"')
        first = clean.split()[0].strip('",') if clean.split() else ""
        if len(first) >= 3 and first.lower() not in {"the", "oz's"}:
            out.add(first.lower())
    return out


def _hits(terms, low):
    out = []
    for t in terms:
        pre = r"(?<![a-z])" if t[0].isalnum() else ""
        post = r"(?![a-z])" if t[-1].isalnum() else ""
        if re.search(pre + re.escape(t) + post, low):
            out.append(t)
    return out


EMAIL_RE = re.compile(r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}")
ID_RE = re.compile(r"\b[A-Za-z0-9_-]{25,}\b")


def classify(entry, denylist, first_names=frozenset()):
    """return (tier, reasons, ambiguous)."""
    low = entry["text"].lower()
    title_low = entry["title"].lower()
    named = [n for n in first_names
             if re.search(r"\b" + re.escape(n) + r"\b", title_low)]
    if named and entry["source"] == "MEMORY.md":
        return "oz-private", [f"person-in-title:{named[0]}"], False
    if EMAIL_RE.search(low):
        return "oz-private", ["email-address"], False
    long_ids = [i for i in ID_RE.findall(entry["text"])
                if len(i) >= 30 and not all(ch in "0123456789abcdef-" for ch in i.lower())]
    if long_ids:
        return "oz-private", ["long-id"], True
    body_named = [n for n in first_names
                  if re.search(r"\b" + re.escape(n) + r"\b", low)]
    if body_named and entry["source"] == "MEMORY.md":
        # a named person anywhere: never public; operator only if the
        # entry is clearly system work, else private. default private.
        return "oz-private", [f"person-in-body:{body_named[0]}"], True
    reasons = []
    deny_hits = _hits(denylist, low)
    priv = _hits(PRIVATE_SIGNALS, low)
    pers = _hits(PERSONAL_SIGNALS, low)
    oper = _hits(OPERATOR_SIGNALS, low)
    publ = _hits(PUBLIC_SIGNALS, low)
    if deny_hits:
        return "oz-private", [f"denylist:{deny_hits[0]}"], False
    if priv:
        return "oz-private", [f"private-signal:{priv[0]}"], False
    if pers:
        return "oz-private", [f"personal-signal:{pers[0]}"], False
    # AGENTS.md is operating rules: operator by default, never public
    # without review (it names internal machinery and oz's rules).
    if entry["source"] == "AGENTS.md":
        if oper:
            return "operator", [f"agents-md+operator:{oper[0]}"], False
        return "operator", ["agents-md-default"], True
    if oper and not publ:
        return "operator", [f"operator:{oper[0]}"], False
    if oper and publ:
        # system work that is also public-facing: operator is the safe
        # side; public promotion is a review act, not a rule.
        return "operator", [f"operator+public:{oper[0]}"], True
    if publ and len(publ) >= 2:
        return "public", [f"public:{','.join(publ[:3])}"], True
    if publ:
        return "operator", [f"weak-public:{publ[0]}"], True
    return "oz-private", ["no-signal-default-private"], True


def render_export(title, tier, entries, stamp, note):
    lines = [f"# {title}", "", stamp, note, "",
             f"entries: {len(entries)}", ""]
    for e in entries:
        lines.append(e["text"])
        lines.append("")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--memory", default=str(HOME / "MEMORY.md"))
    ap.add_argument("--agents", default=str(HOME / "AGENTS.md"))
    ap.add_argument("--people-index", default=str(HOME / "memory/people/INDEX.md"))
    ap.add_argument("--operator-repo", default=str(HOME / "workspace/agent-onboarding-operator"))
    ap.add_argument("--private-dir", default=str(HOME / "workspace/agent-onboarding-private"))
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    denylist = people_denylist(pathlib.Path(args.people_index)) + HEALTH_TERMS
    first_names = people_first_names(pathlib.Path(args.people_index))
    entries = []
    for p in (args.memory, args.agents):
        entries += parse_entries(pathlib.Path(p))
    for e in entries:
        e["tier"], e["reasons"], e["ambiguous"] = classify(e, denylist, first_names)
    by_tier = collections.defaultdict(list)
    for e in entries:
        by_tier[e["tier"]].append(e)
    stamp = ("generated " + datetime.datetime.now(datetime.timezone.utc)
             .strftime("%Y-%m-%dT%H:%M:%SZ")
             + " by tools/classify_export.py; ambiguous defaults more private (spec 5.4)")
    stats = {
        "total": len(entries),
        "by_tier": {k: len(v) for k, v in sorted(by_tier.items())},
        "by_source_tier": dict(collections.Counter(
            f"{e['source']}:{e['tier']}" for e in entries)),
        "ambiguous": sum(1 for e in entries if e["ambiguous"]),
        "denylist_terms": len(denylist),
        "generated_at": stamp,
    }
    print(json.dumps(stats, indent=1))
    if args.check:
        return 0

    pub_text = render_export(
        "memory export — public tier", "public", by_tier["public"], stamp,
        "rule-classified public entries from MEMORY.md/AGENTS.md. "
        "classification is conservative; absence here is not absence of knowledge.")
    oper_text = render_export(
        "memory export — operator tier", "operator", by_tier["operator"], stamp,
        "operator-tier entries. private repo only; no oz-private content by construction + denylist gate.")
    priv_text = render_export(
        "memory export — oz-private tier (local only)", "oz-private",
        by_tier["oz-private"], stamp,
        "never publish, never bundle into operator packs. explicit oz grant only.")

    # denylist gate on the exact bytes that would ship
    for label, text in (("public", pub_text), ("operator", oper_text)):
        low = text.lower()
        hits = _hits(denylist, low)
        if hits:
            print(f"DENYLIST GATE FAILED ({label}): {hits[:10]}", file=sys.stderr)
            return 1
    secret_re = re.compile(r"(ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|-----BEGIN)")
    for label, text in (("public", pub_text), ("operator", oper_text)):
        if secret_re.search(text):
            print(f"SECRET GATE FAILED ({label})", file=sys.stderr)
            return 1

    (ROOT / "exports").mkdir(exist_ok=True)
    (ROOT / "exports" / "memory-public.md").write_text(pub_text)
    op = pathlib.Path(args.operator_repo) / "exports"
    op.mkdir(parents=True, exist_ok=True)
    (op / "memory-operator.md").write_text(oper_text)
    review = [e for e in entries if e["ambiguous"]]
    rq = ["# classifier review queue", "", stamp,
          "ambiguous entries defaulted to the more private tier. promotion",
          "to a lower tier requires oz's explicit say-so (spec 10.6).",
          "titles + reasons only; bodies live in their tier exports.", ""]
    for e in review:
        rq.append(f"- [{e['tier']}] {e['source']}: {e['title']} — {'; '.join(e['reasons'])}")
    (op / "review-queue.md").write_text("\n".join(rq) + "\n")
    sample = [{"title": e["title"], "source": e["source"], "tier": e["tier"],
               "reasons": e["reasons"], "ambiguous": e["ambiguous"]}
              for e in entries[:0]]  # filled below, operator-only
    # stratified sample: first 5 per tier
    for tier in ("public", "operator", "oz-private"):
        for e in by_tier[tier][:5]:
            sample.append({"title": e["title"], "source": e["source"],
                           "tier": tier, "reasons": e["reasons"],
                           "ambiguous": e["ambiguous"]})
    stats["sample_decisions"] = sample
    stats["export_hashes"] = {
        "public": hashlib.sha256(pub_text.encode()).hexdigest()[:16],
        "operator": hashlib.sha256(oper_text.encode()).hexdigest()[:16],
    }
    (op / "classifier-report.json").write_text(json.dumps(stats, indent=1) + "\n")
    priv_dir = pathlib.Path(args.private_dir)
    priv_dir.mkdir(parents=True, exist_ok=True)
    pf = priv_dir / "memory-oz-private.md"
    pf.write_text(priv_text)
    pf.chmod(0o600)
    print("exports written; denylist + secret gates passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
