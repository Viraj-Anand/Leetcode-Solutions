"""Tests for 845-851 (852 already lives in 882-peak-index-in-a-mountain-array)."""
import random
from collections import Counter
from itertools import product

from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_845():
    s = _sol("845-longest-mountain-in-array", "longest-mountain-in-array")
    assert s.longestMountain([2, 1, 4, 7, 3, 2, 5]) == 5
    assert s.longestMountain([2, 2, 2]) == 0
    assert s.longestMountain([1]) == 0
    assert s.longestMountain([0, 1, 2, 3]) == 0

    def brute(a):
        best = 0
        for i in range(len(a)):
            for j in range(i + 2, len(a)):
                seg = a[i:j + 1]
                k = seg.index(max(seg))
                if 0 < k < len(seg) - 1 and all(seg[t] < seg[t + 1] for t in range(k)) \
                        and all(seg[t] > seg[t + 1] for t in range(k, len(seg) - 1)):
                    best = max(best, len(seg))
        return best

    rng = random.Random(845)
    for _ in range(300):
        a = [rng.randint(0, 4) for _ in range(rng.randint(1, 12))]
        assert s.longestMountain(a) == brute(a), a


def test_846():
    s = _sol("846-hand-of-straights", "hand-of-straights")
    assert s.isNStraightHand([1, 2, 3, 6, 2, 3, 4, 7, 8], 3) is True
    assert s.isNStraightHand([1, 2, 3, 4, 5], 4) is False
    assert s.isNStraightHand([1, 1, 2, 2, 3, 3], 3) is True
    assert s.isNStraightHand([1, 2, 4], 1) is True

    def brute(hand, g):
        hand = sorted(hand)
        if not hand:
            return True
        if len(hand) % g:
            return False
        first = hand[0]
        rest = list(hand)
        for c in range(first, first + g):
            if c not in rest:
                return False
            rest.remove(c)
        return brute(rest, g)

    rng = random.Random(846)
    for _ in range(300):
        g = rng.randint(1, 4)
        hand = [rng.randint(0, 6) for _ in range(rng.randint(1, 12))]
        assert s.isNStraightHand(hand, min(g, len(hand))) == brute(hand, min(g, len(hand)))


def test_847():
    s = _sol("847-shortest-path-visiting-all-nodes", "shortest-path-visiting-all-nodes")
    assert s.shortestPathLength([[1, 2, 3], [0], [0], [0]]) == 4
    assert s.shortestPathLength([[1], [0, 2, 4], [1, 3, 4], [2], [1, 2]]) == 4
    assert s.shortestPathLength([[]]) == 0

    def brute(g):
        n = len(g)
        # all-pairs shortest paths then best Hamiltonian order over the metric closure
        INF = 10**9
        d = [[0 if i == j else (1 if j in g[i] else INF) for j in range(n)] for i in range(n)]
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    d[i][j] = min(d[i][j], d[i][k] + d[k][j])
        from itertools import permutations
        return min(sum(d[p[i]][p[i + 1]] for i in range(n - 1)) for p in permutations(range(n)))

    rng = random.Random(847)
    for _ in range(100):
        n = rng.randint(1, 6)
        adj = [set() for _ in range(n)]
        for v in range(1, n):  # random tree keeps it connected
            u = rng.randrange(v)
            adj[u].add(v)
            adj[v].add(u)
        for _ in range(rng.randint(0, 3)):
            u, v = rng.randrange(n), rng.randrange(n)
            if u != v:
                adj[u].add(v)
                adj[v].add(u)
        g = [sorted(a) for a in adj]
        assert s.shortestPathLength(g) == brute(g), g


def test_848():
    s = _sol("848-shifting-letters", "shifting-letters")
    assert s.shiftingLetters("abc", [3, 5, 9]) == "rpl"
    assert s.shiftingLetters("aaa", [1, 2, 3]) == "gfd"
    assert s.shiftingLetters("z", [1]) == "a"
    assert s.shiftingLetters("a", [10**9]) == chr((10**9) % 26 + 97)

    rng = random.Random(848)
    for _ in range(200):
        n = rng.randint(1, 8)
        st = "".join(rng.choice("abcxyz") for _ in range(n))
        sh = [rng.randint(0, 60) for _ in range(n)]
        out = list(st)
        for i, x in enumerate(sh):
            for j in range(i + 1):
                out[j] = chr((ord(out[j]) - 97 + x) % 26 + 97)
        assert s.shiftingLetters(st, sh) == "".join(out)


def test_849():
    s = _sol("849-maximize-distance-to-closest-person", "maximize-distance-to-closest-person")
    assert s.maxDistToClosest([1, 0, 0, 0, 1, 0, 1]) == 2
    assert s.maxDistToClosest([1, 0, 0, 0]) == 3
    assert s.maxDistToClosest([0, 1]) == 1

    def brute(seats):
        people = [i for i, v in enumerate(seats) if v]
        return max(min(abs(i - p) for p in people) for i, v in enumerate(seats) if not v)

    rng = random.Random(849)
    for _ in range(300):
        n = rng.randint(2, 12)
        seats = [rng.randint(0, 1) for _ in range(n)]
        if 1 not in seats or 0 not in seats:
            continue
        assert s.maxDistToClosest(seats) == brute(seats), seats


def test_850():
    s = _sol("850-rectangle-area-ii", "rectangle-area-ii")
    assert s.rectangleArea([[0, 0, 2, 2], [1, 0, 2, 3], [1, 0, 3, 1]]) == 6
    assert s.rectangleArea([[0, 0, 1000000000, 1000000000]]) == 49
    assert s.rectangleArea([[0, 0, 1, 1], [2, 2, 3, 3]]) == 2

    rng = random.Random(850)
    for _ in range(200):
        rects = []
        for _ in range(rng.randint(1, 5)):
            x1, y1 = rng.randint(0, 7), rng.randint(0, 7)
            rects.append([x1, y1, x1 + rng.randint(1, 4), y1 + rng.randint(1, 4)])
        cells = {(x, y) for a, b, c, d in rects for x in range(a, c) for y in range(b, d)}
        assert s.rectangleArea(rects) == len(cells) % (10**9 + 7), rects


def test_851():
    s = _sol("851-loud-and-rich", "loud-and-rich")
    assert s.loudAndRich([[1, 0], [2, 1], [3, 1], [3, 7], [4, 3], [5, 3], [6, 3]],
                         [3, 2, 5, 4, 6, 1, 7, 0]) == [5, 5, 2, 5, 4, 5, 6, 7]
    assert s.loudAndRich([], [0]) == [0]

    rng = random.Random(851)
    for _ in range(200):
        n = rng.randint(1, 7)
        order = list(range(n))
        rng.shuffle(order)  # order[0] richest; edges only go from richer to poorer
        richer = [[order[i], order[j]] for i in range(n) for j in range(i + 1, n) if rng.random() < 0.3]
        quiet = list(range(n))
        rng.shuffle(quiet)
        # brute force: transitive closure
        reach = [[i == j for j in range(n)] for i in range(n)]  # reach[a][b]: a >= b in money
        for a, b in richer:
            reach[a][b] = True
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if reach[i][k] and reach[k][j]:
                        reach[i][j] = True
        exp = [min((a for a in range(n) if reach[a][x]), key=lambda a: quiet[a]) for x in range(n)]
        assert s.loudAndRich(richer, quiet) == exp
