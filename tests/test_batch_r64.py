"""Tests for batch r64: 793, 794, 795, 796, 798, 799, 801, 802."""
import itertools
import random
from math import factorial

from helpers import load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_793_preimage_size_of_factorial_zeroes():
    s = sol("793-preimage-size-of-factorial-zeroes-function", "preimage-size-of-factorial-zeroes-function")
    assert s.preimageSizeFZF(0) == 5
    assert s.preimageSizeFZF(5) == 0
    assert s.preimageSizeFZF(3) == 5
    assert s.preimageSizeFZF(10**9) in (0, 5)
    counts = {}
    for x in range(1000):
        z = len(str(factorial(x))) - len(str(factorial(x)).rstrip("0"))
        counts[z] = counts.get(z, 0) + 1
    for k in range(0, 240):
        assert s.preimageSizeFZF(k) == counts.get(k, 0)


def _tic_valid(board):
    # brute force: BFS over legal game positions
    seen = set()
    start = "." * 9

    def win(b, p):
        L = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
        return any(all(b[i] == p for i in l) for l in L)

    stack = [(start, "X")]
    while stack:
        b, p = stack.pop()
        if b in seen:
            continue
        seen.add(b)
        if win(b, "X") or win(b, "O") or "." not in b:
            continue
        for i in range(9):
            if b[i] == ".":
                stack.append((b[:i] + p + b[i + 1:], "O" if p == "X" else "X"))
    return seen


def test_794_valid_tic_tac_toe_state():
    s = sol("794-valid-tic-tac-toe-state", "valid-tic-tac-toe-state")
    assert s.validTicTacToe(["O  ", "   ", "   "]) is False
    assert s.validTicTacToe(["XOX", " X ", "   "]) is False
    assert s.validTicTacToe(["XXX", "   ", "OOO"]) is False
    assert s.validTicTacToe(["XOX", "O O", "XOX"]) is True
    reachable = _tic_valid(None)
    for cells in itertools.product("XO.", repeat=9):
        b = "".join(cells)
        board = [b[0:3].replace(".", " "), b[3:6].replace(".", " "), b[6:9].replace(".", " ")]
        assert s.validTicTacToe(board) == (b in reachable), board


def test_795_number_of_subarrays_with_bounded_maximum():
    s = sol("795-number-of-subarrays-with-bounded-maximum", "number-of-subarrays-with-bounded-maximum")
    assert s.numSubarrayBoundedMax([2, 1, 4, 3], 2, 3) == 3
    assert s.numSubarrayBoundedMax([2, 9, 2, 5, 6], 2, 8) == 7
    rng = random.Random(795)
    for _ in range(300):
        n = rng.randint(1, 12)
        nums = [rng.randint(0, 10) for _ in range(n)]
        l = rng.randint(0, 10)
        r = rng.randint(l, 10)
        exp = sum(1 for i in range(n) for j in range(i, n) if l <= max(nums[i:j + 1]) <= r)
        assert s.numSubarrayBoundedMax(nums, l, r) == exp


def test_796_rotate_string():
    s = sol("796-rotate-string", "rotate-string")
    assert s.rotateString("abcde", "cdeab") is True
    assert s.rotateString("abcde", "abced") is False
    assert s.rotateString("a", "aa") is False
    rng = random.Random(796)
    for _ in range(300):
        a = "".join(rng.choice("ab") for _ in range(rng.randint(1, 8)))
        b = "".join(rng.choice("ab") for _ in range(rng.randint(1, 8)))
        exp = len(a) == len(b) and any(a[i:] + a[:i] == b for i in range(len(a)))
        assert s.rotateString(a, b) == exp


def test_798_smallest_rotation_with_highest_score():
    s = sol("798-smallest-rotation-with-highest-score", "smallest-rotation-with-highest-score")
    assert s.bestRotation([2, 3, 1, 4, 0]) == 3
    assert s.bestRotation([1, 3, 0, 2, 4]) == 0
    rng = random.Random(798)
    for _ in range(300):
        n = rng.randint(1, 10)
        nums = [rng.randint(0, n - 1) for _ in range(n)]
        best, bk = -1, 0
        for k in range(n):
            rot = nums[k:] + nums[:k]
            sc = sum(1 for i, v in enumerate(rot) if v <= i)
            if sc > best:
                best, bk = sc, k
        assert s.bestRotation(nums) == bk, nums


def test_799_champagne_tower():
    s = sol("799-champagne-tower", "champagne-tower")
    assert s.champagneTower(1, 1, 1) == 0
    assert abs(s.champagneTower(2, 1, 1) - 0.5) < 1e-9
    assert s.champagneTower(100000009, 33, 17) == 1
    assert s.champagneTower(0, 0, 0) == 0
    assert s.champagneTower(1, 0, 0) == 1
    # brute force simulation
    rng = random.Random(799)
    for _ in range(50):
        poured = rng.randint(0, 200)
        rows = [[float(poured)]]
        for r in range(12):
            nxt = [0.0] * (r + 2)
            for j, a in enumerate(rows[r]):
                o = max(0.0, (a - 1) / 2)
                nxt[j] += o
                nxt[j + 1] += o
            rows.append(nxt)
        qr = rng.randint(0, 10)
        qg = rng.randint(0, qr)
        assert abs(s.champagneTower(poured, qr, qg) - min(1.0, rows[qr][qg])) < 1e-9


def test_801_minimum_swaps_to_make_sequences_increasing():
    s = sol("801-minimum-swaps-to-make-sequences-increasing", "minimum-swaps-to-make-sequences-increasing")
    assert s.minSwap([1, 3, 5, 4], [1, 2, 3, 7]) == 1
    assert s.minSwap([0, 3, 5, 8, 9], [2, 1, 4, 6, 9]) == 1
    rng = random.Random(801)
    checked = 0
    while checked < 200:
        n = rng.randint(2, 8)
        a = [rng.randint(0, 12) for _ in range(n)]
        b = [rng.randint(0, 12) for _ in range(n)]
        best = None
        for mask in range(1 << n):
            x = [b[i] if mask >> i & 1 else a[i] for i in range(n)]
            y = [a[i] if mask >> i & 1 else b[i] for i in range(n)]
            if all(x[i] < x[i + 1] and y[i] < y[i + 1] for i in range(n - 1)):
                c = bin(mask).count("1")
                best = c if best is None else min(best, c)
        if best is None:
            continue
        checked += 1
        assert s.minSwap(a, b) == best


def test_802_find_eventual_safe_states():
    s = sol("802-find-eventual-safe-states", "find-eventual-safe-states")
    assert s.eventualSafeNodes([[1, 2], [2, 3], [5], [0], [5], [], []]) == [2, 4, 5, 6]
    assert s.eventualSafeNodes([[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []]) == [4]
    assert s.eventualSafeNodes([[0]]) == []
    rng = random.Random(802)
    for _ in range(200):
        n = rng.randint(1, 8)
        g = [sorted(rng.sample(range(n), rng.randint(0, min(n, 3)))) for _ in range(n)]
        # brute force: node is safe iff no cycle reachable from it
        def reach(u):
            seen, st = set(), list(g[u])
            while st:
                v = st.pop()
                if v not in seen:
                    seen.add(v)
                    st.extend(g[v])
            return seen
        exp = [u for u in range(n) if all(v not in reach(v) for v in reach(u) | {u})]
        assert s.eventualSafeNodes(g) == exp, g
