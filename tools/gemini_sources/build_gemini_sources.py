#!/usr/bin/env python3
"""Build a graph of the Gemini research docs this repo has filed as source nodes.

No AI, no network, no third-party packages. Python 3.8+ standard library only.
Runs the same on Windows, macOS and Linux.

What it reads (under sources/gemini by default):
  One Markdown file per Gemini doc, at sources/gemini/<stream>/<file>.md, with
  front matter like this (format v1, see sources/gemini/README.md):

    ---
    id: gemini/<stream>/<YYYY-MM-DD>
    stream: <stream>
    runner: gemini-spark
    title: <Drive doc title>
    date: <YYYY-MM-DD>
    drive: https://docs.google.com/document/d/<FILE_ID>
    brief: <brief version or unknown>
    status: summarized
    links:
    - <repo path or gemini/... id> | <relation> | <EXTRACTED|INFERRED|AMBIGUOUS>
    ---

What it writes (to sources/gemini/graph by default, all plain ASCII):
  gemini_sources_graph.json   node-link JSON (nodes + edges)
  gemini_sources_edges.csv    one row per edge, with kind, sureness and found-by
  GEMINI_SOURCES_REPORT.md    counts, a small map, the stream table and lint

Source files are never modified. The Drive docs themselves are never read.

Usage (from the repo root):
  python tools/gemini_sources/build_gemini_sources.py
  python tools/gemini_sources/build_gemini_sources.py --check            # exit 1 if outputs are stale
  python tools/gemini_sources/build_gemini_sources.py --check --strict   # also exit 1 on broken links
"""

import argparse
import csv
import datetime
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

FORMAT_VERSION = "1"

REQUIRED_KEYS = ["id", "stream", "runner", "title", "date", "drive", "brief", "status"]
KNOWN_KEYS = set(REQUIRED_KEYS) | {"links"}

# Every relation a links line may use, and what it means.
RELATIONS = {
    "covers": "the doc is about the topic held in that repo path",
    "copy-of": "the repo already holds a raw copy of this doc",
    "feeds": "the doc's findings went into (or should go into) that file",
    "builds-on": "the doc continues an earlier Gemini doc",
    "synthesizes": "a weekly synthesis doc over that day's doc",
    "red-teams": "a red-team doc attacking that day's doc",
}
SURENESS = ("EXTRACTED", "INFERRED", "AMBIGUOUS")
STATUSES = ("summarized", "empty-doc")
RUNNERS = ("gemini-spark", "gemini-deep-research")

# How often each scheduled stream lands a doc, for the "missing days" lint.
# Comes from the Spark job registry in GrandMastaShake/roundhouse (registry/jobs.yaml).
# Streams not listed here (one-off reports) are not checked for gaps.
CADENCE = {
    "feedstock-loops": "weekdays",
    "quantum-research": "weekdays",
    "ember-873-research": "daily",
    "pre-bell": "weekdays",
    "post-bell": "weekdays",
    "wild-whimsy": "daily",
}

