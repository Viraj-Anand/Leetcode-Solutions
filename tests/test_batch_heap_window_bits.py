"""Tests for 191, 209, 227, 295, 380, 494, 647, 973."""

import random
from itertools import product

from helpers import load_solution


def test_number_of_1_bits():
    sol = load_solution("191-number-of-1-bits/number-of-1-bits.py")
    assert sol.hammingWeight(11) == 3
    assert sol.hammingWeight(128) == 1
    assert sol.hammingWeight(2147483645) == 30
    assert sol.hammingWeight(1) == 1
    rng = random.Random(191)
    for _ in range(200):
        n = rng.randint(1, 2**31 - 1)
        assert sol.hammingWeight(n) == bin(n).count("1")


def test_min_subarray_len():
    sol = load_solution("209-minimum-size-subarray-sum/minimum-size-subarray-sum.py")
    assert sol.minSubArrayLen(7, [2, 3, 1, 2, 4, 3]) == 2
    assert sol.minSubArrayLen(4, [1, 4, 4]) == 1
    assert sol.minSubArrayLen(11, [1] * 8) == 0
    rng = random.Random(209)
    for _ in range(200):
        nums = [rng.randint(1, 9) for _ in range(rng.randint(1, 12))]
        target = rng.randint(1, 60)
        want = min((j - i for i in range(len(nums)) for j in range(i + 1, len(nums) + 1)
                    if sum(nums[i:j]) >= target), default=0)
        assert sol.minSubArrayLen(target, nums) == want


def test_basic_calculator_ii():
    sol = load_solution("227-basic-calculator-ii/basic-calculator-ii.py")
    assert sol.calculate("3+2*2") == 7
    assert sol.calculate(" 3/2 ") == 1
    assert sol.calculate(" 3+5 / 2 ") == 5
    assert sol.calculate("42") == 42
    assert sol.calculate("1-1+1") == 1
    assert sol.calculate("0-2147483647") == -2147483647
    assert sol.calculate("14-3/2") == 13
    assert sol.calculate("1-5/2*3") == -5  # 5/2 = 2, 2*3 = 6
    rng = random.Random(227)
    for _ in range(300):
        toks = [str(rng.randint(0, 20))]
        for _ in range(rng.randint(0, 5)):
            toks += [rng.choice("+-*/"), str(rng.randint(1, 20))]
        expr = " ".join(toks)
        # reference: Python eval with // replaced by truncation is awkward, so only compare
        # when every operand of '/' keeps values non-negative (floor == trunc there)
        want = None
        try:
            want = eval(expr.replace("/", "//"))
        except ZeroDivisionError:
            continue
        if "-" in toks:
            # left-to-right terms can go negative only through '-' terms; a term itself is >= 0
            pass
        assert sol.calculate(expr) == want


def test_median_finder():
    cls = "295-find-median-from-data-stream/find-median-from-data-stream.py"
    mf = load_solution(cls, class_name="MedianFinder")
    mf.addNum(1)
    mf.addNum(2)
    assert mf.findMedian() == 1.5
    mf.addNum(3)
    assert mf.findMedian() == 2.0
    rng = random.Random(295)
    mf = load_solution(cls, class_name="MedianFinder")
    seen = []
    for _ in range(300):
        x = rng.randint(-100, 100)
        seen.append(x)
        mf.addNum(x)
        s = sorted(seen)
        n = len(s)
        want = s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
        assert mf.findMedian() == want


def test_randomized_set():
    path = "380-insert-delete-getrandom-o1/insert-delete-getrandom-o1.py"
    rs = load_solution(path, class_name="RandomizedSet")
    assert rs.insert(1) is True
    assert rs.remove(2) is False
    assert rs.insert(2) is True
    assert rs.getRandom() in (1, 2)
    assert rs.remove(1) is True
    assert rs.insert(2) is False
    assert rs.getRandom() == 2
    rng = random.Random(380)
    rs = load_solution(path, class_name="RandomizedSet")
    model = set()
    for _ in range(1000):
        v = rng.randint(0, 15)
        op = rng.choice("ird")
        if op == "i":
            assert rs.insert(v) == (v not in model)
            model.add(v)
        elif op == "r":
            assert rs.remove(v) == (v in model)
            model.discard(v)
        elif model:
            assert rs.getRandom() in model


def test_getrandom_covers_all():
    rs = load_solution("380-insert-delete-getrandom-o1/insert-delete-getrandom-o1.py", class_name="RandomizedSet")
    for v in (5, 6, 7):
        rs.insert(v)
    assert {rs.getRandom() for _ in range(200)} == {5, 6, 7}


def test_target_sum():
    sol = load_solution("494-target-sum/target-sum.py")
    assert sol.findTargetSumWays([1, 1, 1, 1, 1], 3) == 5
    assert sol.findTargetSumWays([1], 1) == 1
    assert sol.findTargetSumWays([1], 2) == 0
    assert sol.findTargetSumWays([0, 0, 0], 0) == 8
    rng = random.Random(494)
    for _ in range(100):
        nums = [rng.randint(0, 6) for _ in range(rng.randint(1, 8))]
        target = rng.randint(-15, 15)
        want = sum(1 for signs in product((1, -1), repeat=len(nums))
                   if sum(s * x for s, x in zip(signs, nums)) == target)
        assert sol.findTargetSumWays(nums, target) == want


def test_palindromic_substrings():
    sol = load_solution("647-palindromic-substrings/palindromic-substrings.py")
    assert sol.countSubstrings("abc") == 3
    assert sol.countSubstrings("aaa") == 6
    assert sol.countSubstrings("a") == 1
    rng = random.Random(647)
    for _ in range(100):
        s = "".join(rng.choice("ab") for _ in range(rng.randint(1, 14)))
        want = sum(1 for i in range(len(s)) for j in range(i + 1, len(s) + 1) if s[i:j] == s[i:j][::-1])
        assert sol.countSubstrings(s) == want


def test_k_closest():
    sol = load_solution("973-k-closest-points-to-origin/k-closest-points-to-origin.py")
    assert sol.kClosest([[1, 3], [-2, 2]], 1) == [[-2, 2]]
    got = sol.kClosest([[3, 3], [5, -1], [-2, 4]], 2)
    assert sorted(got) == [[-2, 4], [3, 3]]
    rng = random.Random(973)
    for _ in range(100):
        pts = [[rng.randint(-20, 20), rng.randint(-20, 20)] for _ in range(rng.randint(1, 15))]
        k = rng.randint(1, len(pts))
        d = lambda p: p[0] ** 2 + p[1] ** 2
        got = sol.kClosest(pts, k)
        assert len(got) == k
        assert sorted(map(d, got)) == sorted(map(d, pts))[:k]
