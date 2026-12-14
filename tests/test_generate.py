#!/usr/bin/env python3
import json
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import generate  # noqa: E402

# secret shapes are SECRET_RE's job; bare key-prefix substrings
# false-positive on words like task-write (phase 4)
DENYLIST = ["sponsor", "cravings", "sabrina", "medication", "iop ",
            "recovery meeting", "-----begin"]
SECRET_RE = re.compile(
    r"(ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|-----BEGIN"
    r"|\bbearer\s+[A-Za-z0-9._-]{20,})", re.I)


class GenerateTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = generate.load(ROOT / "manifest.json")
        cls.state = generate.load(ROOT / "content" / "public-state.json")
        cls.projects = generate.load(ROOT / "content" / "projects.json")["projects"]
        knowledge = [(str(p.relative_to(ROOT / "knowledge")), p.read_text())
                     for p in sorted((ROOT / "knowledge").rglob("*.md"))]
        exp = ROOT / "exports" / "memory-public.md"
        cls.files = generate.render(
            cls.manifest, cls.state, ["blog", "rng"], "2026-12-14T00:00:00Z",
            {"blog": {"canonical_host": "blog.casuconsulto.click",
                      "preview_host": "blog.preview.casuconsulto.click"}},
            cls.projects, knowledge,
            exp.read_text() if exp.exists() else "",
            "| 2026-12-14 | x | [specs/blog/blog-daily-post.md](specs/blog/blog-daily-post.md) | `~/x` |")

    def test_welcome_txt_twin_byte_identical(self):
        self.assertEqual(self.files["WELCOME.txt"],
                         self.files["WELCOME.md"])
        self.assertIn("WELCOME.txt", self.files["WELCOME.md"])

    def test_welcome_token_budget(self):
        self.assertLessEqual(generate.token_estimate(self.files["WELCOME.md"]), 4000)

    def test_non_public_entries_reduced(self):
        pub = json.loads(self.files["map.json"])
        for e in pub["entries"]:
            if e["tier"] != "public":
                self.assertEqual(set(e), {"id", "name", "kind", "tier", "reachability"}, e)

    def test_no_denylist_or_secrets(self):
        for rel, text in self.files.items():
            low = text.lower()
            for term in DENYLIST:
                self.assertNotIn(term, low, f"{term!r} in {rel}")
            self.assertIsNone(SECRET_RE.search(text), rel)

    def test_links_well_formed(self):
        for rel, text in self.files.items():
            for url in re.findall(r"https://[^\s)\"'<>]+", text):
                self.assertRegex(url, r"^https://[a-z0-9.-]+\.[a-z]{2,}(/\S*)?$", url)

    def test_stamp_and_unknown_present(self):
        self.assertIn("generated ", self.files["state/current.md"])
        self.assertIn("unknown / not checked", self.files["state/current.md"])
        self.assertIn("what you cannot reach", self.files["WELCOME.md"])

    def test_no_external_fonts(self):
        self.assertNotIn("fonts.googleapis", self.files["index.html"])
        self.assertNotIn("http://", self.files["index.html"])



class Phase2Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        GenerateTest.setUpClass()
        cls.files = GenerateTest.files

    def test_packs_exist_with_token_estimates(self):
        for size in ("small", "medium", "large"):
            text = self.files[f"packs/{size}.md"]
            self.assertIn("token estimate ~", text[:200], size)
        self.assertLess(len(self.files["packs/small.md"]),
                        len(self.files["packs/medium.md"]))
        self.assertLess(len(self.files["packs/medium.md"]),
                        len(self.files["packs/large.md"]))

    def test_search_index_public_urls_only(self):
        idx = json.loads(self.files["search-index.json"])
        self.assertGreater(len(idx["entries"]), 30)
        for e in idx["entries"]:
            if e["tier"] != "public":
                self.assertIsNone(e["url"], e)

    def test_project_pages(self):
        pages = [k for k in self.files if k.startswith("projects/")]
        self.assertEqual(len(pages), 10)
        for rel in pages:
            self.assertIn("kind: project", self.files[rel])
            self.assertIn("verify live:", self.files[rel])

    def test_knowledge_frontmatter(self):
        pages = [k for k in self.files if k.startswith("knowledge/")]
        self.assertGreaterEqual(len(pages), 6)
        for rel in pages:
            meta = generate.parse_frontmatter(self.files[rel])
            for k in ("id", "kind", "tier", "status", "asserted_by",
                      "created", "updated", "sources"):
                self.assertIn(k, meta, f"{rel} missing {k}")
            self.assertEqual(meta["tier"], "public", rel)

    def test_welcome_points_at_phase2(self):
        w = self.files["WELCOME.md"]
        for needle in ("search-index.json", "packs/large.md",
                       "knowledge/system/", "projects/<slug>.md",
                       "exports/memory-public.md"):
            self.assertIn(needle, w)


if __name__ == "__main__":
    unittest.main()