DRIVE_RE = re.compile(r"^https://docs\.google\.com/document/d/[A-Za-z0-9_-]{20,}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SOURCE_ID_RE = re.compile(r"^gemini/[a-z0-9-]+/[A-Za-z0-9._-]+$")


def to_posix(path):
    return str(PurePosixPath(*Path(path).parts))


def parse_source(text):
    """Split one source file into (fields, links, problems).

    fields: dict of front matter keys. links: list of (line_no, raw line).
    problems: list of (line_no, message, line) the script could not place.
    """
    lines = text.splitlines()
    problems = []
    if not lines or lines[0].strip() != "---":
        return {}, [], [(1, "file does not start with front matter (---)", lines[0] if lines else "")]
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, [], [(1, "front matter is never closed (---)", lines[0])]
    fields = {}
    links = []
    in_links = False
    for i in range(1, end):
        line = lines[i]
        no = i + 1
        if not line.strip():
            continue
        if in_links and line.lstrip().startswith("- "):
            links.append((no, line.lstrip()[2:].strip()))
            continue
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if not m:
            problems.append((no, "front matter line not understood", line))
            continue
        key, value = m.group(1), m.group(2).strip()
        if key not in KNOWN_KEYS:
            problems.append((no, "unknown front matter key", line))
            continue
        if key == "links":
            in_links = True
            if value:
                problems.append((no, "links must be a list on the lines below", line))
            continue
        in_links = False
        fields[key] = value
    return fields, links, problems


def target_kind(target):
    if SOURCE_ID_RE.match(target):
        return "source"
    if "://" in target or target.startswith("/") or target.startswith("..") or re.match(r"^[A-Za-z]:", target):
        return "outside"
    return "repo-path"


def collect(root, repo_root):
    """Read every source file under root. Returns a dict of everything found."""
    root = Path(root)
    repo_root = Path(repo_root)
    sources = {}
    edges = []
    unplaced = []
    disagreements = []
    outside = []
    duplicates = []
    files = sorted(p for p in root.rglob("*.md") if p.name.lower() != "readme.md")
    for path in files:
        rel = to_posix(path.relative_to(root))
        parts = rel.split("/")
        # Generated outputs and stray files at the top level are not sources.
        if len(parts) != 2 or parts[0] == "graph":
            continue
        stream_dir, file_name = parts
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            unplaced.append((rel, 0, "file is not UTF-8", ""))
            continue
        try:
            text.encode("ascii")
        except UnicodeEncodeError:
            unplaced.append((rel, 0, "file has non-ASCII characters (keep sources plain ASCII)", ""))
        fields, links, problems = parse_source(text)
        for no, msg, line in problems:
            unplaced.append((rel, no, msg, line))
        missing = [k for k in REQUIRED_KEYS if not fields.get(k)]
        if missing:
            unplaced.append((rel, 1, "missing front matter: " + ", ".join(missing), ""))
            if not fields.get("id"):
                continue
        sid = fields["id"]
        expected_id = "gemini/%s/%s" % (stream_dir, file_name[:-3])
        if sid != expected_id:
            disagreements.append((rel, "id is %s but the path says %s" % (sid, expected_id)))
        if fields.get("stream") and fields["stream"] != stream_dir:
            disagreements.append((rel, "stream is %s but the folder is %s" % (fields["stream"], stream_dir)))
        date = fields.get("date", "")
        if date and not DATE_RE.match(date):
            disagreements.append((rel, "date %s is not YYYY-MM-DD" % date))
        elif date and not file_name.startswith(date):
            disagreements.append((rel, "date %s does not match the file name" % date))
        if fields.get("title") and date and re.search(r"\d{4}-\d{2}-\d{2}", fields["title"]):
            tdate = re.search(r"\d{4}-\d{2}-\d{2}", fields["title"]).group(0)
            if tdate != date:
                disagreements.append((rel, "title says %s but date is %s" % (tdate, date)))
        if fields.get("drive") and not DRIVE_RE.match(fields["drive"]):
            disagreements.append((rel, "drive is not a plain Google Doc link: %s" % fields["drive"]))
        if fields.get("runner") and fields["runner"] not in RUNNERS:
            disagreements.append((rel, "unknown runner %s" % fields["runner"]))
        if fields.get("status") and fields["status"] not in STATUSES:
            disagreements.append((rel, "unknown status %s" % fields["status"]))
        if sid in sources:
            duplicates.append((sid, sources[sid]["path"], rel))
            continue
        sources[sid] = {
            "id": sid,
            "path": rel,
            "stream": fields.get("stream", stream_dir),
            "runner": fields.get("runner", ""),
            "title": fields.get("title", ""),
            "date": date,
            "drive": fields.get("drive", ""),
            "brief": fields.get("brief", ""),
            "status": fields.get("status", ""),
            "links": len(links),
        }
        for no, raw in links:
            bits = [b.strip() for b in raw.split("|")]
            if len(bits) != 3 or not all(bits):
                unplaced.append((rel, no, "link line needs: target | relation | sureness", raw))
                continue
            target, relation, sure = bits
            if relation not in RELATIONS:
                unplaced.append((rel, no, "unknown relation %s" % relation, raw))
                continue
            if sure not in SURENESS:
                unplaced.append((rel, no, "unknown sureness %s" % sure, raw))
                continue
            kind = target_kind(target)
            if kind == "outside":
                outside.append((rel, target))
                continue
            edges.append({
                "source": sid,
                "target": target,
                "target_kind": kind,
                "kind": relation,
                "sureness": sure,
                "found_by": "links line %d" % no,
            })
    # Resolve targets.
    broken = []
    resolved = []
    for e in edges:
        if e["target_kind"] == "source":
            ok = e["target"] in sources
        else:
            t = e["target"].rstrip("/")
            e["target"] = t
            ok = (repo_root / t).exists()
        if ok:
            resolved.append(e)
        else:
            broken.append(e)
    return {
        "sources": sources,
        "edges": resolved,
        "broken": broken,
        "unplaced": unplaced,
        "disagreements": disagreements,
        "outside": outside,
        "duplicates": duplicates,
    }


def missing_days(sources):
    """Days a scheduled stream should have a doc but has none, between its first and last doc."""
    by_stream = defaultdict(set)
    for s in sources.values():
        if s["runner"] == "gemini-spark" and DATE_RE.match(s["date"]):
            by_stream[s["stream"]].add(s["date"])
    out = []
    for stream in sorted(by_stream):
        cadence = CADENCE.get(stream)
        if not cadence:
            continue
        days = sorted(by_stream[stream])
        d = datetime.date.fromisoformat(days[0])
        last = datetime.date.fromisoformat(days[-1])
        while d <= last:
            if cadence == "daily" or d.weekday() < 5:
                if d.isoformat() not in by_stream[stream]:
                    out.append((stream, d.isoformat()))
            d += datetime.timedelta(days=1)
    return out


def build(data):
    """Turn collected data into (graph dict, edges rows)."""
    sources = data["sources"]
    nodes = {}
    for s in sources.values():
        nodes[s["id"]] = {
            "id": s["id"], "kind": "source", "stream": s["stream"], "runner": s["runner"],
            "date": s["date"], "title": s["title"], "drive": s["drive"], "brief": s["brief"],
            "status": s["status"], "path": "sources/gemini/" + s["path"],
        }
        stream_id = "stream:" + s["stream"]
        nodes.setdefault(stream_id, {"id": stream_id, "kind": "stream", "stream": s["stream"]})
    edges = []
    for s in sources.values():
        edges.append({
            "source": s["id"], "target": "stream:" + s["stream"], "kind": "in-stream",
            "sureness": "EXTRACTED", "found_by": "front matter stream",
        })
    for e in data["edges"]:
        target = e["target"]
        if e["target_kind"] == "repo-path":
            target = "repo:" + e["target"]
            nodes.setdefault(target, {"id": target, "kind": "repo-path", "path": e["target"]})
        edges.append({
            "source": e["source"], "target": target, "kind": e["kind"],
            "sureness": e["sureness"], "found_by": e["found_by"],
        })
    edges.sort(key=lambda r: (r["source"], r["target"], r["kind"], r["found_by"]))
    graph = {
        "directed": True,
        "multigraph": True,
        "graph": {"name": "gemini_sources", "format_version": FORMAT_VERSION},
        "nodes": [nodes[k] for k in sorted(nodes)],
        "edges": edges,
    }
    return graph, edges


def mermaid_id(text):
    return re.sub(r"[^A-Za-z0-9_]", "_", text)


def top_group(target):
    if target.startswith("repo:"):
        path = target[5:]
        return path.split("/")[0]
    if target.startswith("gemini/"):
        return target.split("/")[1]
    return target


def render_report(data, graph, edges):
    sources = data["sources"]
    gaps = missing_days(sources)
    content_edges = [e for e in edges if e["kind"] != "in-stream"]
    to_repo = [e for e in content_edges if e["target"].startswith("repo:")]
    no_links = sorted(s["id"] for s in sources.values() if s["links"] == 0)
    empty = sorted(s["id"] for s in sources.values() if s["status"] == "empty-doc")
    lint_count = (len(data["broken"]) + len(data["unplaced"]) + len(data["disagreements"])
                  + len(data["outside"]) + len(data["duplicates"]) + len(no_links))
    out = io.StringIO()
    w = out.write
    w("# Gemini sources graph\n\n")
    w("Rendered by `python tools/gemini_sources/build_gemini_sources.py`. Do not edit by hand.\n\n")
    w("**%d Gemini docs in %d streams, %d links (%d into this repo's files), %d missing days, %d lint findings.**\n\n"
      % (len(sources), len({s["stream"] for s in sources.values()}), len(content_edges),
         len(to_repo), len(gaps), lint_count))

    # Map: one box per stream, one box per top-level repo folder, arrows counted.
    w("## Map\n\n")
    pairs = Counter()
    for e in content_edges:
        src_stream = sources[e["source"]]["stream"]
        dst = top_group(e["target"])
        if e["target"].startswith("gemini/") and dst == src_stream:
            continue
        pairs[(src_stream, dst, e["target"].startswith("repo:"))] += 1
    w("```mermaid\nflowchart LR\n")
    boxes = set()
    for (src, dst, is_repo), _ in sorted(pairs.items()):
        boxes.add(("s_" + mermaid_id(src), "Gemini: " + src))
        if is_repo:
            boxes.add(("r_" + mermaid_id(dst), dst))
        else:
            boxes.add(("s_" + mermaid_id(dst), "Gemini: " + dst))
    for streams in sorted({s["stream"] for s in sources.values()}):
        boxes.add(("s_" + mermaid_id(streams), "Gemini: " + streams))
    for bid, label in sorted(boxes):
        w('  %s["%s"]\n' % (bid, label.replace('"', "'")))
    for (src, dst, is_repo), n in sorted(pairs.items()):
        dst_id = ("r_" if is_repo else "s_") + mermaid_id(dst)
        w("  s_%s -->|%d| %s\n" % (mermaid_id(src), n, dst_id))
    w("```\n\n")
    w("Links between docs of the same stream (red teams, syntheses, follow-ups) are left off the map; the stream table counts them.\n\n")

    w("## Streams\n\n")
    w("| Stream | Runner | Docs | First | Last | Links to repo | Links between docs |\n")
    w("|---|---|---|---|---|---|---|\n")
    by_stream = defaultdict(list)
    for s in sources.values():
        by_stream[s["stream"]].append(s)
    for stream in sorted(by_stream):
        rows = by_stream[stream]
        dates = sorted(r["date"] for r in rows if r["date"])
        runners = ", ".join(sorted({r["runner"] for r in rows}))
        ids = {r["id"] for r in rows}
        n_repo = sum(1 for e in to_repo if e["source"] in ids)
        n_docs = sum(1 for e in content_edges if e["source"] in ids and e["target"].startswith("gemini/"))
        w("| %s | %s | %d | %s | %s | %d | %d |\n" % (
            stream, runners, len(rows), dates[0] if dates else "-", dates[-1] if dates else "-", n_repo, n_docs))
    w("\n")

    w("## Most linked files in this repo\n\n")
    hits = Counter(e["target"][5:] for e in to_repo)
    if hits:
        w("| File or folder | Gemini docs |\n|---|---|\n")
        for path, n in sorted(hits.items(), key=lambda kv: (-kv[1], kv[0]))[:15]:
            w("| %s | %d |\n" % (path, n))
    else:
        w("None.\n")
    w("\n")

    sure = Counter(e["sureness"] for e in content_edges)
    w("Sureness of links: %s.\n\n" % ", ".join("%s %d" % (k, sure.get(k, 0)) for k in SURENESS))

    def section(title, about, items):
        w("## %s\n\n%s\n\n" % (title, about))
        if items:
            for item in items:
                w("- %s\n" % item)
        else:
            w("None.\n")
        w("\n")

    section("Missing days",
            "Days a scheduled stream should have landed a doc, between its first and last filed doc, "
            "with no source file here. Either the run did not happen, the doc was empty, or it was never filed.",
            ["%s %s" % g for g in gaps])
    section("Empty docs",
            "Docs that were filed but had no body when read. Re-read and summarize them when they fill in.",
            empty)
    section("Docs that link to nothing",
            "Source files with no links. Add at least one covers or feeds line so the doc is placed in this repo.",
            no_links)
    section("Broken links",
            "Targets that are not a file or folder in this repo and not another source id. "
            "Fix the path in the source file (or the file moved).",
            ["%s -> %s (%s)" % (to_posix(sources[e["source"]]["path"]), e["target"], e["kind"]) for e in data["broken"]])
    section("Numbering or naming disagreements",
            "Front matter that disagrees with the file path, or values in an odd shape.",
            ["%s: %s" % d for d in data["disagreements"]] +
            ["duplicate id %s in %s and %s" % d for d in data["duplicates"]])
    section("Outside sources",
            "Link targets outside this repo (web links, absolute or parent paths). "
            "Provenance links belong in drive:, not in links.",
            ["%s -> %s" % o for o in data["outside"]])
    section("Lines the script could not place",
            "Lines in source files that do not fit the format. Fix the source file, not the script.",
            ["%s line %d: %s%s" % (u[0], u[1], u[2], (": `%s`" % u[3]) if u[3] else "") for u in data["unplaced"]])
    return out.getvalue()


def render_all(root, repo_root):
    data = collect(root, repo_root)
    graph, edges = build(data)
    files = {}
    files["gemini_sources_graph.json"] = json.dumps(graph, indent=2, sort_keys=True, ensure_ascii=True) + "\n"
    buf = io.StringIO()
    wr = csv.writer(buf, lineterminator="\n")
    wr.writerow(["source", "target", "kind", "sureness", "found_by"])
    for e in edges:
        wr.writerow([e["source"], e["target"], e["kind"], e["sureness"], e["found_by"]])
    files["gemini_sources_edges.csv"] = buf.getvalue()
    files["GEMINI_SOURCES_REPORT.md"] = render_report(data, graph, edges)
    for name, text in files.items():
        text.encode("ascii")  # every output must be plain ASCII
    return files, data


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default="sources/gemini", help="folder holding <stream>/<file>.md sources")
    ap.add_argument("--out", default=None, help="output folder (default: <root>/graph)")
    ap.add_argument("--repo-root", default=".", help="repo root that link paths are relative to")
    ap.add_argument("--check", action="store_true", help="exit 1 if the committed outputs are stale")
    ap.add_argument("--strict", action="store_true", help="also exit 1 on broken links, unplaced lines or duplicates")
    args = ap.parse_args(argv)
    out = Path(args.out) if args.out else Path(args.root) / "graph"
    files, data = render_all(args.root, args.repo_root)
    status = 0
    if args.check:
        stale = []
        for name, text in sorted(files.items()):
            p = out / name
            if not p.exists() or p.read_bytes() != text.encode("ascii"):
                stale.append(name)
        if stale:
            print("Stale: %s. Run python tools/gemini_sources/build_gemini_sources.py and commit."
                  % ", ".join(stale))
            status = 1
        else:
            print("Gemini sources graph is up to date.")
    else:
        out.mkdir(parents=True, exist_ok=True)
        for name, text in sorted(files.items()):
            (out / name).write_bytes(text.encode("ascii"))
        print("Wrote %d files to %s (%d sources)." % (len(files), to_posix(out), len(data["sources"])))
    if args.strict:
        problems = len(data["broken"]) + len(data["unplaced"]) + len(data["duplicates"])
        if problems:
            print("Strict: %d broken links, unplaced lines or duplicate ids (see the report)." % problems)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
