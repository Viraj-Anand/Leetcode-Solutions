"""Fetch the real LeetCode number + difficulty for every solved folder into problems.json.

    python scripts/verify_problems.py        # needs internet; rerun only when you add problems
"""
import json, re, sys, time, urllib.request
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
    out = json.loads(cache.read_text()) if cache.exists() else {}
    verified = 0
    failed = 0
    for d in sorted([*ROOT.glob("[0-9]*-*"), *ROOT.glob("SQL50-solutions/[0-9]*-*")]):
        key = d.relative_to(ROOT).as_posix()
        if key in out:
            continue
        slug = re.sub(r"^\d+-", "", d.name)
        q = fetch(ALIASES.get(slug, slug))
        if not q:
            print("NOT FOUND:", key, file=sys.stderr)
            failed += 1
            continue
        out[key] = {"slug": slug, "id": int(q["questionFrontendId"]), "title": q["title"], "difficulty": q["difficulty"]}
        print(key, "->", out[key]["id"], out[key]["difficulty"], file=sys.stderr)
        verified += 1
        time.sleep(0.7)
    cache.write_text(json.dumps(out, indent=1, sort_keys=True))
    print(f"Verified: {verified} Failed: {failed}")
    return verified, failed


if __name__ == "__main__":
    main()
