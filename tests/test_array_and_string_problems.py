import random
from functools import lru_cache

from helpers import load_solution

TWO_SUM = "1-two-sum/two-sum.py"
BEST_TIME = "121-best-time-to-buy-and-sell-stock/best-time-to-buy-and-sell-stock.py"
LONGEST_CONSEC = "128-longest-consecutive-sequence/longest-consecutive-sequence.py"
SINGLE_NUMBER = "136-single-number/single-number.py"
INTERVALS = "1028-interval-list-intersections/interval-list-intersections.py"
LCS = "1250-longest-common-subsequence/longest-common-subsequence.py"
WORD_BREAK = "139-word-break/word-break.py"


# ---------- 1. Two Sum ----------

def test_two_sum_examples():
    s = load_solution(TWO_SUM)
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert sorted(s.twoSum([3, 2, 4], 6)) == [1, 2]
    assert sorted(s.twoSum([3, 3], 6)) == [0, 1]


def test_two_sum_zeros_and_negatives():
    s = load_solution(TWO_SUM)
    assert sorted(s.twoSum([0, 4, 3, 0], 0)) == [0, 3]
    assert sorted(s.twoSum([-1, -2, -3, -4], -6)) == [1, 3]


def test_two_sum_random_against_bruteforce():
    s = load_solution(TWO_SUM)
    rng = random.Random(1)
    for _ in range(500):
        nums = [rng.randint(-15, 15) for _ in range(rng.randint(2, 12))]
        target = rng.randint(-30, 30)
        pairs = [(i, j) for i in range(len(nums)) for j in range(i + 1, len(nums))
                 if nums[i] + nums[j] == target]
        got = s.twoSum(nums, target)
        if pairs:
            assert len(got) == 2 and got[0] != got[1]
            assert nums[got[0]] + nums[got[1]] == target
        else:
            assert got == []


# ---------- 121. Best Time to Buy and Sell Stock ----------

def test_best_time_examples():
    s = load_solution(BEST_TIME)
    assert s.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert s.maxProfit([7, 6, 4, 3, 1]) == 0
    assert s.maxProfit([2, 4, 1]) == 2
    assert s.maxProfit([1]) == 0


# ---------- 128. Longest Consecutive Sequence ----------

def test_longest_consecutive_examples():
    s = load_solution(LONGEST_CONSEC)
    assert s.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4
    assert s.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert s.longestConsecutive([]) == 0
    assert s.longestConsecutive([1, 1, 1]) == 1


def test_longest_consecutive_random_against_sorting():
    s = load_solution(LONGEST_CONSEC)
    rng = random.Random(2)
    for _ in range(300):
        nums = [rng.randint(-30, 30) for _ in range(rng.randint(0, 40))]
        best, run, prev = 0, 0, None
        for v in sorted(set(nums)):
            run = run + 1 if prev is not None and v == prev + 1 else 1
            best = max(best, run)
            prev = v
        assert s.longestConsecutive(nums) == best


# ---------- 136. Single Number ----------

def test_single_number():
    s = load_solution(SINGLE_NUMBER)
    assert s.singleNumber([2, 2, 1]) == 1
    assert s.singleNumber([4, 1, 2, 1, 2]) == 4
    assert s.singleNumber([1]) == 1
    assert s.singleNumber([-5, 3, 3]) == -5


# ---------- 1028. Interval List Intersections ----------

def test_interval_examples():
    s = load_solution(INTERVALS)
    first = [[0, 2], [5, 10], [13, 23], [24, 25]]
    second = [[1, 5], [8, 12], [15, 24], [25, 26]]
    assert s.intervalIntersection(first, second) == [
        [1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]
    assert s.intervalIntersection([[1, 3], [5, 9]], []) == []
    assert s.intervalIntersection([], [[1, 3]]) == []


def test_interval_random_against_bruteforce():
    s = load_solution(INTERVALS)
    rng = random.Random(3)

    def disjoint_sorted(count):
        out, x = [], 0
        for _ in range(count):
            x += rng.randint(0, 4)
            length = rng.randint(0, 4)
            out.append([x, x + length])
            x += length + 1
        return out

    for _ in range(300):
        a, b = disjoint_sorted(rng.randint(0, 6)), disjoint_sorted(rng.randint(0, 6))
        expected = sorted([max(p[0], q[0]), min(p[1], q[1])]
                          for p in a for q in b if max(p[0], q[0]) <= min(p[1], q[1]))
        assert s.intervalIntersection(a, b) == expected


# ---------- 1250. Longest Common Subsequence ----------

def test_lcs_examples():
    s = load_solution(LCS)
    assert s.longestCommonSubsequence("abcde", "ace") == 3
    assert s.longestCommonSubsequence("abc", "abc") == 3
    assert s.longestCommonSubsequence("abc", "def") == 0
    assert s.longestCommonSubsequence("a", "a") == 1


def test_lcs_random_against_memoized_recursion():
    s = load_solution(LCS)
    rng = random.Random(4)

    def reference(a, b):
        @lru_cache(maxsize=None)
        def go(i, j):
            if i == len(a) or j == len(b):
                return 0
            if a[i] == b[j]:
                return 1 + go(i + 1, j + 1)
            return max(go(i + 1, j), go(i, j + 1))
        return go(0, 0)

    for _ in range(300):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(1, 9)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(1, 9)))
        assert s.longestCommonSubsequence(a, b) == reference(a, b)


def test_lcs_long_inputs_do_not_hit_recursion_limit():
    s = load_solution(LCS)
    assert s.longestCommonSubsequence("a" * 1000, "a" * 1000) == 1000


# ---------- 139. Word Break ----------

def test_word_break_examples():
    s = load_solution(WORD_BREAK)
    assert s.wordBreak("leetcode", ["leet", "code"]) is True
    assert s.wordBreak("applepenapple", ["apple", "pen"]) is True
    assert s.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False


def test_word_break_random_against_reference():
    s = load_solution(WORD_BREAK)
    rng = random.Random(5)

    def reference(text, words):
        @lru_cache(maxsize=None)
        def ok(i):
            if i == len(text):
                return True
            return any(text.startswith(w, i) and ok(i + len(w)) for w in words)
        return ok(0)

    for _ in range(400):
        words = list({"".join(rng.choice("ab") for _ in range(rng.randint(1, 3)))
                      for _ in range(rng.randint(1, 4))})
        text = "".join(rng.choice("ab") for _ in range(rng.randint(1, 12)))
        assert s.wordBreak(text, words) == reference(text, words), (text, words)
