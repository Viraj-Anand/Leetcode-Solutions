"""Tests for batch r74: 879, 880, 881, 883, 884, 885, 887.

876 (Middle of the Linked List) already lives in 908-middle-of-the-linked-list.
"""
import itertools
import random
from collections import Counter
from functools import lru_cache

from helpers import load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


# ---------- 879 Profitable Schemes ----------
def _schemes_brute(n, minProfit, group, profit):
    cnt = 0
    for mask in range(1 << len(group)):
        g = p = 0
        for i in range(len(group)):
            if mask >> i & 1:
                g += group[i]
                p += profit[i]
        if g <= n and p >= minProfit:
            cnt += 1
    return cnt % (10**9 + 7)


def test_879_profitable_schemes():
    s = sol("879-profitable-schemes", "profitable-schemes")
    assert s.profitableSchemes(5, 3, [2, 2], [2, 3]) == 2
    assert s.profitableSchemes(10, 5, [2, 3, 5], [6, 7, 8]) == 7
    rng = random.Random(879)
    for _ in range(150):
        k = rng.randint(1, 9)
        n = rng.randint(1, 12)
        mp = rng.randint(0, 10)
        group = [rng.randint(1, 6) for _ in range(k)]
        profit = [rng.randint(0, 6) for _ in range(k)]
        assert s.profitableSchemes(n, mp, group, profit) == _schemes_brute(n, mp, group, profit)


def test_879_large_modulo():
    s = sol("879-profitable-schemes", "profitable-schemes")
    assert s.profitableSchemes(100, 0, [1] * 100, [0] * 100) == pow(2, 100, 10**9 + 7)


# ---------- 880 Decoded String at Index ----------
def _decode_brute(s, k):
    tape = ""
    for c in s:
        tape = tape * int(c) if c.isdigit() else tape + c
    return tape[k - 1]


def test_880_decoded_string_at_index():
    s = sol("880-decoded-string-at-index", "decoded-string-at-index")
    assert s.decodeAtIndex("leet2code3", 10) == "o"
    assert s.decodeAtIndex("ha22", 5) == "h"
    assert s.decodeAtIndex("a2345678999999999999999", 1) == "a"
    rng = random.Random(880)
    for _ in range(300):
        enc = rng.choice("abc")
        for _ in range(rng.randint(1, 6)):
            enc += rng.choice("abcde23")
        total = 0
        for c in enc:
            total = total * int(c) if c.isdigit() else total + 1
        if total > 5000:
            continue
        k = rng.randint(1, total)
        assert s.decodeAtIndex(enc, k) == _decode_brute(enc, k)


# ---------- 881 Boats to Save People ----------
def _boats_brute(people, limit):
    @lru_cache(None)
    def go(mask):
        if mask == 0:
            return 0
        i = (mask & -mask).bit_length() - 1
        rest = mask & ~(1 << i)
        best = 1 + go(rest)
        for j in range(len(people)):
            if rest >> j & 1 and people[i] + people[j] <= limit:
                best = min(best, 1 + go(rest & ~(1 << j)))
        return best

    return go((1 << len(people)) - 1)


def test_881_boats_to_save_people():
    s = sol("881-boats-to-save-people", "boats-to-save-people")
    assert s.numRescueBoats([1, 2], 3) == 1
    assert s.numRescueBoats([3, 2, 2, 1], 3) == 3
    assert s.numRescueBoats([3, 5, 3, 4], 5) == 4
    rng = random.Random(881)
    for _ in range(200):
        limit = rng.randint(1, 15)
        people = [rng.randint(1, limit) for _ in range(rng.randint(1, 9))]
        assert s.numRescueBoats(list(people), limit) == _boats_brute(tuple(people), limit)


