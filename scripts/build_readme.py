"""Generate README.md from the filesystem + problems.json (the verified LeetCode ids/titles/difficulties).

    python scripts/build_readme.py          # rewrite README.md
    python scripts/build_readme.py --check  # exit 1 if README.md is out of date or a linked file is missing

Section assignment is the hand-kept SECTIONS table below; everything else is computed.
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EMOJI = {"Easy": "🟢 Easy", "Medium": "🟡 Medium", "Hard": "🔴 Hard"}
ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}
# the only part of the output that may differ between runs on different days
DATE_LINE = re.compile(r"Last updated [\d-]+")

SECTIONS = {
    "Arrays and hashing": ["best-time-to-buy-and-sell-stock", "contains-duplicate", "convert-1d-array-into-2d-array", "find-all-numbers-disappeared-in-an-array", "missing-number", "move-zeroes", "range-sum-query-immutable", "single-number", "two-sum", "find-all-duplicates-in-an-array", "longest-consecutive-sequence"],
    "Strings": ["find-the-difference", "string-to-integer-atoi"],
    "Binary search (including on the answer value)": ["kth-smallest-element-in-a-sorted-matrix", "peak-index-in-a-mountain-array"],
    "Linked lists": ["middle-of-the-linked-list", "palindrome-linked-list", "remove-duplicates-from-sorted-list", "remove-linked-list-elements", "reverse-linked-list", "add-two-numbers", "linked-list-cycle-ii", "odd-even-linked-list", "remove-nth-node-from-end-of-list", "reorder-list", "reverse-linked-list-ii", "rotate-list", "sort-list", "swap-nodes-in-pairs"],
    "Trees": ["average-of-levels-in-binary-tree", "invert-binary-tree", "maximum-depth-of-binary-tree", "minimum-depth-of-binary-tree", "same-tree", "subtree-of-another-tree", "binary-tree-level-order-traversal", "construct-binary-tree-from-preorder-and-inorder-traversal", "kth-smallest-element-in-a-bst", "lowest-common-ancestor-of-a-binary-search-tree", "validate-binary-search-tree", "binary-tree-maximum-path-sum"],
    "Graphs": ["clone-graph", "course-schedule", "course-schedule-ii", "number-of-islands", "pacific-atlantic-water-flow"],
    "Dynamic programming": ["climbing-stairs", "coin-change", "combination-sum-iv", "longest-common-subsequence", "longest-increasing-subsequence", "word-break"],
    "Intervals": ["insert-interval", "interval-list-intersections", "merge-intervals", "minimum-number-of-arrows-to-burst-balloons", "non-overlapping-intervals"],
}
# folder slug -> real LeetCode URL slug, where LeetSync's differs
URL_SLUG = {"classes-more-than-5-students": "classes-with-at-least-5-students"}
# (label, regex) counted over the SQL files
TECHNIQUES = [("JOIN", r"\bjoin\b"), ("GROUP BY", r"\bgroup\s+by\b"), ("Subquery", r"\(\s*select\b"),
              ("CASE", r"\bcase\b"), ("CTE (WITH)", r"^\s*with\b"), ("Window function", r"\bover\s*\(")]


class BuildError(Exception):
    """The inputs are inconsistent; nothing is written."""


def linked(rel):
    """Return ``rel`` if that file exists under ROOT, else raise BuildError naming it."""
    if not (ROOT / rel).is_file():
        raise BuildError(f"missing linked file: {rel}")
    return rel


def build():
    probs = json.loads((ROOT / "problems.json").read_text(encoding="utf8"))
    alg = {v["slug"]: (k, v) for k, v in probs.items() if not k.startswith("SQL50")}
    sql = [(k, v) for k, v in probs.items() if k.startswith("SQL50")]
    assigned = [s for v in SECTIONS.values() for s in v]
    if sorted(assigned) != sorted(alg):
        raise BuildError(f"section table out of sync: {set(alg) ^ set(assigned)}")

    def row(k, v, ext):
        path = linked(f"{k}/{v['slug']}.{ext}")
        notes = linked(f"{k}/README.md")
        return (v["difficulty"], v["title"],
                f"| {v['id']} | [{v['title']}](https://leetcode.com/problems/{URL_SLUG.get(v['slug'], v['slug'])}/) | {EMOJI[v['difficulty']]} | "
                f"[{v['slug']}.{ext}]({path}) | [notes]({notes}) |")

    def table(items, ext, out):
        rows = sorted((row(k, v, ext) for k, v in items), key=lambda r: (ORDER[r[0]], r[1]))
        out += ["| LeetCode # | Problem | Difficulty | Solution | Notes |", "|---:|---|---|---|---|"]
        out += [r[2] for r in rows]

    def tally(items):
        t = [0, 0, 0]
        for _, v in items:
            t[ORDER[v["difficulty"]]] += 1
        return t + [sum(t)]

    a_items = list(alg.values())
    a, s = tally(a_items), tally(sql)
    tot = [x + y for x, y in zip(a, s)]
    L = []
    L += ["# Leetcode-Solutions", "",
          "[![checks](https://github.com/Viraj-Anand/Leetcode-Solutions/actions/workflows/checks.yml/badge.svg)]"
          "(https://github.com/Viraj-Anand/Leetcode-Solutions/actions/workflows/checks.yml)", "",
          f"**{tot[3]} accepted LeetCode solutions** ({a[3]} algorithm problems in Python, {s[3]} from the SQL 50 study plan), "
          "each in its own folder with the problem statement beside the code.", "",
          "| | 🟢 Easy | 🟡 Medium | 🔴 Hard | Total |", "|---|---:|---:|---:|---:|",
          f"| Algorithms (Python) | {a[0]} | {a[1]} | {a[2]} | {a[3]} |",
          f"| SQL (MySQL) | {s[0]} | {s[1]} | {s[2]} | {s[3]} |",
          f"| **All** | **{tot[0]}** | **{tot[1]}** | **{tot[2]}** | **{tot[3]}** |", "",
          f"*Last updated {date.today().isoformat()}. Numbers and difficulties were checked against leetcode.com "
          "(`scripts/verify_problems.py`); the tables below are generated by `scripts/build_readme.py`.*", "",
          "**Why this repo:** a record of what I have actually solved, grouped by technique, so it doubles as a revision sheet. "
          "Solutions are mine and accepted by LeetCode; complexities and runtimes are only stated where I checked them.", "",
          "## Contents", ""]
    L += [f"- [{n}](#{re.sub(r'[^a-z0-9 -]', '', n.lower()).replace(' ', '-')})" for n in SECTIONS]
    L += ["- [SQL](#sql)", "- [More](#more)", ""]
    L += ["## How the folders work", "",
          "Folders are created by [LeetSync](https://github.com/LeetSync/LeetSync) and named `<folder-number>-<slug>`. "
          "The folder number is LeetSync's own and is **not always the LeetCode number**, so every table below shows the real "
          "**LeetCode #** in its own column.", "",
          "```", "<folder-number>-<slug>/", "  README.md      problem statement (from LeetCode)", "  <slug>.py      my accepted solution (.sql for SQL)", "```", "",
          "## Start here", "",
          "A gentle path through the existing problems: "
          "[Two Sum](1-two-sum/) → [Contains Duplicate](217-contains-duplicate/) → [Reverse Linked List](206-reverse-linked-list/) → "
          "[Climbing Stairs](70-climbing-stairs/) → [Number of Islands](200-number-of-islands/) → [Coin Change](322-coin-change/).", "",
          "## Algorithms (Python)", ""]
    for name, slugs in SECTIONS.items():
        L += [f"### {name}", ""]
        table([alg[x] for x in slugs], "py", L)
        L.append("")
    L += ["## SQL", "",
          "MySQL dialect (LeetCode's default for the SQL 50 plan). Solutions are in [SQL50-solutions](SQL50-solutions/).", ""]
    texts = [(ROOT / linked(f"{k}/{v['slug']}.sql")).read_text(encoding="utf8", errors="replace").lower() for k, v in sql]
    parts = [f"{lab}: {sum(1 for t in texts if re.search(rx, t, re.M))}" for lab, rx in TECHNIQUES]
    L += ["Technique tally (solutions using each, counted from the files by regex, so approximate): " + " · ".join(parts), ""]
    table(sql, "sql", L)
    L += ["", "## More", "",
          "- [COVERAGE.md](COVERAGE.md): what is and is not covered versus the NeetCode 150",
          "- [PATTERNS.md](PATTERNS.md): which technique to reach for",
          "- Found a bug or a better approach? Open an issue or PR; I read them.", "",
          "Licence: MIT, see [LICENSE](LICENSE). Problem statements belong to LeetCode.", ""]
    return "\n".join(L)


def is_current(path, out):
    """True if the file at ``path`` matches ``out``, ignoring the date line so a day passing is not "drift"."""
    if not path.is_file():
        return False
    return DATE_LINE.sub("", path.read_text(encoding="utf8")) == DATE_LINE.sub("", out)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate README.md, or with --check verify it is current without writing.")
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if README.md is out of date or a linked file is missing; never write")
    args = parser.parse_args(argv)

    try:
        out = build()
    except BuildError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    readme = ROOT / "README.md"
    if args.check:
        if is_current(readme, out):
            return 0
        print("README.md is out of date: run python scripts/build_readme.py", file=sys.stderr)
        return 1
    readme.write_text(out, encoding="utf8", newline="\n")
    print("wrote README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
