"""Generate README.md from the filesystem + problems.json (the verified LeetCode ids/titles/difficulties).

    python scripts/build_readme.py          # rewrite README.md
    python scripts/build_readme.py --check  # exit 1 if README.md is out of date or a linked file is missing

Section assignment is the hand-kept SECTIONS table below; everything else is computed.

Other platforms live in per-source folders (see SOURCES): ``<source>/<problem-folder>/meta.json`` plus the solution
file it names. ``scan_sources`` reads them; the README gets a per-source count table and an index.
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
    "Arrays and hashing": ["monotonic-array", "best-time-to-buy-and-sell-stock", "contains-duplicate", "convert-1d-array-into-2d-array", "find-all-numbers-disappeared-in-an-array", "missing-number", "move-zeroes", "range-sum-query-immutable", "single-number", "two-sum", "find-all-duplicates-in-an-array", "longest-consecutive-sequence", "group-anagrams", "valid-anagram", "3sum", "maximum-subarray", "container-with-most-water", "product-of-array-except-self", "top-k-frequent-elements", "kth-largest-element-in-an-array", "lru-cache", "insert-delete-getrandom-o1", "majority-element", "subarray-sum-equals-k", "spiral-matrix", "set-matrix-zeroes", "rotate-array", "happy-number", "find-the-duplicate-number", "trapping-rain-water", "rotate-image", "maximum-product-subarray", "valid-sudoku", "sort-colors", "pascals-triangle", "two-sum-ii-input-array-is-sorted", "shortest-unsorted-continuous-subarray", "4sum-ii", "non-decreasing-array", "find-pivot-index", "pascals-triangle-ii", "intersection-of-two-arrays-ii", "fizz-buzz", "sort-array-by-parity", "increasing-triplet-subsequence", "intersection-of-two-arrays", "max-consecutive-ones", "sort-an-array", "running-sum-of-1d-array", "median-of-two-sorted-arrays", "remove-duplicates-from-sorted-array", "plus-one", "3sum-closest", "4sum", "remove-element", "next-permutation", "first-missing-positive", "spiral-matrix-ii", "remove-duplicates-from-sorted-array-ii", "merge-sorted-array", "max-points-on-a-line", "compare-version-numbers", "count-primes", "contains-duplicate-ii", "contains-duplicate-iii", "rectangle-area", "summary-ranges", "majority-element-ii", "h-index", "game-of-life", "word-pattern", "bulls-and-cows", "peeking-iterator", "range-sum-query-2d-immutable", "range-sum-query-mutable", "count-of-smaller-numbers-after-self", "wiggle-sort-ii", "count-of-range-sum", "self-crossing", "ransom-note", "shuffle-an-array", "perfect-rectangle", "rotate-function", "random-pick-index", "third-maximum-number", "battleships-in-a-board", "number-of-boomerangs", "sort-characters-by-frequency", "circular-array-loop", "lfu-cache", "minimum-moves-to-equal-array-elements-ii", "reverse-pairs", "teemo-attacking", "diagonal-traverse", "relative-ranks", "continuous-subarray-sum", "contiguous-array", "k-diff-pairs-in-an-array", "encode-and-decode-tinyurl", "minimum-time-difference", "optimal-division", "brick-wall", "next-greater-element-iii", "array-partition", "array-nesting", "reshape-the-matrix", "distribute-candies", "valid-square", "longest-harmonious-subsequence", "range-addition-ii", "minimum-index-sum-of-two-lists", "find-duplicate-file-in-system", "valid-triangle-number", "set-mismatch", "maximum-product-of-three-numbers", "longest-continuous-increasing-subsequence", "degree-of-an-array", "top-k-frequent-words", "employee-importance", "design-hashset", "design-hashmap", "largest-number-at-least-twice-of-others", "shortest-completing-word", "toeplitz-matrix", "max-chunks-to-make-sorted", "rabbits-in-forest", "global-and-local-inversions", "valid-tic-tac-toe-state", "number-of-subarrays-with-bounded-maximum", "smallest-rotation-with-highest-score", "max-increase-to-keep-city-skyline", "subdomain-visit-count", "largest-triangle-area", "short-encoding-of-words", "shortest-distance-to-a-character", "card-flipping-game", "friends-of-appropriate-ages", "flipping-an-image", "image-overlap", "rectangle-overlap", "guess-the-word", "magic-squares-in-grid", "longest-mountain-in-array", "hand-of-straights", "maximize-distance-to-closest-person", "transpose-matrix", "projection-area-of-3d-shapes", "spiral-matrix-iii", "fair-candy-swap", "sum-of-subsequence-widths", "surface-area-of-3d-shapes", "x-of-a-kind-in-a-deck-of-cards", "partition-array-into-disjoint-intervals", "super-palindromes", "maximum-sum-circular-subarray", "sort-array-by-parity-ii", "3sum-with-multiplicity", "three-equal-parts", "beautiful-array", "minimum-area-rectangle", "valid-mountain-array", "di-string-match", "delete-columns-to-make-sorted", "minimum-increment-to-make-array-unique", "reveal-cards-in-increasing-order", "array-of-doubled-pairs", "delete-columns-to-make-sorted-ii", "prison-cells-after-n-days", "n-repeated-element-in-size-2n-array", "minimum-area-rectangle-ii", "pancake-sorting", "powerful-integers", "subarray-sums-divisible-by-k", "squares-of-a-sorted-array", "longest-turbulent-subarray", "sum-of-even-numbers-after-queries", "add-to-array-form-of-integer"],
    "Strings": ["orderly-queue", "find-the-difference", "string-to-integer-atoi", "longest-substring-without-repeating-characters", "valid-parentheses", "valid-palindrome", "longest-palindromic-substring", "minimum-window-substring", "decode-string", "palindromic-substrings", "multiply-strings", "first-unique-character-in-a-string", "add-binary", "valid-palindrome-ii", "reverse-string", "add-strings", "reverse-string-ii", "longest-palindrome", "merge-strings-alternately", "longest-common-prefix", "roman-to-integer", "find-the-index-of-the-first-occurrence-in-a-string", "zigzag-conversion", "count-and-say", "length-of-last-word", "reverse-words-in-a-string", "fraction-to-recurring-decimal", "excel-sheet-column-title", "excel-sheet-column-number", "largest-number", "repeated-dna-sequences", "isomorphic-strings", "shortest-palindrome", "integer-to-english-words", "additive-number", "palindrome-pairs", "reverse-vowels-of-a-string", "is-subsequence", "reconstruct-original-digits-from-english", "number-of-segments-in-a-string", "string-compression", "repeated-substring-pattern", "validate-ip-address", "magical-string", "license-key-formatting", "keyboard-row", "detect-capital", "longest-uncommon-subsequence-i", "longest-word-in-dictionary-through-deleting", "longest-uncommon-subsequence-ii", "complex-number-multiplication", "student-attendance-record-i", "reverse-words-in-a-string-iii", "solve-the-equation", "robot-return-to-origin", "count-binary-substrings", "repeated-string-match", "to-lower-case", "longest-word-in-dictionary", "remove-comments", "number-of-atoms", "special-binary-string", "jewels-and-stones", "custom-sort-string", "number-of-matching-subsequences", "rotate-string", "unique-morse-code-words", "number-of-lines-to-write-string", "expressive-words", "ambiguous-coordinates", "most-common-word", "goat-latin", "count-unique-characters-of-all-substrings-of-a-given-string", "positions-of-large-groups", "masking-personal-information", "find-and-replace-in-string", "push-dominoes", "backspace-string-compare", "shifting-letters", "buddy-strings", "decoded-string-at-index", "uncommon-words-from-two-sentences", "find-and-replace-pattern", "groups-of-special-equivalent-strings", "word-subsets", "reverse-only-letters", "long-pressed-name", "flip-string-to-monotone-increasing", "unique-email-addresses", "reorder-data-in-log-files", "verifying-an-alien-dictionary", "vowel-spellchecker", "equal-rational-numbers"],
    "Binary search (including on the answer value)": ["kth-smallest-element-in-a-sorted-matrix", "peak-index-in-a-mountain-array", "binary-search", "search-in-rotated-sorted-array", "search-a-2d-matrix", "find-minimum-in-rotated-sorted-array", "time-based-key-value-store", "sqrtx", "split-array-largest-sum", "find-peak-element", "search-a-2d-matrix-ii", "first-bad-version", "capacity-to-ship-packages-within-d-days", "search-insert-position", "find-first-and-last-position-of-element-in-sorted-array", "find-minimum-in-rotated-sorted-array-ii", "h-index-ii", "valid-perfect-square", "find-right-interval", "arranging-coins", "heaters", "single-element-in-a-sorted-array", "sum-of-square-numbers", "find-k-closest-elements", "find-smallest-letter-greater-than-target", "koko-eating-bananas", "nth-magical-number", "online-election"],
    "Backtracking": ["combination-sum", "permutations", "generate-parentheses", "subsets", "letter-combinations-of-a-phone-number", "word-search", "n-queens", "combinations", "n-queens-ii", "subsets-ii", "word-search-ii", "letter-case-permutation", "permutations-ii", "combination-sum-ii", "permutation-sequence", "gray-code", "restore-ip-addresses", "palindrome-partitioning", "combination-sum-iii", "expression-add-operators", "remove-invalid-parentheses", "lexicographical-numbers", "k-th-smallest-in-lexicographical-order", "matchsticks-to-square", "non-decreasing-subsequences", "beautiful-arrangement", "partition-to-k-equal-sum-subsets", "pyramid-transition-matrix", "split-array-into-fibonacci-sequence", "largest-time-for-given-digits", "numbers-with-same-consecutive-differences", "unique-paths-iii", "number-of-squareful-arrays"],
    "Greedy": ["jump-game", "task-scheduler", "gas-station", "best-time-to-buy-and-sell-stock-ii", "partition-labels", "can-place-flowers", "valid-parenthesis-string", "queue-reconstruction-by-height", "jump-game-ii", "candy", "create-maximum-number", "patching-array", "wiggle-subsequence", "assign-cookies", "maximum-length-of-pair-chain", "course-schedule-iii", "monotone-increasing-digits", "set-intersection-size-at-least-two", "most-profit-assigning-work", "lemonade-change", "score-after-flipping-matrix", "advantage-shuffle", "boats-to-save-people", "smallest-range-ii", "stamping-the-sequence", "bag-of-tokens", "largest-perimeter-triangle", "string-without-aaa-or-bbb", "broken-calculator"],
    "Stack": ["maximum-frequency-stack", "online-stock-span", "daily-temperatures", "min-stack", "largest-rectangle-in-histogram", "basic-calculator-ii", "evaluate-reverse-polish-notation", "car-fleet", "implement-queue-using-stacks", "longest-valid-parentheses", "simplify-path", "basic-calculator", "implement-stack-using-queues", "remove-duplicate-letters", "verify-preorder-serialization-of-a-binary-tree", "longest-absolute-file-path", "remove-k-digits", "132-pattern", "next-greater-element-i", "next-greater-element-ii", "exclusive-time-of-functions", "asteroid-collision", "score-of-parentheses", "sum-of-subarray-minimums", "minimum-add-to-make-parentheses-valid", "number-of-recent-calls", "validate-stack-sequences", "maximum-width-ramp"],
    "Linked lists": ["middle-of-the-linked-list", "palindrome-linked-list", "remove-duplicates-from-sorted-list", "remove-linked-list-elements", "reverse-linked-list", "add-two-numbers", "linked-list-cycle-ii", "odd-even-linked-list", "remove-nth-node-from-end-of-list", "reorder-list", "reverse-linked-list-ii", "rotate-list", "sort-list", "swap-nodes-in-pairs", "merge-two-sorted-lists", "merge-k-sorted-lists", "linked-list-cycle", "intersection-of-two-linked-lists", "design-linked-list", "reverse-nodes-in-k-group", "remove-duplicates-from-sorted-list-ii", "partition-list", "copy-list-with-random-pointer", "insertion-sort-list", "delete-node-in-a-linked-list", "linked-list-random-node", "add-two-numbers-ii", "design-circular-queue", "design-circular-deque", "linked-list-components"],
    "Trees": ["increasing-order-search-tree", "average-of-levels-in-binary-tree", "invert-binary-tree", "maximum-depth-of-binary-tree", "minimum-depth-of-binary-tree", "same-tree", "subtree-of-another-tree", "binary-tree-level-order-traversal", "construct-binary-tree-from-preorder-and-inorder-traversal", "kth-smallest-element-in-a-bst", "lowest-common-ancestor-of-a-binary-search-tree", "validate-binary-search-tree", "binary-tree-maximum-path-sum", "binary-tree-inorder-traversal", "delete-node-in-a-bst", "diameter-of-binary-tree", "lowest-common-ancestor-of-a-binary-tree", "implement-trie-prefix-tree", "binary-tree-right-side-view", "serialize-and-deserialize-binary-tree", "binary-search-tree-iterator", "binary-tree-paths", "merge-two-binary-trees", "search-in-a-binary-search-tree", "flatten-binary-tree-to-linked-list", "sum-of-left-leaves", "two-sum-iv-input-is-a-bst", "count-good-nodes-in-binary-tree", "convert-sorted-array-to-binary-search-tree", "balanced-binary-tree", "path-sum", "path-sum-iii", "unique-binary-search-trees-ii", "unique-binary-search-trees", "recover-binary-search-tree", "symmetric-tree", "binary-tree-zigzag-level-order-traversal", "construct-binary-tree-from-inorder-and-postorder-traversal", "binary-tree-level-order-traversal-ii", "convert-sorted-list-to-binary-search-tree", "path-sum-ii", "populating-next-right-pointers-in-each-node", "populating-next-right-pointers-in-each-node-ii", "sum-root-to-leaf-numbers", "binary-tree-preorder-traversal", "binary-tree-postorder-traversal", "design-add-and-search-words-data-structure", "count-complete-tree-nodes", "serialize-and-deserialize-bst", "find-bottom-left-tree-value", "find-largest-value-in-each-tree-row", "find-mode-in-binary-search-tree", "most-frequent-subtree-sum", "minimum-absolute-difference-in-bst", "convert-bst-to-greater-tree", "maximum-depth-of-n-ary-tree", "binary-tree-tilt", "n-ary-tree-preorder-traversal", "n-ary-tree-postorder-traversal", "construct-string-from-binary-tree", "replace-words", "add-one-row-to-tree", "maximum-binary-tree", "maximum-width-of-binary-tree", "longest-univalue-path", "insert-into-a-binary-search-tree", "prefix-and-suffix-search", "minimum-distance-between-bst-nodes", "binary-tree-pruning", "sum-of-distances-in-tree", "all-nodes-distance-k-in-binary-tree", "smallest-subtree-with-all-the-deepest-nodes", "leaf-similar-trees", "construct-binary-tree-from-preorder-and-postorder-traversal", "all-possible-full-binary-trees", "complete-binary-tree-inserter", "range-sum-of-bst", "flip-equivalent-binary-trees", "check-completeness-of-a-binary-tree", "univalued-binary-tree", "binary-tree-cameras", "flip-binary-tree-to-match-preorder-traversal", "distribute-coins-in-binary-tree", "vertical-order-traversal-of-a-binary-tree", "smallest-string-starting-from-leaf", "cousins-in-binary-tree"],
    "Graphs": ["clone-graph", "course-schedule", "course-schedule-ii", "number-of-islands", "pacific-atlantic-water-flow", "max-area-of-island", "rotting-oranges", "graph-valid-tree", "network-delay-time", "island-perimeter", "keys-and-rooms", "surrounded-regions", "reconstruct-itinerary", "evaluate-division", "all-paths-from-source-to-target", "possible-bipartition", "word-ladder", "word-ladder-ii", "minimum-height-trees", "minimum-genetic-mutation", "minesweeper", "01-matrix", "number-of-provinces", "accounts-merge", "flood-fill", "open-the-lock", "cracking-the-safe", "couples-holding-hands", "swim-in-rising-water", "is-graph-bipartite", "sliding-puzzle", "cheapest-flights-within-k-stops", "find-eventual-safe-states", "bus-routes", "making-a-large-island", "similar-string-groups", "shortest-path-visiting-all-nodes", "loud-and-rich", "k-similar-strings", "shortest-path-to-get-all-keys", "bricks-falling-when-hit", "snakes-and-ladders", "cat-and-mouse", "minimize-malware-spread", "minimize-malware-spread-ii", "shortest-bridge", "most-stones-removed-with-same-row-or-column", "largest-component-size-by-common-factor", "regions-cut-by-slashes", "satisfiability-of-equality-equations"],
    "Dynamic programming": ["valid-permutations-for-di-sequence", "climbing-stairs", "coin-change", "combination-sum-iv", "longest-common-subsequence", "longest-increasing-subsequence", "word-break", "house-robber", "unique-paths", "decode-ways", "counting-bits", "partition-equal-subset-sum", "target-sum", "minimum-path-sum", "edit-distance", "perfect-squares", "best-time-to-buy-and-sell-stock-with-cooldown", "house-robber-iii", "house-robber-ii", "coin-change-ii", "min-cost-climbing-stairs", "fibonacci-number", "integer-break", "delete-operation-for-two-strings", "number-of-longest-increasing-subsequence", "stone-game", "last-stone-weight-ii", "maximum-profit-in-job-scheduling", "unique-paths-ii", "maximal-square", "regular-expression-matching", "interleaving-string", "distinct-subsequences", "triangle", "best-time-to-buy-and-sell-stock-iii", "word-break-ii", "dungeon-game", "best-time-to-buy-and-sell-stock-iv", "different-ways-to-add-parentheses", "ugly-number-ii", "burst-balloons", "longest-increasing-path-in-a-matrix", "russian-doll-envelopes", "count-numbers-with-unique-digits", "largest-divisible-subset", "frog-jump", "arithmetic-slices", "arithmetic-slices-ii-subsequence", "can-i-win", "unique-substrings-in-wraparound-string", "concatenated-words", "ones-and-zeroes", "predict-the-winner", "freedom-trail", "longest-palindromic-subsequence", "student-attendance-record-ii", "out-of-boundary-paths", "shopping-offers", "decode-ways-ii", "k-inverse-pairs-array", "non-negative-integers-without-consecutive-ones", "minimum-ascii-delete-sum-for-two-strings", "best-time-to-buy-and-sell-stock-with-transaction-fee", "maximum-length-of-repeated-subarray", "delete-and-earn", "cherry-pickup", "largest-plus-sign", "rotated-digits", "domino-and-tromino-tiling", "champagne-tower", "minimum-swaps-to-make-sequences-increasing", "soup-servings", "largest-sum-of-averages", "split-array-with-same-average", "race-car", "binary-trees-with-factors", "new-21-game", "length-of-longest-fibonacci-subsequence", "profitable-schemes", "super-egg-drop", "numbers-at-most-n-given-digit-set", "number-of-music-playlists", "minimum-falling-path-sum", "knight-dialer", "distinct-subsequences-ii", "find-the-shortest-superstring", "tallest-billboard", "delete-columns-to-make-sorted-iii", "least-operators-to-express-number", "odd-even-jump", "minimum-cost-for-tickets"],
    "Sliding window": ["fruit-into-baskets", "minimum-size-subarray-sum", "find-all-anagrams-in-a-string", "permutation-in-string", "longest-repeating-character-replacement", "max-consecutive-ones-iii", "sliding-window-maximum", "longest-substring-with-at-least-k-repeating-characters", "maximum-average-subarray-i", "shortest-subarray-with-sum-at-least-k", "binary-subarrays-with-sum", "subarrays-with-k-different-integers", "minimum-number-of-k-consecutive-bit-flips"],
    "Heap / priority queue": ["find-median-from-data-stream", "k-closest-points-to-origin", "last-stone-weight", "the-skyline-problem", "super-ugly-number", "design-twitter", "find-k-pairs-with-smallest-sums", "sliding-window-median", "ipo", "smallest-range-covering-elements-from-k-lists", "reorganize-string", "k-th-smallest-prime-fraction", "exam-room", "minimum-cost-to-hire-k-workers", "minimum-number-of-refueling-stops"],
    "Bit manipulation": ["bitwise-ors-of-subarrays", "number-of-1-bits", "power-of-two", "sum-of-two-integers", "reverse-integer", "palindrome-number", "divide-two-integers", "powx-n", "single-number-ii", "factorial-trailing-zeroes", "reverse-bits", "bitwise-and-of-numbers-range", "number-of-digit-one", "add-digits", "single-number-iii", "ugly-number", "nim-game", "maximum-product-of-word-lengths", "bulb-switcher", "power-of-three", "power-of-four", "super-pow", "elimination-game", "utf-8-validation", "integer-replacement", "nth-digit", "binary-watch", "convert-a-number-to-hexadecimal", "maximum-xor-of-two-numbers-in-an-array", "poor-pigs", "hamming-distance", "number-complement", "total-hamming-distance", "construct-the-rectangle", "base-7", "perfect-number", "2-keys-keyboard", "binary-number-with-alternating-bits", "reach-a-number", "prime-number-of-set-bits-in-binary-representation", "k-th-symbol-in-grammar", "reaching-points", "preimage-size-of-factorial-zeroes-function", "chalkboard-xor-game", "consecutive-numbers-sum", "mirror-reflection", "prime-palindrome", "binary-gap", "reordered-power-of-2", "triples-with-bitwise-and-equal-to-zero"],
    "Intervals": ["insert-interval", "interval-list-intersections", "merge-intervals", "minimum-number-of-arrows-to-burst-balloons", "non-overlapping-intervals", "meeting-rooms-ii", "data-stream-as-disjoint-intervals", "falling-squares", "my-calendar-i", "my-calendar-ii", "rectangle-area-ii"],
}
# folder slug -> real LeetCode URL slug, where LeetSync's differs
URL_SLUG = {"classes-more-than-5-students": "classes-with-at-least-5-students"}
# (label, regex) counted over the SQL files
TECHNIQUES = [("JOIN", r"\bjoin\b"), ("GROUP BY", r"\bgroup\s+by\b"), ("Subquery", r"\(\s*select\b"),
              ("CASE", r"\bcase\b"), ("CTE (WITH)", r"^\s*with\b"), ("Window function", r"\bover\s*\(")]


# per-platform folders that may hold problems as <source>/<problem-folder>/meta.json (LeetCode stays at the top level)
SOURCES = {"neetcode": "NeetCode", "hackerrank": "HackerRank", "codeforces": "Codeforces", "atcoder": "AtCoder"}
META_NAME = "meta.json"
# meta.json keys: required, then optional; every value is a string
META_REQUIRED = ("title", "solution")
META_OPTIONAL = ("url", "difficulty")


class BuildError(Exception):
    """The inputs are inconsistent; nothing is written."""


def linked(rel):
    """Return ``rel`` if that file exists under ROOT, else raise BuildError naming it."""
    if not (ROOT / rel).is_file():
        raise BuildError(f"missing linked file: {rel}")
    return rel


# every problems.json entry needs these keys, each with this JSON type
FIELDS = {"slug": str, "id": int, "title": str, "difficulty": str}


def validate(probs):
    """Raise BuildError naming the first entry or field that build() could not use."""
    if not isinstance(probs, dict):
        raise BuildError("problems.json must be a JSON object keyed by folder name")
    for k, v in probs.items():
        if not isinstance(v, dict):
            raise BuildError(f"problems.json entry {k!r} must be an object")
        for field, kind in FIELDS.items():
            if field not in v:
                raise BuildError(f"problems.json entry {k!r} is missing {field!r}")
            if type(v[field]) is not kind:
                raise BuildError(f"problems.json entry {k!r}: {field!r} must be {kind.__name__}")
            # verify_problems.py refuses blank titles too; an empty title or slug would render an empty link
            if field in ("slug", "title") and not v[field].strip():
                raise BuildError(f"problems.json entry {k!r}: {field!r} must not be empty")
        if v["difficulty"] not in EMOJI:
            raise BuildError(f"problems.json entry {k!r}: difficulty {v['difficulty']!r} must be one of {', '.join(EMOJI)}")


def parse_meta(rel, text):
    """Validate the text of ``<rel>/meta.json`` and return the dict, or raise BuildError naming the problem."""
    try:
        meta = json.loads(text)
    except ValueError as e:
        raise BuildError(f"{rel}/{META_NAME} is not valid JSON: {e}")
    if not isinstance(meta, dict):
        raise BuildError(f"{rel}/{META_NAME} must be a JSON object")
    for key in META_REQUIRED:
        if key not in meta:
            raise BuildError(f"{rel}/{META_NAME} is missing {key!r}")
    for key in (*META_REQUIRED, *META_OPTIONAL):
        if key in meta and (type(meta[key]) is not str or not meta[key].strip()):
            raise BuildError(f"{rel}/{META_NAME}: {key!r} must be a non-empty string")
    unknown = sorted(set(meta) - {*META_REQUIRED, *META_OPTIONAL})
    if unknown:
        raise BuildError(f"{rel}/{META_NAME} has unknown keys: {', '.join(unknown)}")
    sol = meta["solution"]
    if "/" in sol or "\\" in sol or sol in (".", ".."):
        raise BuildError(f"{rel}/{META_NAME}: 'solution' must be a file name inside the folder")
    linked(f"{rel}/{sol}")
    return meta


def scan_sources():
    """Return {source: [(folder-rel-path, meta), ...]} for every SOURCES folder that exists, sorted by folder name."""
    found = {}
    for src in SOURCES:
        base = ROOT / src
        if not base.is_dir():
            continue
        items = []
        for d in sorted(base.iterdir()):
            if not d.is_dir() or d.name.startswith((".", "_")) or d.name == "__pycache__":
                continue
            rel = f"{src}/{d.name}"
            f = d / META_NAME
            if not f.is_file():
                raise BuildError(f"{rel} has no {META_NAME} (see 'Other platforms' in README)")
            items.append((rel, parse_meta(rel, f.read_text(encoding="utf-8-sig"))))
        found[src] = items
    return found


def build():
    try:
        probs = json.loads((ROOT / "problems.json").read_text(encoding="utf-8-sig"))
    except ValueError as e:
        raise BuildError(f"problems.json is not valid JSON: {e}")
    validate(probs)
    # same globs as verify_problems.py: a folder with no entry would be silently left out of the README
    on_disk = [d.relative_to(ROOT).as_posix() for d in [*ROOT.glob("[0-9]*-*"), *ROOT.glob("SQL50-solutions/[0-9]*-*")] if d.is_dir()]
    unlisted = sorted(k for k in on_disk if k not in probs)
    if unlisted:
        raise BuildError(f"folders missing from problems.json (run scripts/verify_problems.py): {', '.join(unlisted)}")
    alg = {}
    for k, v in probs.items():
        if k.startswith("SQL50"):
            continue
        if v["slug"] in alg:
            raise BuildError(f"duplicate slug {v['slug']!r}: {alg[v['slug']][0]} and {k}")
        alg[v["slug"]] = (k, v)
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

    sources = scan_sources()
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
    L += ["- [SQL](#sql)", "- [Other platforms](#other-platforms)", "- [More](#more)", ""]
    L += ["## How the folders work", "",
          "Folders are created by [LeetSync](https://github.com/LeetSync/LeetSync) and named `<folder-number>-<slug>`. "
          "The folder number is LeetSync's own and is **not always the LeetCode number**, so every table below shows the real "
          "**LeetCode #** in its own column.", "",
          "```", "<folder-number>-<slug>/", "  README.md      problem statement (from LeetCode)", "  <slug>.py      my accepted solution (.sql for SQL)", "```", "",
          "Other platforms live under their own folder (`neetcode/`, `hackerrank/`, `codeforces/`, `atcoder/`) as "
          "`<source>/<problem-folder>/` with a `meta.json` and the solution file it names; see [Other platforms](#other-platforms).", "",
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
    L += ["", "## Other platforms", "",
          "Each problem sits in `<source>/<problem-folder>/` with a `meta.json` "
          "(`title` and `solution` required; `url` and `difficulty` optional) and the solution file it names. "
          "`python scripts/build_readme.py` counts them here.", "",
          "| Source | Folder | Problems |", "|---|---|---:|",
          f"| LeetCode | repo root, `SQL50-solutions/` | {tot[3]} |"]
    L += [f"| {SOURCES[src]} | `{src}/` | {len(sources.get(src, []))} |" for src in SOURCES]
    L += ["", "### Index", ""]
    if not any(sources.values()):
        L.append("No problems from other platforms yet.")
    for src, items in sources.items():
        if not items:
            continue
        L += [f"#### {SOURCES[src]}", "", "| Problem | Difficulty | Solution |", "|---|---|---|"]
        for rel, m in items:
            title = f"[{m['title']}]({m['url']})" if "url" in m else m["title"]
            L.append(f"| {title} | {m.get('difficulty', '')} | [{m['solution']}]({rel}/{m['solution']}) |")
        L.append("")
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
    except OSError as e:  # e.g. problems.json is a directory or unreadable; names the file
        print(f"error: cannot read input: {e}", file=sys.stderr)
        return 1

    readme = ROOT / "README.md"
    try:
        if args.check:
            if is_current(readme, out):
                return 0
            print("README.md is out of date: run python scripts/build_readme.py", file=sys.stderr)
            return 1
        readme.write_text(out, encoding="utf8", newline="\n")
    except (OSError, ValueError) as e:  # ValueError covers UnicodeDecodeError
        print(f"error: cannot use README.md: {e}", file=sys.stderr)
        return 1
    print("wrote README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