# ---------- 883 Projection Area of 3D Shapes ----------
def test_883_projection_area():
    s = sol("883-projection-area-of-3d-shapes", "projection-area-of-3d-shapes")
    assert s.projectionArea([[1, 2], [3, 4]]) == 17
    assert s.projectionArea([[2]]) == 5
    assert s.projectionArea([[1, 0], [0, 2]]) == 8
    assert s.projectionArea([[0]]) == 0
    rng = random.Random(883)
    for _ in range(100):
        n = rng.randint(1, 6)
        g = [[rng.randint(0, 5) for _ in range(n)] for _ in range(n)]
        xy = {(i, j) for i in range(n) for j in range(n) if g[i][j]}
        yz = {(i, h) for i in range(n) for j in range(n) for h in range(g[i][j])}
        zx = {(j, h) for i in range(n) for j in range(n) for h in range(g[i][j])}
        assert s.projectionArea(g) == len(xy) + len(yz) + len(zx)


# ---------- 884 Uncommon Words from Two Sentences ----------
def test_884_uncommon_words():
    s = sol("884-uncommon-words-from-two-sentences", "uncommon-words-from-two-sentences")
    assert sorted(s.uncommonFromSentences("this apple is sweet", "this apple is sour")) == ["sour", "sweet"]
    assert s.uncommonFromSentences("apple apple", "banana") == ["banana"]
    assert s.uncommonFromSentences("a a", "a") == []
    rng = random.Random(884)
    for _ in range(200):
        a = " ".join(rng.choice("abcdef") for _ in range(rng.randint(1, 8)))
        b = " ".join(rng.choice("abcdef") for _ in range(rng.randint(1, 8)))
        want = sorted(
            w for w in set(a.split()) | set(b.split())
            if (a.split().count(w) == 1 and w not in b.split())
            or (b.split().count(w) == 1 and w not in a.split())
        )
        assert sorted(s.uncommonFromSentences(a, b)) == want


# ---------- 885 Spiral Matrix III ----------
def test_885_spiral_matrix_iii():
    s = sol("885-spiral-matrix-iii", "spiral-matrix-iii")
    assert s.spiralMatrixIII(1, 4, 0, 0) == [[0, 0], [0, 1], [0, 2], [0, 3]]
    assert s.spiralMatrixIII(5, 6, 1, 4) == [
        [1, 4], [1, 5], [2, 5], [2, 4], [2, 3], [1, 3], [0, 3], [0, 4], [0, 5], [3, 5],
        [3, 4], [3, 3], [3, 2], [2, 2], [1, 2], [0, 2], [4, 5], [4, 4], [4, 3], [4, 2],
        [4, 1], [3, 1], [2, 1], [1, 1], [0, 1], [4, 0], [3, 0], [2, 0], [1, 0], [0, 0],
    ]
    rng = random.Random(885)
    for _ in range(100):
        r, c = rng.randint(1, 8), rng.randint(1, 8)
        rs, cs = rng.randrange(r), rng.randrange(c)
        out = s.spiralMatrixIII(r, c, rs, cs)
        assert out[0] == [rs, cs]
        assert len(out) == r * c
        assert sorted(map(tuple, out)) == sorted(itertools.product(range(r), range(c)))


# ---------- 887 Super Egg Drop ----------
def _egg_brute(k, n):
    @lru_cache(None)
    def go(e, f):
        if f == 0:
            return 0
        if e == 1:
            return f
        return 1 + min(max(go(e - 1, x - 1), go(e, f - x)) for x in range(1, f + 1))

    return go(k, n)


def test_887_super_egg_drop():
    s = sol("887-super-egg-drop", "super-egg-drop")
    assert s.superEggDrop(1, 2) == 2
    assert s.superEggDrop(2, 6) == 3
    assert s.superEggDrop(3, 14) == 4
    assert s.superEggDrop(1, 1) == 1
    for k in range(1, 6):
        for n in range(1, 40):
            assert s.superEggDrop(k, n) == _egg_brute(k, n)


def test_887_large():
    s = sol("887-super-egg-drop", "super-egg-drop")
    assert s.superEggDrop(100, 10000) == 14
    assert s.superEggDrop(2, 10000) == 141


# ---------- 876 (already present as folder 908) ----------
def test_876_middle_of_linked_list_existing_folder():
    from helpers import ListNode  # noqa: F401
    s = sol("908-middle-of-the-linked-list", "middle-of-the-linked-list")
    import helpers
    head = None
    for v in reversed([1, 2, 3, 4, 5]):
        head = helpers.ListNode(v, head)
    assert s.middleNode(head).val == 3
