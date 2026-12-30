"""Fetch the real LeetCode number + difficulty for every solved folder into problems.json.

    python scripts/verify_problems.py        # needs internet; rerun only when you add problems
"""
import http.client, json, re, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALIASES = {"classes-more-than-5-students": "classes-with-at-least-5-students"}  # LeetSync slug -> real slug
Q = "query($s:String!){question(titleSlug:$s){questionFrontendId title difficulty}}"


def fetch(slug):
    req = urllib.request.Request("https://leetcode.com/graphql", json.dumps({"query": Q, "variables": {"s": slug}}).encode(),
                                 {"Content-Type": "application/json", "Referer": "https://leetcode.com/problems/" + slug + "/",
                                  "User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=30))["data"]["question"]


def main():
    cache = ROOT / "problems.json"
    try:
        # utf-8-sig: accept a BOM (Notepad / PowerShell 5.1), the same as build_readme.py
        out = json.loads(cache.read_text(encoding="utf-8-sig")) if cache.exists() else {}
    except OSError as e:
        # directory / permission problem: do not continue, the finally block would try to overwrite it
        print(f"problems.json could not be read, not overwriting it: {e}", file=sys.stderr)
        raise SystemExit(1)
    except ValueError as e:
        # refuse to continue: writing back would replace the user's file with fresh results only
        print(f"problems.json is not valid JSON, not overwriting it: {e}", file=sys.stderr)
        raise SystemExit(1)
    if not isinstance(out, dict):
        print("problems.json must be a JSON object, not overwriting it", file=sys.stderr)
        raise SystemExit(1)
    verified = 0
    failed = 0
    write_failed = False
    try:
        # is_dir(): a stray file named like a problem (e.g. notes) is not a folder to fetch
        for d in sorted(d for d in [*ROOT.glob("[0-9]*-*"), *ROOT.glob("SQL50-solutions/[0-9]*-*")] if d.is_dir()):
            key = d.relative_to(ROOT).as_posix()
            if key in out:
                continue
            slug = re.sub(r"^\d+-", "", d.name)
            try:
                q = fetch(ALIASES.get(slug, slug))
                if not q:
                    print("NOT FOUND:", key, file=sys.stderr)
                    failed += 1
                    continue
                entry = {"slug": slug, "id": int(q["questionFrontendId"]), "title": q["title"], "difficulty": q["difficulty"]}
                # build_readme.py rejects these, so never cache them
                if not isinstance(entry["title"], str):
                    raise ValueError(f"bad title {entry['title']!r}")
                # an empty title would render as an empty link text in README.md
                if not entry["title"].strip():
                    raise ValueError(f"empty title {entry['title']!r}")
                if entry["difficulty"] not in ("Easy", "Medium", "Hard"):
                    raise ValueError(f"bad difficulty {entry['difficulty']!r}")
            except (OSError, ValueError, KeyError, TypeError, http.client.HTTPException) as e:
                # one bad response must not discard the results already fetched this run
                print("LOOKUP FAILED:", key, e, file=sys.stderr)
                failed += 1
                continue
            out[key] = entry
            print(key, "->", entry["id"], entry["difficulty"], file=sys.stderr)
            verified += 1
            time.sleep(0.7)
    finally:
        # runs even if the loop is interrupted, so results fetched so far are kept
        try:
            cache.write_text(json.dumps(out, indent=1, sort_keys=True), encoding="utf8")
        except OSError as e:
            # e.g. a read-only file: report it plainly instead of a traceback after all the lookups
            print(f"problems.json could not be written, results from this run are not saved: {e}", file=sys.stderr)
            write_failed = True
    if write_failed:
        raise SystemExit(1)
    print(f"Verified: {verified} Failed: {failed}")
    return verified, failed


def cli():
    """Exit status for the command line: 1 if any lookup failed, so a partial run is not reported as success."""
    _verified, failed = main()
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(cli())
