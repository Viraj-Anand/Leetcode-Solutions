"""Tests for 4, 7, 9, 13, 14, 26, 35, 66."""

import random
import statistics

from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_median_of_two_sorted_arrays():
    s = _sol("4-median-of-two-sorted-arrays", "median-of-two-sorted-arrays")
    assert s.findMedianSortedArrays([1, 3], [2]) == 2.0
    assert s.findMedianSortedArrays([1, 2], [3, 4]) == 2.5
    assert s.findMedianSortedArrays([], [1]) == 1.0
    assert s.findMedianSortedArrays([2], []) == 2.0
    assert s.findMedianSortedArrays([0, 0], [0, 0]) == 0.0
    assert s.findMedianSortedArrays([1, 2], [10, 11]) == 6.0
    rng = random.Random(4)
    for _ in range(500):
        a = sorted(rng.randint(-20, 20) for _ in range(rng.randint(0, 8)))
        b = sorted(rng.randint(-20, 20) for _ in range(rng.randint(0, 8)))
        if not a and not b:
            continue
        assert s.findMedianSortedArrays(a, b) == statistics.median(a + b)


def test_reverse_integer():
    s = _sol("7-reverse-integer", "reverse-integer")
    assert s.reverse(123) == 321
    assert s.reverse(-123) == -321
    assert s.reverse(120) == 21
    assert s.reverse(0) == 0
    assert s.reverse(1534236469) == 0  # overflows
    assert s.reverse(-1563847412) == 0
    assert s.reverse(2**31 - 1) == 0
    assert s.reverse(-(2**31)) == 0
    assert s.reverse(1463847412) == 2147483641  # largest in-range result


def test_palindrome_number():
    s = _sol("9-palindrome-number", "palindrome-number")
    for x in (0, 1, 9, 11, 121, 1221, 12321, 2147447412):
        assert s.isPalindrome(x) is True
    for x in (-121, 10, 100, 123, 1000021, -1, 12345):
        assert s.isPalindrome(x) is False
    for x in range(-50, 5000):
        assert s.isPalindrome(x) == (str(x) == str(x)[::-1])


def test_roman_to_integer():
    s = _sol("13-roman-to-integer", "roman-to-integer")
    assert s.romanToInt("III") == 3
    assert s.romanToInt("LVIII") == 58
    assert s.romanToInt("MCMXCIV") == 1994
    assert s.romanToInt("IV") == 4
    assert s.romanToInt("IX") == 9
    assert s.romanToInt("XL") == 40
    assert s.romanToInt("CM") == 900
    assert s.romanToInt("MMMCMXCIX") == 3999

    def to_roman(n):
        out = ""
        for v, r in [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
                     (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
            while n >= v:
                out += r
                n -= v
        return out

    for n in range(1, 4000):
        assert s.romanToInt(to_roman(n)) == n


def test_longest_common_prefix():
    s = _sol("14-longest-common-prefix", "longest-common-prefix")
    assert s.longestCommonPrefix(["flower", "flow", "flight"]) == "fl"
    assert s.longestCommonPrefix(["dog", "racecar", "car"]) == ""
    assert s.longestCommonPrefix(["alone"]) == "alone"
    assert s.longestCommonPrefix([]) == ""
    assert s.longestCommonPrefix(["", "abc"]) == ""
    assert s.longestCommonPrefix(["abc", "abc"]) == "abc"
    assert s.longestCommonPrefix(["ab", "abc", "abcd"]) == "ab"


def test_remove_duplicates_from_sorted_array():
    s = _sol("26-remove-duplicates-from-sorted-array", "remove-duplicates-from-sorted-array")
    for nums in ([1, 1, 2], [0, 0, 1, 1, 1, 2, 2, 3, 3, 4], [1], [1, 2, 3], [5, 5, 5, 5], [-3, -3, 0, 0, 7]):
        expected = sorted(set(nums))
        arr = nums[:]
        k = s.removeDuplicates(arr)
        assert k == len(expected)
        assert arr[:k] == expected


def test_search_insert_position():
    s = _sol("35-search-insert-position", "search-insert-position")
    assert s.searchInsert([1, 3, 5, 6], 5) == 2
    assert s.searchInsert([1, 3, 5, 6], 2) == 1
    assert s.searchInsert([1, 3, 5, 6], 7) == 4
    assert s.searchInsert([1, 3, 5, 6], 0) == 0
    assert s.searchInsert([1], 1) == 0
    assert s.searchInsert([1], 2) == 1
    nums = [-5, -2, 0, 3, 8, 12]
    for t in range(-8, 15):
        assert s.searchInsert(nums, t) == sum(1 for x in nums if x < t)


def test_plus_one():
    s = _sol("66-plus-one", "plus-one")
    assert s.plusOne([1, 2, 3]) == [1, 2, 4]
    assert s.plusOne([4, 3, 2, 1]) == [4, 3, 2, 2]
    assert s.plusOne([9]) == [1, 0]
    assert s.plusOne([9, 9, 9]) == [1, 0, 0, 0]
    assert s.plusOne([1, 9, 9]) == [2, 0, 0]
    assert s.plusOne([0]) == [1]
    for n in range(0, 1200):
        assert s.plusOne([int(c) for c in str(n)]) == [int(c) for c in str(n + 1)]
