"""Tests for 10, 16, 18, 27, 28, 31, 34, 45."""
import itertools
import random
import re

from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_regex_matching_examples():
    s = _sol("10-regular-expression-matching", "regular-expression-matching")
    assert s.isMatch("aa", "a") is False
    assert s.isMatch("aa", "a*") is True
    assert s.isMatch("ab", ".*") is True
    assert s.isMatch("aab", "c*a*b") is True
    assert s.isMatch("mississippi", "mis*is*p*.") is False


def test_regex_matching_vs_re():
    s = _sol("10-regular-expression-matching", "regular-expression-matching")
    rng = random.Random(10)
    for _ in range(400):
        text = "".join(rng.choice("ab") for _ in range(rng.randint(1, 7)))
        pat = ""
        for _ in range(rng.randint(1, 5)):
            pat += rng.choice("ab.") + rng.choice(["", "*"])
        assert s.isMatch(text, pat) == bool(re.fullmatch(pat, text)), (text, pat)


def test_three_sum_closest():
    s = _sol("16-3sum-closest", "3sum-closest")
    assert s.threeSumClosest([-1, 2, 1, -4], 1) == 2
    assert s.threeSumClosest([0, 0, 0], 1) == 0
    rng = random.Random(16)
    for _ in range(300):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(3, 9))]
        target = rng.randint(-60, 60)
        got = s.threeSumClosest(list(nums), target)
        best = min(abs(sum(c) - target) for c in itertools.combinations(nums, 3))
        assert abs(got - target) == best, (nums, target)


def test_four_sum():
    s = _sol("18-4sum", "4sum")
    norm = lambda r: sorted(sorted(q) for q in r)  # noqa: E731
    assert norm(s.fourSum([1, 0, -1, 0, -2, 2], 0)) == [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
    assert s.fourSum([2, 2, 2, 2, 2], 8) == [[2, 2, 2, 2]]
    assert s.fourSum([1, 2], 3) == []
    rng = random.Random(18)
    for _ in range(200):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(0, 10))]
        target = rng.randint(-8, 8)
        expect = sorted({tuple(sorted(c)) for c in itertools.combinations(nums, 4) if sum(c) == target})
        got = s.fourSum(list(nums), target)
        assert len(got) == len(expect), (nums, target)  # no duplicate quadruplets
        assert sorted(tuple(sorted(q)) for q in got) == expect, (nums, target)


def test_remove_element():
    s = _sol("27-remove-element", "remove-element")
    nums = [3, 2, 2, 3]
    k = s.removeElement(nums, 3)
    assert k == 2 and sorted(nums[:k]) == [2, 2]
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    k = s.removeElement(nums, 2)
    assert k == 5 and sorted(nums[:k]) == [0, 0, 1, 3, 4]
    assert s.removeElement([], 1) == 0
    rng = random.Random(27)
    for _ in range(200):
        nums = [rng.randint(0, 4) for _ in range(rng.randint(0, 10))]
        val = rng.randint(0, 4)
        expect = sorted(x for x in nums if x != val)
        k = s.removeElement(nums, val)
        assert k == len(expect) and sorted(nums[:k]) == expect


def test_str_str():
    s = _sol("28-find-the-index-of-the-first-occurrence-in-a-string", "find-the-index-of-the-first-occurrence-in-a-string")
    assert s.strStr("sadbutsad", "sad") == 0
    assert s.strStr("leetcode", "leeto") == -1
    assert s.strStr("a", "a") == 0
    assert s.strStr("a", "aa") == -1
    rng = random.Random(28)
    for _ in range(500):
        hay = "".join(rng.choice("ab") for _ in range(rng.randint(1, 14)))
        need = "".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))
        assert s.strStr(hay, need) == hay.find(need), (hay, need)


def test_next_permutation():
    s = _sol("31-next-permutation", "next-permutation")
    for before, after in [([1, 2, 3], [1, 3, 2]), ([3, 2, 1], [1, 2, 3]), ([1, 1, 5], [1, 5, 1]), ([1], [1])]:
        nums = list(before)
        assert s.nextPermutation(nums) is None
        assert nums == after
    rng = random.Random(31)
    for _ in range(200):
        nums = [rng.randint(0, 3) for _ in range(rng.randint(1, 6))]
        perms = sorted(set(itertools.permutations(nums)))
        idx = perms.index(tuple(nums))
        expect = list(perms[(idx + 1) % len(perms)])
        s.nextPermutation(nums)
        assert nums == expect


def test_search_range():
    s = _sol("34-find-first-and-last-position-of-element-in-sorted-array",
             "find-first-and-last-position-of-element-in-sorted-array")
    assert s.searchRange([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert s.searchRange([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert s.searchRange([], 0) == [-1, -1]
    assert s.searchRange([1], 1) == [0, 0]
    rng = random.Random(34)
    for _ in range(300):
        nums = sorted(rng.randint(0, 6) for _ in range(rng.randint(0, 12)))
        t = rng.randint(-1, 7)
        idx = [i for i, x in enumerate(nums) if x == t]
        assert s.searchRange(nums, t) == ([idx[0], idx[-1]] if idx else [-1, -1])


def test_jump_game_ii():
    s = _sol("45-jump-game-ii", "jump-game-ii")
    assert s.jump([2, 3, 1, 1, 4]) == 2
    assert s.jump([2, 3, 0, 1, 4]) == 2
    assert s.jump([0]) == 0
    assert s.jump([1, 1, 1, 1]) == 3
    rng = random.Random(45)
    for _ in range(300):
        n = rng.randint(1, 10)
        nums = [rng.randint(1, 4) for _ in range(n - 1)] + [0]  # always reachable
        dp = [float("inf")] * n
        dp[0] = 0
        for i in range(n):
            for j in range(i + 1, min(n, i + nums[i] + 1)):
                dp[j] = min(dp[j], dp[i] + 1)
        assert s.jump(nums) == dp[-1], nums
