"""Tests for batch r63: 773, 775, 786, 787, 788, 790, 791, 792."""
import random
from collections import Counter, deque
from fractions import Fraction

from helpers import load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_773_sliding_puzzle():
    s = sol("773-sliding-puzzle", "sliding-puzzle")
    assert s.slidingPuzzle([[1, 2, 3], [4, 0, 5]]) == 1
    assert s.slidingPuzzle([[1, 2, 3], [5, 4, 0]]) == -1
    assert s.slidingPuzzle([[4, 1, 2], [5, 0, 3]]) == 5
    assert s.slidingPuzzle([[1, 2, 3], [4, 5, 0]]) == 0


def test_775_global_and_local_inversions():
    s = sol("775-global-and-local-inversions", "global-and-local-inversions")
    assert s.isIdealPermutation([1, 0, 2]) is True
    assert s.isIdealPermutation([1, 2, 0]) is False
    assert s.isIdealPermutation([0]) is True
    rng = random.Random(775)
    for _ in range(200):
        n = rng.randint(1, 7)
        p = list(range(n))
        rng.shuffle(p)
        g = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        loc = sum(p[i] > p[i + 1] for i in range(n - 1))
        assert s.isIdealPermutation(p) == (g == loc)


def test_786_k_th_smallest_prime_fraction():
    s = sol("786-k-th-smallest-prime-fraction", "k-th-smallest-prime-fraction")
    assert s.kthSmallestPrimeFraction([1, 2, 3, 5], 3) == [2, 5]
    assert s.kthSmallestPrimeFraction([1, 7], 1) == [1, 7]
    arr = [1, 2, 3, 5, 7, 11, 13]
    fr = sorted((Fraction(arr[i], arr[j]), arr[i], arr[j]) for i in range(len(arr)) for j in range(i + 1, len(arr)))
    for k in range(1, len(fr) + 1):
        assert s.kthSmallestPrimeFraction(arr, k) == [fr[k - 1][1], fr[k - 1][2]]


def _dijkstra_cheapest(n, flights, src, dst, k):
    best = {}
    q = deque([(src, 0, 0)])
    ans = None
    while q:
        u, cost, stops = q.popleft()
        if u == dst:
            ans = cost if ans is None else min(ans, cost)
            continue
        if stops > k:
            continue
        for a, b, w in flights:
            if a == u:
                q.append((b, cost + w, stops + 1))
    return -1 if ans is None else ans


def test_787_cheapest_flights_within_k_stops():
    s = sol("787-cheapest-flights-within-k-stops", "cheapest-flights-within-k-stops")
    f = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    assert s.findCheapestPrice(4, f, 0, 3, 1) == 700
    f = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    assert s.findCheapestPrice(3, f, 0, 2, 1) == 200
    assert s.findCheapestPrice(3, f, 0, 2, 0) == 500
    assert s.findCheapestPrice(3, [[0, 1, 5]], 0, 2, 2) == -1
    rng = random.Random(787)
    for _ in range(100):
        n = rng.randint(2, 5)
        fl = [[a, b, rng.randint(1, 9)] for a in range(n) for b in range(n) if a != b and rng.random() < 0.4]
        src, dst = rng.sample(range(n), 2)
        k = rng.randint(0, 3)
        assert s.findCheapestPrice(n, fl, src, dst, k) == _dijkstra_cheapest(n, fl, src, dst, k)


def test_788_rotated_digits():
    s = sol("788-rotated-digits", "rotated-digits")
    assert s.rotatedDigits(10) == 4
    assert s.rotatedDigits(1) == 0
    assert s.rotatedDigits(2) == 1
    assert s.rotatedDigits(857) == 247

    def good(x):
        m = {"0": "0", "1": "1", "8": "8", "2": "5", "5": "2", "6": "9", "9": "6"}
        t = str(x)
        return all(c in m for c in t) and "".join(m[c] for c in t) != t

    assert s.rotatedDigits(10000) == sum(good(x) for x in range(1, 10001))


def test_790_domino_and_tromino_tiling():
    s = sol("790-domino-and-tromino-tiling", "domino-and-tromino-tiling")
    assert [s.numTilings(n) for n in range(1, 8)] == [1, 2, 5, 11, 24, 53, 117]
    assert s.numTilings(1000) == _tilings_dp(1000)


def _tilings_dp(n):
    # independent form: f(n) = f(n-1) + f(n-2) + 2 * sum(f(0..n-3))
    MOD = 10**9 + 7
    f = [1, 1, 2]
    for i in range(3, n + 1):
        f.append((f[i - 1] + f[i - 2] + 2 * sum(f[: i - 2])) % MOD)
    return f[n]


def test_791_custom_sort_string():
    s = sol("791-custom-sort-string", "custom-sort-string")
    assert s.customSortString("cba", "abcd") in ("cbad", "dcba", "cdba", "cbda")
    r = s.customSortString("bcafg", "abcd")
    assert Counter(r) == Counter("abcd") and r.index("b") < r.index("c") < r.index("a")
    assert s.customSortString("a", "") == ""
    rng = random.Random(791)
    for _ in range(100):
        order = "".join(rng.sample("abcdefg", rng.randint(1, 7)))
        t = "".join(rng.choice("abcdefghi") for _ in range(rng.randint(0, 12)))
        r = s.customSortString(order, t)
        assert Counter(r) == Counter(t)
        pos = [order.index(c) for c in r if c in order]
        assert pos == sorted(pos)


def test_792_number_of_matching_subsequences():
    s = sol("792-number-of-matching-subsequences", "number-of-matching-subsequences")
    assert s.numMatchingSubseq("abcde", ["a", "bb", "acd", "ace"]) == 3
    assert s.numMatchingSubseq("dsahjpjauf", ["ahjpjau", "ja", "ahbwzgqnuk", "tnmlanowax"]) == 2
    assert s.numMatchingSubseq("abc", ["a", "a", "a"]) == 3

    def is_sub(w, t):
        it = iter(t)
        return all(c in it for c in w)

    rng = random.Random(792)
    for _ in range(200):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))
        ws = ["".join(rng.choice("abc") for _ in range(rng.randint(1, 5))) for _ in range(6)]
        assert s.numMatchingSubseq(t, ws) == sum(is_sub(w, t) for w in ws)
