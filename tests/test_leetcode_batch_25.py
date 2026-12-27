"""Tests for 6, 25, 29, 32, 38, 40, 41, 50."""
import itertools
import random

from helpers import build_list, list_to_values, load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_zigzag_examples():
    s = _sol("6-zigzag-conversion", "zigzag-conversion")
    assert s.convert("PAYPALISHIRING", 3) == "PAHNAPLSIIGYIR"
    assert s.convert("PAYPALISHIRING", 4) == "PINALSIGYAHRPI"
    assert s.convert("A", 1) == "A"
    assert s.convert("AB", 5) == "AB"


def test_zigzag_vs_reference():
    s = _sol("6-zigzag-conversion", "zigzag-conversion")
    rng = random.Random(6)
    for _ in range(200):
        text = "".join(rng.choice("abcXYZ,.") for _ in range(rng.randint(1, 40)))
        rows = rng.randint(1, 10)
        if rows == 1:
            expected = text
        else:
            cycle = 2 * rows - 2
            expected = "".join(
                text[i] for r in range(rows) for i in range(len(text))
                if i % cycle == r or i % cycle == cycle - r
            )
        assert s.convert(text, rows) == expected


def test_reverse_k_group():
    s = _sol("25-reverse-nodes-in-k-group", "reverse-nodes-in-k-group")
    assert list_to_values(s.reverseKGroup(build_list([1, 2, 3, 4, 5]), 2)) == [2, 1, 4, 3, 5]
    assert list_to_values(s.reverseKGroup(build_list([1, 2, 3, 4, 5]), 3)) == [3, 2, 1, 4, 5]
    assert list_to_values(s.reverseKGroup(build_list([1, 2, 3]), 1)) == [1, 2, 3]
    assert list_to_values(s.reverseKGroup(build_list([1, 2, 3]), 3)) == [3, 2, 1]


def test_reverse_k_group_random():
    s = _sol("25-reverse-nodes-in-k-group", "reverse-nodes-in-k-group")
    rng = random.Random(25)
    for _ in range(200):
        n = rng.randint(1, 30)
        k = rng.randint(1, n)
        vals = [rng.randint(0, 1000) for _ in range(n)]
        expected = []
        for i in range(0, n, k):
            chunk = vals[i:i + k]
            expected += chunk[::-1] if len(chunk) == k else chunk
        assert list_to_values(s.reverseKGroup(build_list(vals), k)) == expected


def test_divide_examples():
    s = _sol("29-divide-two-integers", "divide-two-integers")
    assert s.divide(10, 3) == 3
    assert s.divide(7, -3) == -2
    assert s.divide(-2**31, -1) == 2**31 - 1
    assert s.divide(-2**31, 1) == -2**31
    assert s.divide(0, 5) == 0
    assert s.divide(1, 1) == 1


def test_divide_random():
    s = _sol("29-divide-two-integers", "divide-two-integers")
    rng = random.Random(29)
    for _ in range(1000):
        a = rng.randint(-2**31, 2**31 - 1)
        b = rng.choice([-1, 1, rng.randint(-2**31, 2**31 - 1), rng.randint(-50, 50)]) or 1
        q = abs(a) // abs(b)
        q = -q if (a < 0) != (b < 0) else q
        assert s.divide(a, b) == max(-2**31, min(2**31 - 1, q))


def test_longest_valid_parentheses():
    s = _sol("32-longest-valid-parentheses", "longest-valid-parentheses")
    assert s.longestValidParentheses("(()") == 2
    assert s.longestValidParentheses(")()())") == 4
    assert s.longestValidParentheses("") == 0
    assert s.longestValidParentheses("()(()") == 2


def test_longest_valid_parentheses_brute():
    s = _sol("32-longest-valid-parentheses", "longest-valid-parentheses")

    def valid(t):
        bal = 0
        for c in t:
            bal += 1 if c == "(" else -1
            if bal < 0:
                return False
        return bal == 0

    for n in range(0, 11):
        for t in itertools.product("()", repeat=n):
            t = "".join(t)
            best = max((j - i for i in range(n) for j in range(i + 2, n + 1, 2) if valid(t[i:j])), default=0)
            assert s.longestValidParentheses(t) == best, t


def test_count_and_say():
    s = _sol("38-count-and-say", "count-and-say")
    assert [s.countAndSay(i) for i in range(1, 7)] == ["1", "11", "21", "1211", "111221", "312211"]
    assert len(s.countAndSay(30)) == 4462


def test_combination_sum_ii_examples():
    s = _sol("40-combination-sum-ii", "combination-sum-ii")
    assert sorted(s.combinationSum2([10, 1, 2, 7, 6, 1, 5], 8)) == [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    assert sorted(s.combinationSum2([2, 5, 2, 1, 2], 5)) == [[1, 2, 2], [5]]
    assert s.combinationSum2([3], 1) == []


def test_combination_sum_ii_brute():
    s = _sol("40-combination-sum-ii", "combination-sum-ii")
    rng = random.Random(40)
    for _ in range(150):
        nums = [rng.randint(1, 10) for _ in range(rng.randint(1, 10))]
        target = rng.randint(1, 20)
        expected = {
            tuple(sorted(c)) for r in range(1, len(nums) + 1)
            for c in itertools.combinations(nums, r) if sum(c) == target
        }
        got = [tuple(c) for c in s.combinationSum2(list(nums), target)]
        assert len(got) == len(set(got))
        assert set(got) == expected


def test_first_missing_positive():
    s = _sol("41-first-missing-positive", "first-missing-positive")
    assert s.firstMissingPositive([1, 2, 0]) == 3
    assert s.firstMissingPositive([3, 4, -1, 1]) == 2
    assert s.firstMissingPositive([7, 8, 9, 11, 12]) == 1
    assert s.firstMissingPositive([1, 1]) == 2
    assert s.firstMissingPositive([1]) == 2


def test_first_missing_positive_random():
    s = _sol("41-first-missing-positive", "first-missing-positive")
    rng = random.Random(41)
    for _ in range(500):
        nums = [rng.randint(-3, 12) for _ in range(rng.randint(1, 12))]
        seen = set(nums)
        expected = next(i for i in range(1, len(nums) + 2) if i not in seen)
        assert s.firstMissingPositive(list(nums)) == expected


def test_pow():
    s = _sol("50-powx-n", "powx-n")
    assert abs(s.myPow(2.0, 10) - 1024.0) < 1e-9
    assert abs(s.myPow(2.1, 3) - 9.261) < 1e-9
    assert abs(s.myPow(2.0, -2) - 0.25) < 1e-9
    assert s.myPow(5.0, 0) == 1.0
    assert s.myPow(1.0, -2**31) == 1.0
    assert s.myPow(-1.0, 2**31 - 1) == -1.0
    rng = random.Random(50)
    for _ in range(300):
        x = rng.uniform(0.5, 2.0)
        n = rng.randint(-30, 30)
        assert abs(s.myPow(x, n) - x ** n) <= 1e-9 * abs(x ** n)
