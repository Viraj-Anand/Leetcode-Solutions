"""Tests for the classic problems: 3, 11, 15, 20, 49, 53, 198, 242."""

import pytest

from helpers import load_solution


def test_length_of_longest_substring():
    sol = load_solution("3-longest-substring-without-repeating-characters/longest-substring-without-repeating-characters.py")
    assert sol.lengthOfLongestSubstring("abcabcbb") == 3
    assert sol.lengthOfLongestSubstring("bbbbb") == 1
    assert sol.lengthOfLongestSubstring("pwwkew") == 3
    assert sol.lengthOfLongestSubstring("abba") == 2
    assert sol.lengthOfLongestSubstring("") == 0


def test_max_area():
    sol = load_solution("11-container-with-most-water/container-with-most-water.py")
    assert sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert sol.maxArea([1, 1]) == 1
    assert sol.maxArea([0, 0]) == 0


def _norm(triplets):
    return sorted(sorted(t) for t in triplets)


def test_three_sum():
    sol = load_solution("15-3sum/3sum.py")
    assert _norm(sol.threeSum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert sol.threeSum([0, 1, 1]) == []
    assert sol.threeSum([0, 0, 0]) == [[0, 0, 0]]
    assert sol.threeSum([0, 0, 0, 0]) == [[0, 0, 0]]


def test_is_valid_parentheses():
    sol = load_solution("20-valid-parentheses/valid-parentheses.py")
    assert sol.isValid("()[]{}") is True
    assert sol.isValid("{[]}") is True
    assert sol.isValid("(]") is False
    assert sol.isValid("]") is False
    assert sol.isValid("([)]") is False
    assert sol.isValid("((") is False


def test_group_anagrams():
    sol = load_solution("49-group-anagrams/group-anagrams.py")
    out = sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(g) for g in out) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert sol.groupAnagrams([""]) == [[""]]
    assert sol.groupAnagrams(["a"]) == [["a"]]


def test_max_sub_array():
    sol = load_solution("53-maximum-subarray/maximum-subarray.py")
    assert sol.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert sol.maxSubArray([1]) == 1
    assert sol.maxSubArray([-3, -1, -2]) == -1
    assert sol.maxSubArray([5, 4, -1, 7, 8]) == 23


def test_rob():
    sol = load_solution("198-house-robber/house-robber.py")
    assert sol.rob([1, 2, 3, 1]) == 4
    assert sol.rob([2, 7, 9, 3, 1]) == 12
    assert sol.rob([5]) == 5
    assert sol.rob([2, 1]) == 2


def test_is_anagram():
    sol = load_solution("242-valid-anagram/valid-anagram.py")
    assert sol.isAnagram("anagram", "nagaram") is True
    assert sol.isAnagram("rat", "car") is False
    assert sol.isAnagram("ab", "a") is False
    assert sol.isAnagram("aab", "abb") is False
