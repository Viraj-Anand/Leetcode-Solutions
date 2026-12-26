"""Tests for 33, 39, 46, 55, 62, 74, 704, 739."""

import bisect
import itertools
import random
from math import comb

from helpers import load_solution


def test_search_rotated():
    sol = load_solution("33-search-in-rotated-sorted-array/search-in-rotated-sorted-array.py")
    assert sol.search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert sol.search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert sol.search([1], 0) == -1
    assert sol.search([1], 1) == 0
    assert sol.search([3, 1], 1) == 1
    rng = random.Random(1)
    for _ in range(200):
        base = sorted(rng.sample(range(-50, 50), rng.randint(1, 15)))
        k = rng.randint(0, len(base) - 1)
        nums = base[k:] + base[:k]
        for t in range(-52, 52, 3):
            exp = nums.index(t) if t in nums else -1
            assert sol.search(nums, t) == exp


def test_combination_sum():
    sol = load_solution("39-combination-sum/combination-sum.py")
    norm = lambda r: sorted(sorted(c) for c in r)
    assert norm(sol.combinationSum([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]
    assert norm(sol.combinationSum([2, 3, 5], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    assert sol.combinationSum([2], 1) == []
    assert norm(sol.combinationSum([7, 3, 2], 7)) == [[2, 2, 3], [7]]


def test_permute():
    sol = load_solution("46-permutations/permutations.py")
    assert sorted(sol.permute([1, 2, 3])) == sorted(map(list, itertools.permutations([1, 2, 3])))
    assert sorted(sol.permute([0, 1])) == [[0, 1], [1, 0]]
    assert sol.permute([1]) == [[1]]
    assert len(sol.permute([-1, 0, 5, 9, 2, 3])) == 720


def test_can_jump():
    sol = load_solution("55-jump-game/jump-game.py")
    assert sol.canJump([2, 3, 1, 1, 4]) is True
    assert sol.canJump([3, 2, 1, 0, 4]) is False
    assert sol.canJump([0]) is True
    assert sol.canJump([0, 1]) is False
    assert sol.canJump([1, 0, 0]) is False
    assert sol.canJump([5, 0, 0, 0, 0]) is True


def test_unique_paths():
    sol = load_solution("62-unique-paths/unique-paths.py")
    assert sol.uniquePaths(3, 7) == 28
    assert sol.uniquePaths(3, 2) == 3
    assert sol.uniquePaths(1, 1) == 1
    assert sol.uniquePaths(1, 10) == 1
    assert sol.uniquePaths(10, 10) == comb(18, 9)


def test_search_matrix():
    sol = load_solution("74-search-a-2d-matrix/search-a-2d-matrix.py")
    m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert sol.searchMatrix(m, 3) is True
    assert sol.searchMatrix(m, 13) is False
    assert sol.searchMatrix(m, 60) is True
    assert sol.searchMatrix(m, 0) is False
    assert sol.searchMatrix([[1]], 1) is True
    assert sol.searchMatrix([[1]], 2) is False
    assert sol.searchMatrix([[]], 1) is False


def test_binary_search():
    sol = load_solution("704-binary-search/binary-search.py")
    assert sol.search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert sol.search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert sol.search([5], 5) == 0
    assert sol.search([5], -5) == -1
    rng = random.Random(7)
    for _ in range(100):
        nums = sorted(rng.sample(range(-30, 30), rng.randint(1, 20)))
        t = rng.randint(-31, 31)
        i = bisect.bisect_left(nums, t)
        assert sol.search(nums, t) == (i if i < len(nums) and nums[i] == t else -1)


def test_daily_temperatures():
    sol = load_solution("739-daily-temperatures/daily-temperatures.py")
    assert sol.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert sol.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert sol.dailyTemperatures([30, 60, 90]) == [1, 1, 0]
    assert sol.dailyTemperatures([50, 50, 50]) == [0, 0, 0]
    assert sol.dailyTemperatures([90, 80, 70]) == [0, 0, 0]
    rng = random.Random(3)
    for _ in range(100):
        t = [rng.randint(30, 100) for _ in range(rng.randint(1, 30))]
        exp = [next((j - i for j in range(i + 1, len(t)) if t[j] > t[i]), 0) for i in range(len(t))]
        assert sol.dailyTemperatures(t) == exp
