"""Tests for batch r60: 741, 744, 745, 747, 748, 752, 753, 754."""
import itertools
import random
from collections import deque

from helpers import load_solution


def sol(folder, slug, *args, cls="Solution"):
    return load_solution(f"{folder}/{slug}.py", *args, class_name=cls)


# 741
def brute_cherry(grid):
    n = len(grid)
    paths = []

    def walk(r, c, cells):
        if grid[r][c] == -1:
            return
        cells = cells + [(r, c)]
        if (r, c) == (n - 1, n - 1):
            paths.append(cells)
            return
        if r + 1 < n:
            walk(r + 1, c, cells)
        if c + 1 < n:
            walk(r, c + 1, cells)

    walk(0, 0, [])
    best = 0
    for a in paths:
        for b in paths:
            best = max(best, sum(grid[r][c] for r, c in set(a) | set(b)))
    return best


def test_cherry_pickup_examples():
    s = sol("741-cherry-pickup", "cherry-pickup")
    assert s.cherryPickup([[0, 1, -1], [1, 0, -1], [1, 1, 1]]) == 5
    assert s.cherryPickup([[1, 1, -1], [1, -1, 1], [-1, 1, 1]]) == 0
    assert s.cherryPickup([[1]]) == 1


def test_cherry_pickup_random():
    s = sol("741-cherry-pickup", "cherry-pickup")
    rng = random.Random(1)
    for _ in range(150):
        n = rng.randint(1, 4)
        g = [[rng.choice([0, 1, 1, -1]) for _ in range(n)] for _ in range(n)]
        g[0][0] = g[-1][-1] = rng.choice([0, 1]) if n > 1 else 1
        assert s.cherryPickup(g) == brute_cherry(g), g


# 744
def test_next_greatest_letter():
    s = sol("744-find-smallest-letter-greater-than-target", "find-smallest-letter-greater-than-target")
    assert s.nextGreatestLetter(["c", "f", "j"], "a") == "c"
    assert s.nextGreatestLetter(["c", "f", "j"], "c") == "f"
    assert s.nextGreatestLetter(["x", "x", "y", "y"], "z") == "x"
    assert s.nextGreatestLetter(["c", "f", "j"], "j") == "c"


# 745
def test_word_filter():
    wf = sol("745-prefix-and-suffix-search", "prefix-and-suffix-search", ["apple"], cls="WordFilter")
    assert wf.f("a", "e") == 0
    assert wf.f("b", "") == -1
    wf = sol("745-prefix-and-suffix-search", "prefix-and-suffix-search",
             ["apple", "ape", "apple"], cls="WordFilter")
    assert wf.f("ap", "e") == 2
    assert wf.f("ap", "pe") == 1
    assert wf.f("apple", "apple") == 2


def test_word_filter_random():
    rng = random.Random(2)
    words = ["".join(rng.choice("ab") for _ in range(rng.randint(1, 5))) for _ in range(30)]
    wf = sol("745-prefix-and-suffix-search", "prefix-and-suffix-search", words, cls="WordFilter")
    for _ in range(200):
        p = "".join(rng.choice("ab") for _ in range(rng.randint(1, 3)))
        q = "".join(rng.choice("ab") for _ in range(rng.randint(1, 3)))
        exp = max((i for i, w in enumerate(words) if w.startswith(p) and w.endswith(q)), default=-1)
        assert wf.f(p, q) == exp


# 747
def test_dominant_index():
    s = sol("747-largest-number-at-least-twice-of-others", "largest-number-at-least-twice-of-others")
    assert s.dominantIndex([3, 6, 1, 0]) == 1
    assert s.dominantIndex([1, 2, 3, 4]) == -1
    assert s.dominantIndex([0, 0, 3, 2]) == -1
    assert s.dominantIndex([1, 0]) == 0


# 748
def test_shortest_completing_word():
    s = sol("748-shortest-completing-word", "shortest-completing-word")
    assert s.shortestCompletingWord("1s3 PSt", ["step", "steps", "stripe", "stepple"]) == "steps"
    assert s.shortestCompletingWord("1s3 456", ["looks", "pest", "stew", "show"]) == "pest"
    assert s.shortestCompletingWord("Ah1", ["hah", "ah", "ha"]) == "ah"
    assert s.shortestCompletingWord("a", ["ba", "ca"]) == "ba"


# 752
def test_open_lock():
    s = sol("752-open-the-lock", "open-the-lock")
    assert s.openLock(["0201", "0101", "0102", "1212", "2002"], "0202") == 6
    assert s.openLock(["8888"], "0009") == 1
    assert s.openLock(["8887", "8889", "8878", "8898", "8788", "8988", "7888", "9888"], "8888") == -1
    assert s.openLock(["0000"], "8888") == -1
    assert s.openLock(["1000", "9000", "0100", "0900", "0010", "0090", "0001", "0009"], "5555") == -1


# 753
def valid_safe(out, n, k):
    return len(out) == k ** n + n - 1 and {
        "".join(p) for p in itertools.product("0123456789"[:k], repeat=n)
    } <= {out[i:i + n] for i in range(len(out) - n + 1)}


def test_crack_safe():
    s = sol("753-cracking-the-safe", "cracking-the-safe")
    for n in range(1, 5):
        for k in range(1, 8):
            if k ** n <= 4096:
                assert valid_safe(s.crackSafe(n, k), n, k), (n, k)
    assert valid_safe(s.crackSafe(4, 6), 4, 6)
    assert s.crackSafe(1, 2) in ("01", "10")


# 754
def bfs_reach(target):
    target = abs(target)
    seen = {(0, 0)}
    q = deque([(0, 0)])
    while q:
        pos, k = q.popleft()
        if pos == target:
            return k
        for nxt in (pos + k + 1, pos - k - 1):
            if (nxt, k + 1) not in seen and abs(nxt) <= target + 2 * (k + 2):
                seen.add((nxt, k + 1))
                q.append((nxt, k + 1))


def test_reach_number():
    s = sol("754-reach-a-number", "reach-a-number")
    assert s.reachNumber(2) == 3
    assert s.reachNumber(3) == 2
    assert s.reachNumber(-1) == 1
    for t in range(1, 25):
        assert s.reachNumber(t) == bfs_reach(t) == s.reachNumber(-t)
    assert s.reachNumber(10 ** 9) > 0
