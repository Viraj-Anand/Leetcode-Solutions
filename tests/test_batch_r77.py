"""Tests for batch r77: 902, 907, 909, 910, 911, 914, 915, 916."""
import random
from itertools import product

from helpers import load_solution


def sol(folder, slug, class_name="Solution"):
    return load_solution(f"{folder}/{slug}.py", class_name=class_name)


# ---------- 902 ----------
def test_digit_set_examples():
    f = sol("902-numbers-at-most-n-given-digit-set", "numbers-at-most-n-given-digit-set").atMostNGivenDigitSet
    assert f(["1", "3", "5", "7"], 100) == 20
    assert f(["1", "4", "9"], 1000000000) == 29523
    assert f(["7"], 8) == 1


def test_digit_set_brute():
    f = sol("902-numbers-at-most-n-given-digit-set", "numbers-at-most-n-given-digit-set").atMostNGivenDigitSet
    rng = random.Random(2)
    for _ in range(200):
        digits = sorted(rng.sample("123456789", rng.randint(1, 5)))
        n = rng.randint(1, 5000)
        want = sum(1 for L in range(1, 6) for t in product(digits, repeat=L) if int("".join(t)) <= n)
        assert f(digits, n) == want


# ---------- 907 ----------
def test_subarray_mins():
    f = sol("907-sum-of-subarray-minimums", "sum-of-subarray-minimums").sumSubarrayMins
    assert f([3, 1, 2, 4]) == 17
    assert f([11, 81, 94, 43, 3]) == 444
    rng = random.Random(3)
    for _ in range(200):
        a = [rng.randint(1, 6) for _ in range(rng.randint(1, 12))]
        want = sum(min(a[i:j]) for i in range(len(a)) for j in range(i + 1, len(a) + 1))
        assert f(a) == want % (10 ** 9 + 7)


# ---------- 909 ----------
def test_snakes_and_ladders():
    f = sol("909-snakes-and-ladders", "snakes-and-ladders").snakesAndLadders
    b = [[-1, -1, -1, -1, -1, -1], [-1, -1, -1, -1, -1, -1], [-1, -1, -1, -1, -1, -1],
         [-1, 35, -1, -1, 13, -1], [-1, -1, -1, -1, -1, -1], [-1, 15, -1, -1, -1, -1]]
    assert f(b) == 4
    assert f([[-1, -1], [-1, 3]]) == 1
    assert f([[1, 1, -1], [1, 1, 1], [-1, 1, 1]]) == -1


# ---------- 910 ----------
def test_smallest_range_ii():
    f = sol("910-smallest-range-ii", "smallest-range-ii").smallestRangeII
    assert f([1], 0) == 0
    assert f([0, 10], 2) == 6
    assert f([1, 3, 6], 3) == 3
    rng = random.Random(4)
    for _ in range(200):
        a = [rng.randint(0, 20) for _ in range(rng.randint(1, 8))]
        k = rng.randint(0, 10)
        want = min(max(b) - min(b) for b in
                   ([x + (k if m >> i & 1 else -k) for i, x in enumerate(a)] for m in range(1 << len(a))))
        assert f(a, k) == want


# ---------- 911 ----------
def test_online_election():
    s = load_solution("911-online-election/online-election.py", [0, 1, 1, 0, 0, 1, 0],
                      [0, 5, 10, 15, 20, 25, 30], class_name="TopVotedCandidate")
    assert [s.q(t) for t in (3, 12, 25, 15, 24, 8)] == [0, 1, 1, 0, 0, 1]
    assert s.q(100) == 0


# ---------- 914 ----------
def test_deck_groups():
    f = sol("914-x-of-a-kind-in-a-deck-of-cards", "x-of-a-kind-in-a-deck-of-cards").hasGroupsSizeX
    assert f([1, 2, 3, 4, 4, 3, 2, 1])
    assert not f([1, 1, 1, 2, 2, 2, 3, 3])
    assert not f([1])
    assert f([1, 1])
    assert f([1, 1, 1, 1, 2, 2, 2, 2, 2, 2])


# ---------- 915 ----------
def test_partition_disjoint():
    f = sol("915-partition-array-into-disjoint-intervals", "partition-array-into-disjoint-intervals").partitionDisjoint
    assert f([5, 0, 3, 8, 6]) == 3
    assert f([1, 1, 1, 0, 6, 12]) == 4
    rng = random.Random(5)
    for _ in range(200):
        a = [rng.randint(0, 8) for _ in range(rng.randint(2, 10))]
        want = next((i for i in range(1, len(a)) if max(a[:i]) <= min(a[i:])), None)
        if want is not None:
            assert f(a) == want


# ---------- 916 ----------
def test_word_subsets():
    f = sol("916-word-subsets", "word-subsets").wordSubsets
    w1 = ["amazon", "apple", "facebook", "google", "leetcode"]
    assert f(w1, ["e", "o"]) == ["facebook", "google", "leetcode"]
    assert f(w1, ["l", "e"]) == ["apple", "google", "leetcode"]
    assert f(w1, ["ec", "oc", "ceo"]) == ["facebook", "leetcode"]
    assert f(["aa", "a"], ["aa"]) == ["aa"]
