"""Tests for batch r87: 989, 990, 991, 992, 993, 995, 996 (986 already exists as 1028)."""
import itertools
import random

from helpers import build_tree, load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_add_to_array_form():
    s = sol("989-add-to-array-form-of-integer", "add-to-array-form-of-integer")
    assert s.addToArrayForm([1, 2, 0, 0], 34) == [1, 2, 3, 4]
    assert s.addToArrayForm([2, 7, 4], 181) == [4, 5, 5]
    assert s.addToArrayForm([2, 1, 5], 806) == [1, 0, 2, 1]
    assert s.addToArrayForm([9, 9, 9], 1) == [1, 0, 0, 0]
    assert s.addToArrayForm([0], 0) == [0]
    rnd = random.Random(1)
    for _ in range(200):
        num = [rnd.randint(0, 9) for _ in range(rnd.randint(1, 6))]
        num[0] = rnd.randint(1, 9) if len(num) > 1 else num[0]
        k = rnd.randint(0, 10**5)
        expected = [int(c) for c in str(int("".join(map(str, num))) + k)]
        assert s.addToArrayForm(num, k) == expected


def test_equality_equations():
    s = sol("990-satisfiability-of-equality-equations", "satisfiability-of-equality-equations")
    assert s.equationsPossible(["a==b", "b!=a"]) is False
    assert s.equationsPossible(["b==a", "a==b"]) is True
    assert s.equationsPossible(["a==b", "b==c", "a==c"]) is True
    assert s.equationsPossible(["a==b", "b!=c", "c==a"]) is False
    assert s.equationsPossible(["c==c", "b==d", "x!=z"]) is True
    assert s.equationsPossible(["a!=a"]) is False


def test_broken_calculator():
    s = sol("991-broken-calculator", "broken-calculator")
    assert s.brokenCalc(2, 3) == 2
    assert s.brokenCalc(5, 8) == 2
    assert s.brokenCalc(3, 10) == 3
    assert s.brokenCalc(1024, 1) == 1023
    assert s.brokenCalc(5, 5) == 0
    assert s.brokenCalc(1, 10**9) > 0


def test_broken_calculator_bfs():
    from collections import deque

    s = sol("991-broken-calculator", "broken-calculator")

    def bfs(a, b):
        seen = {a: 0}
        q = deque([a])
        while q:
            x = q.popleft()
            if x == b:
                return seen[x]
            for y in (x * 2, x - 1):
                if 0 < y <= 2 * max(a, b) and y not in seen:
                    seen[y] = seen[x] + 1
                    q.append(y)

    for a in range(1, 20):
        for b in range(1, 40):
            assert s.brokenCalc(a, b) == bfs(a, b)


def test_subarrays_k_distinct():
    s = sol("992-subarrays-with-k-different-integers", "subarrays-with-k-different-integers")
    assert s.subarraysWithKDistinct([1, 2, 1, 2, 3], 2) == 7
    assert s.subarraysWithKDistinct([1, 2, 1, 3, 4], 3) == 3
    rnd = random.Random(2)
    for _ in range(300):
        n = rnd.randint(1, 12)
        nums = [rnd.randint(1, min(n, 4)) for _ in range(n)]
        k = rnd.randint(1, n)
        expected = sum(
            1
            for i in range(n)
            for j in range(i, n)
            if len(set(nums[i : j + 1])) == k
        )
        assert s.subarraysWithKDistinct(nums, k) == expected


def test_cousins():
    s = sol("993-cousins-in-binary-tree", "cousins-in-binary-tree")
    assert s.isCousins(build_tree([1, 2, 3, 4]), 4, 3) is False
    assert s.isCousins(build_tree([1, 2, 3, None, 4, None, 5]), 5, 4) is True
    assert s.isCousins(build_tree([1, 2, 3, None, 4]), 2, 3) is False
    assert s.isCousins(build_tree([1, 2, 3, 4, 5, 6, 7]), 4, 5) is False
    assert s.isCousins(build_tree([1, 2, 3, 4, 5, 6, 7]), 4, 6) is True


def test_min_k_bit_flips():
    s = sol("995-minimum-number-of-k-consecutive-bit-flips", "minimum-number-of-k-consecutive-bit-flips")
    assert s.minKBitFlips([0, 1, 0], 1) == 2
    assert s.minKBitFlips([1, 1, 0], 2) == -1
    assert s.minKBitFlips([0, 0, 0, 1, 0, 1, 1, 0], 3) == 3
    assert s.minKBitFlips([1, 1, 1], 2) == 0
    rnd = random.Random(3)
    for _ in range(200):
        n = rnd.randint(1, 10)
        nums = [rnd.randint(0, 1) for _ in range(n)]
        k = rnd.randint(1, n)
        best = -1
        for mask in range(1 << (n - k + 1)):
            arr = nums[:]
            cnt = 0
            for i in range(n - k + 1):
                if mask >> i & 1:
                    cnt += 1
                    for j in range(i, i + k):
                        arr[j] ^= 1
            if all(arr) and (best == -1 or cnt < best):
                best = cnt
        assert s.minKBitFlips(nums, k) == best


def test_squareful():
    s = sol("996-number-of-squareful-arrays", "number-of-squareful-arrays")
    assert s.numSquarefulPerms([1, 17, 8]) == 2
    assert s.numSquarefulPerms([2, 2, 2]) == 1
    assert s.numSquarefulPerms([0]) == 1
    rnd = random.Random(4)
    sq = lambda v: int(v**0.5 + 0.5) ** 2 == v
    for _ in range(100):
        nums = [rnd.randint(0, 17) for _ in range(rnd.randint(1, 7))]
        expected = sum(
            all(sq(p[i] + p[i + 1]) for i in range(len(p) - 1))
            for p in set(itertools.permutations(nums))
        )
        assert s.numSquarefulPerms(nums) == expected
