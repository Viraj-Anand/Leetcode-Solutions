"""Tests for batch r65: 804, 806, 807, 808, 809, 811, 812, 813."""
import itertools
import random

from helpers import load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_804_unique_morse_code_words():
    s = sol("804-unique-morse-code-words", "unique-morse-code-words")
    assert s.uniqueMorseRepresentations(["gin", "zen", "gig", "msg"]) == 2
    assert s.uniqueMorseRepresentations(["a"]) == 1
    assert s.uniqueMorseRepresentations(["a", "b", "c"]) == 3


def test_806_number_of_lines_to_write_string():
    s = sol("806-number-of-lines-to-write-string", "number-of-lines-to-write-string")
    w = [10] * 26
    assert s.numberOfLines(w, "abcdefghijklmnopqrstuvwxyz") == [3, 60]
    w = [4, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
    assert s.numberOfLines(w, "bbbcccdddaaa") == [2, 4]
    assert s.numberOfLines([10] * 26, "a" * 10) == [1, 100]
    assert s.numberOfLines([10] * 26, "a" * 11) == [2, 10]


def test_807_max_increase_to_keep_city_skyline():
    s = sol("807-max-increase-to-keep-city-skyline", "max-increase-to-keep-city-skyline")
    assert s.maxIncreaseKeepingSkyline([[3, 0, 8, 4], [2, 4, 5, 7], [9, 2, 6, 3], [0, 3, 1, 0]]) == 35
    assert s.maxIncreaseKeepingSkyline([[0, 0, 0], [0, 0, 0], [0, 0, 0]]) == 0
    assert s.maxIncreaseKeepingSkyline([[5, 1], [1, 5]]) == 8


def _soup(n):
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def f(a, b):
        if a <= 0 and b <= 0:
            return 0.5
        if a <= 0:
            return 1.0
        if b <= 0:
            return 0.0
        return sum(f(a - x, b - y) for x, y in ((100, 0), (75, 25), (50, 50), (25, 75))) / 4

    return f(n, n)


def test_808_soup_servings():
    s = sol("808-soup-servings", "soup-servings")
    assert abs(s.soupServings(50) - 0.625) < 1e-5
    assert abs(s.soupServings(100) - 0.71875) < 1e-5
    assert s.soupServings(0) == 0.5
    assert abs(s.soupServings(10**9) - 1.0) < 1e-5
    for n in (1, 24, 25, 26, 75, 300, 1000, 3000):
        assert abs(s.soupServings(n) - _soup(n)) < 1e-5


def test_809_expressive_words():
    s = sol("809-expressive-words", "expressive-words")
    assert s.expressiveWords("heeellooo", ["hello", "hi", "helo"]) == 1
    assert s.expressiveWords("zzzzzyyyyy", ["zzyy", "zy", "zyy"]) == 3
    assert s.expressiveWords("aaa", ["aaaa"]) == 0
    assert s.expressiveWords("aabb", ["aab"]) == 0  # group of 2 cannot be stretched
    assert s.expressiveWords("abc", ["abcd", "ab"]) == 0


def test_811_subdomain_visit_count():
    s = sol("811-subdomain-visit-count", "subdomain-visit-count")
    assert sorted(s.subdomainVisits(["9001 discuss.leetcode.com"])) == sorted(
        ["9001 leetcode.com", "9001 discuss.leetcode.com", "9001 com"])
    got = s.subdomainVisits(["900 google.mail.com", "50 yahoo.com", "1 intel.mail.com", "5 wiki.org"])
    assert sorted(got) == sorted(["901 mail.com", "50 yahoo.com", "951 com", "900 google.mail.com",
                                  "5 wiki.org", "5 org", "1 intel.mail.com"])


def test_812_largest_triangle_area():
    s = sol("812-largest-triangle-area", "largest-triangle-area")
    assert abs(s.largestTriangleArea([[0, 0], [0, 1], [1, 0], [0, 2], [2, 0]]) - 2.0) < 1e-5
    assert abs(s.largestTriangleArea([[1, 0], [0, 0], [0, 1]]) - 0.5) < 1e-5
    assert s.largestTriangleArea([[0, 0], [1, 1], [2, 2]]) == 0


def _best_avg(nums, k):
    n = len(nums)
    best = 0.0
    for parts in range(1, min(k, n) + 1):
        for cuts in itertools.combinations(range(1, n), parts - 1):
            b = (0, *cuts, n)
            best = max(best, sum(sum(nums[b[i]:b[i + 1]]) / (b[i + 1] - b[i]) for i in range(parts)))
    return best


def test_813_largest_sum_of_averages():
    s = sol("813-largest-sum-of-averages", "largest-sum-of-averages")
    assert abs(s.largestSumOfAverages([9, 1, 2, 3, 9], 3) - 20.0) < 1e-6
    assert abs(s.largestSumOfAverages([1, 2, 3, 4, 5, 6, 7], 4) - 20.5) < 1e-6
    assert abs(s.largestSumOfAverages([5], 1) - 5.0) < 1e-6
    rnd = random.Random(7)
    for _ in range(60):
        n = rnd.randint(1, 8)
        nums = [rnd.randint(1, 20) for _ in range(n)]
        k = rnd.randint(1, n)
        assert abs(s.largestSumOfAverages(nums, k) - _best_avg(nums, k)) < 1e-6
