import random

from helpers import load_solution

PATH = "560-subarray-sum-equals-k/subarray-sum-equals-k.py"


def brute(nums, k):
    return sum(1 for i in range(len(nums)) for j in range(i, len(nums)) if sum(nums[i:j + 1]) == k)


def test_examples():
    sol = load_solution(PATH)
    assert sol.subarraySum([1, 1, 1], 2) == 2
    assert sol.subarraySum([1, 2, 3], 3) == 2


def test_negatives_and_zeros():
    sol = load_solution(PATH)
    assert sol.subarraySum([1, -1, 0], 0) == 3
    assert sol.subarraySum([0, 0, 0], 0) == 6
    assert sol.subarraySum([-1, -1, 1], 0) == 1
    assert sol.subarraySum([], 0) == 0
    assert sol.subarraySum([5], 5) == 1
    assert sol.subarraySum([5], 4) == 0


def test_matches_brute_force():
    sol = load_solution(PATH)
    rng = random.Random(1)
    for _ in range(200):
        nums = [rng.randint(-3, 3) for _ in range(rng.randint(1, 12))]
        k = rng.randint(-4, 4)
        assert sol.subarraySum(nums, k) == brute(nums, k)
