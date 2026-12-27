"""Tests for 334, 349, 415, 485, 541, 886, 912, 1049."""

import random
from itertools import product

from helpers import load_solution


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_increasing_triplet():
    s = _sol("334-increasing-triplet-subsequence", "increasing-triplet-subsequence")
    assert s.increasingTriplet([1, 2, 3, 4, 5]) is True
    assert s.increasingTriplet([5, 4, 3, 2, 1]) is False
    assert s.increasingTriplet([2, 1, 5, 0, 4, 6]) is True
    assert s.increasingTriplet([1, 1, 1]) is False
    assert s.increasingTriplet([1, 2]) is False
    assert s.increasingTriplet([20, 100, 10, 12, 5, 13]) is True
    rng = random.Random(334)
    for _ in range(300):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(1, 9))]
        n = len(nums)
        want = any(nums[i] < nums[j] < nums[k]
                   for i in range(n) for j in range(i + 1, n) for k in range(j + 1, n))
        assert s.increasingTriplet(nums) is want


def test_intersection_of_two_arrays():
    s = _sol("349-intersection-of-two-arrays", "intersection-of-two-arrays")
    assert sorted(s.intersection([1, 2, 2, 1], [2, 2])) == [2]
    assert sorted(s.intersection([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert s.intersection([1], [2]) == []
    rng = random.Random(349)
    for _ in range(100):
        a = [rng.randint(0, 8) for _ in range(rng.randint(1, 10))]
        b = [rng.randint(0, 8) for _ in range(rng.randint(1, 10))]
        got = s.intersection(a, b)
        assert len(got) == len(set(got))
        assert sorted(got) == sorted(set(a) & set(b))


def test_add_strings():
    s = _sol("415-add-strings", "add-strings")
    assert s.addStrings("11", "123") == "134"
    assert s.addStrings("456", "77") == "533"
    assert s.addStrings("0", "0") == "0"
    assert s.addStrings("999", "1") == "1000"
    big = "9" * 500
    assert s.addStrings(big, "1") == "1" + "0" * 500
    rng = random.Random(415)
    for _ in range(300):
        a, b = rng.randint(0, 10**12), rng.randint(0, 10**6)
        assert s.addStrings(str(a), str(b)) == str(a + b)


def test_max_consecutive_ones():
    s = _sol("485-max-consecutive-ones", "max-consecutive-ones")
    assert s.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]) == 3
    assert s.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]) == 2
    assert s.findMaxConsecutiveOnes([0]) == 0
    assert s.findMaxConsecutiveOnes([1, 1, 1]) == 3
    for bits in product([0, 1], repeat=8):
        want = max(len(r) for r in "".join(map(str, bits)).split("0"))
        assert s.findMaxConsecutiveOnes(list(bits)) == want


def test_reverse_string_ii():
    s = _sol("541-reverse-string-ii", "reverse-string-ii")
    assert s.reverseStr("abcdefg", 2) == "bacdfeg"
    assert s.reverseStr("abcd", 2) == "bacd"
    assert s.reverseStr("a", 5) == "a"
    assert s.reverseStr("abc", 5) == "cba"
    assert s.reverseStr("abcdef", 1) == "abcdef"
    rng = random.Random(541)
    for _ in range(200):
        text = "".join(rng.choice("abcdef") for _ in range(rng.randint(1, 20)))
        k = rng.randint(1, 8)
        want = "".join(text[i:i + 2 * k][:k][::-1] + text[i:i + 2 * k][k:]
                       for i in range(0, len(text), 2 * k))
        assert s.reverseStr(text, k) == want


def _bipartite_brute(n, dislikes):
    return any(all((mask >> (a - 1) & 1) != (mask >> (b - 1) & 1) for a, b in dislikes)
               for mask in range(1 << n))


def test_possible_bipartition():
    s = _sol("886-possible-bipartition", "possible-bipartition")
    assert s.possibleBipartition(4, [[1, 2], [1, 3], [2, 4]]) is True
    assert s.possibleBipartition(3, [[1, 2], [1, 3], [2, 3]]) is False
    assert s.possibleBipartition(5, [[1, 2], [2, 3], [3, 4], [4, 5], [1, 5]]) is False
    assert s.possibleBipartition(1, []) is True
    # disconnected components
    assert s.possibleBipartition(6, [[1, 2], [3, 4], [5, 6]]) is True
    rng = random.Random(886)
    for _ in range(200):
        n = rng.randint(1, 7)
        pairs = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]
        dislikes = [list(p) for p in pairs if rng.random() < 0.35]
        assert s.possibleBipartition(n, dislikes) is _bipartite_brute(n, dislikes)


def test_sort_an_array():
    s = _sol("912-sort-an-array", "sort-an-array")
    assert s.sortArray([5, 2, 3, 1]) == [1, 2, 3, 5]
    assert s.sortArray([5, 1, 1, 2, 0, 0]) == [0, 0, 1, 1, 2, 5]
    assert s.sortArray([1]) == [1]
    assert s.sortArray([]) == []
    assert s.sortArray([3, -1, -50000, 50000]) == [-50000, -1, 3, 50000]
    rng = random.Random(912)
    for _ in range(100):
        nums = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
        assert s.sortArray(list(nums)) == sorted(nums)
    big = [rng.randint(-50000, 50000) for _ in range(50000)]
    assert s.sortArray(list(big)) == sorted(big)


def test_last_stone_weight_ii():
    s = _sol("1049-last-stone-weight-ii", "last-stone-weight-ii")
    assert s.lastStoneWeightII([2, 7, 4, 1, 8, 1]) == 1
    assert s.lastStoneWeightII([31, 26, 33, 21, 40]) == 5
    assert s.lastStoneWeightII([1]) == 1
    assert s.lastStoneWeightII([5, 5]) == 0
    rng = random.Random(1049)
    for _ in range(200):
        stones = [rng.randint(1, 30) for _ in range(rng.randint(1, 10))]
        want = min(abs(sum(sg * x for sg, x in zip(signs, stones)))
                   for signs in product([1, -1], repeat=len(stones)))
        assert s.lastStoneWeightII(stones) == want
