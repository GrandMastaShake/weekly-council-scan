"""Tests for build_gemini_sources.py. Every test builds a small made-up repo."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_gemini_sources as b  # noqa: E402


def node(stream, date, links, extra=""):
    lines = [
        "---",
        "id: gemini/%s/%s" % (stream, date),
        "stream: %s" % stream,
        "runner: gemini-spark",
        "title: Made Up Research - %s" % date,
        "date: %s" % date,
        "drive: https://docs.google.com/document/d/ABCDEFGHIJKLMNOPQRSTUVWXYZ012345",
        "brief: v1",
        "status: summarized",
    ]
    if extra:
        lines.append(extra)
    lines.append("links:")
    lines += ["- " + l for l in links]
    lines += ["---", "## Summary", "Made up.", ""]
    return "\n".join(lines)


class Repo:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "notes" / "topic").mkdir(parents=True)
        (self.root / "notes" / "topic" / "a.md").write_text("x\n")

    def add(self, stream, date, links, extra=""):
        d = self.root / "sources" / "gemini" / stream
        d.mkdir(parents=True, exist_ok=True)
        (d / ("%s.md" % date)).write_text(node(stream, date, links, extra))

    def run(self):
        return b.render_all(self.root / "sources" / "gemini", self.root)

    def close(self):
        self.tmp.cleanup()


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.repo = Repo()

    def tearDown(self):
        self.repo.close()

    def test_repo_path_and_source_links(self):
        self.repo.add("quantum-research", "2026-11-02", ["notes/topic | covers | INFERRED"])
        self.repo.add("quantum-research", "2026-11-03", [
            "notes/topic/a.md | feeds | EXTRACTED",
            "gemini/quantum-research/2026-11-02 | builds-on | EXTRACTED",
        ])
        files, data = self.repo.run()
        graph = json.loads(files["gemini_sources_graph.json"])
        kinds = {(e["source"], e["target"], e["kind"]) for e in graph["edges"]}
        self.assertIn(("gemini/quantum-research/2026-11-03", "repo:notes/topic/a.md", "feeds"), kinds)
        self.assertIn(("gemini/quantum-research/2026-11-03", "gemini/quantum-research/2026-11-02", "builds-on"), kinds)
        self.assertIn(("gemini/quantum-research/2026-11-02", "stream:quantum-research", "in-stream"), kinds)
        self.assertEqual(data["broken"], [])

    def test_glob_skips_readme_and_graph_output(self):
        self.repo.add("quantum-research", "2026-11-02", ["notes/topic | covers | INFERRED"])
        g = self.repo.root / "sources" / "gemini"
        (g / "README.md").write_text("# not a source\n")
        (g / "graph").mkdir()
        (g / "graph" / "GEMINI_SOURCES_REPORT.md").write_text("# old report\n")
        (g / "quantum-research" / "README.md").write_text("# not a source either\n")
        files, data = self.repo.run()
        self.assertEqual(sorted(data["sources"]), ["gemini/quantum-research/2026-11-02"])
        self.assertEqual(data["unplaced"], [])

    def test_broken_link_is_reported(self):
        self.repo.add("feedstock-loops", "2026-11-02", ["notes/nothing-here.md | feeds | INFERRED"])
        files, data = self.repo.run()
        self.assertEqual(len(data["broken"]), 1)
        self.assertIn("notes/nothing-here.md", files["GEMINI_SOURCES_REPORT.md"])

    def test_unplaced_line(self):
        self.repo.add("feedstock-loops", "2026-11-02", [
            "notes/topic covers INFERRED",
            "notes/topic | inspires | INFERRED",
        ], extra="mood: sunny")
        files, data = self.repo.run()
        msgs = [u[2] for u in data["unplaced"]]
        self.assertTrue(any("target | relation | sureness" in m for m in msgs))
        self.assertTrue(any("unknown relation" in m for m in msgs))
        self.assertTrue(any("unknown front matter key" in m for m in msgs))

    def test_outside_source(self):
        self.repo.add("feedstock-loops", "2026-11-02", [
            "https://example.org/paper | covers | INFERRED",
            "../other-repo/file.md | feeds | INFERRED",
        ])
        files, data = self.repo.run()
        self.assertEqual(len(data["outside"]), 2)
        self.assertIn("Outside sources", files["GEMINI_SOURCES_REPORT.md"])

    def test_missing_weekday_and_name_disagreement(self):
        self.repo.add("quantum-research", "2026-11-02", ["notes/topic | covers | INFERRED"])
        self.repo.add("quantum-research", "2026-11-04", ["notes/topic | covers | INFERRED"])
        d = self.repo.root / "sources" / "gemini" / "quantum-research"
        (d / "2026-11-06.md").write_text(node("quantum-research", "2026-11-05", ["notes/topic | covers | INFERRED"]))
        files, data = self.repo.run()
        gaps = b.missing_days(data["sources"])
        self.assertIn(("quantum-research", "2026-11-03"), gaps)
        self.assertNotIn(("quantum-research", "2026-11-01"), gaps)  # before the first doc
        self.assertTrue(any("path says" in d[1] for d in data["disagreements"]))

    def test_outputs_are_ascii_and_stable(self):
        self.repo.add("ember-873-research", "2026-11-02", ["notes/topic | covers | EXTRACTED"])
        files1, _ = self.repo.run()
        files2, _ = self.repo.run()
        self.assertEqual(files1, files2)
        for name, text in files1.items():
            text.encode("ascii")
            self.assertNotIn("\r", text, name)

    def test_non_ascii_source_is_flagged(self):
        d = self.repo.root / "sources" / "gemini" / "feedstock-loops"
        d.mkdir(parents=True)
        (d / "2026-11-02.md").write_text(
            node("feedstock-loops", "2026-11-02", ["notes/topic | covers | INFERRED"]) + "dash — here\n",
            encoding="utf-8")
        files, data = self.repo.run()
        self.assertTrue(any("non-ASCII" in u[2] for u in data["unplaced"]))

    def test_check_flag(self):
        self.repo.add("feedstock-loops", "2026-11-02", ["notes/topic | covers | INFERRED"])
        root = str(self.repo.root / "sources" / "gemini")
        argv = ["--root", root, "--repo-root", str(self.repo.root)]
        self.assertEqual(b.main(argv + ["--check"]), 1)
        self.assertEqual(b.main(argv), 0)
        self.assertEqual(b.main(argv + ["--check", "--strict"]), 0)
        self.repo.add("feedstock-loops", "2026-11-03", ["notes/gone.md | covers | INFERRED"])
        self.assertEqual(b.main(argv + ["--check"]), 1)
        b.main(argv)
        self.assertEqual(b.main(argv + ["--check"]), 0)
        self.assertEqual(b.main(argv + ["--check", "--strict"]), 1)


if __name__ == "__main__":
    unittest.main()
