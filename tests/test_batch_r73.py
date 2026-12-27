"""Tests for batch r73: 869, 870, 871, 872, 873, 875, 878."""
import random
from itertools import permutations

from helpers import build_tree, load_solution


def sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_869_reordered_power_of_2():
    s = sol("869-reordered-power-of-2", "reordered-power-of-2")
    assert s.reorderedPowerOf2(1) is True
    assert s.reorderedPowerOf2(10) is False
    assert s.reorderedPowerOf2(46) is True
    assert s.reorderedPowerOf2(1000000000) is False
    pows = {1 << i for i in range(30)}
    rng = random.Random(869)
    for _ in range(200):
        n = rng.randint(1, 9999)
        brute = any(
            p[0] != "0" and int("".join(p)) in pows for p in set(permutations(str(n)))
        )
        assert s.reorderedPowerOf2(n) == brute


def test_870_advantage_shuffle():
    s = sol("870-advantage-shuffle", "advantage-shuffle")

    def adv(a, b):
        return sum(x > y for x, y in zip(a, b))

    a, b = [2, 7, 11, 15], [1, 10, 4, 11]
    assert adv(s.advantageCount(a, b), b) == 4
    a, b = [12, 24, 8, 32], [13, 25, 32, 11]
    assert adv(s.advantageCount(a, b), b) == 3
    rng = random.Random(870)
    for _ in range(200):
        n = rng.randint(1, 6)
        a = [rng.randint(0, 10) for _ in range(n)]
        b = [rng.randint(0, 10) for _ in range(n)]
        res = s.advantageCount(a, b)
        assert sorted(res) == sorted(a)
        assert adv(res, b) == max(adv(p, b) for p in permutations(a))


def test_871_minimum_number_of_refueling_stops():
    s = sol("871-minimum-number-of-refueling-stops", "minimum-number-of-refueling-stops")
    assert s.minRefuelStops(1, 1, []) == 0
    assert s.minRefuelStops(100, 1, [[10, 100]]) == -1
    assert s.minRefuelStops(100, 10, [[10, 60], [20, 30], [30, 30], [60, 40]]) == 2

    def brute(target, fuel, stations):
        best = -1
        n = len(stations)
        for mask in range(1 << n):
            f, pos, ok, cnt = fuel, 0, True, 0
            for i in range(n):
                if mask >> i & 1:
                    f -= stations[i][0] - pos
                    if f < 0:
                        ok = False
                        break
                    pos = stations[i][0]
                    f += stations[i][1]
                    cnt += 1
            if ok and f >= target - pos and (best == -1 or cnt < best):
                best = cnt
        return best

    rng = random.Random(871)
    for _ in range(200):
        n = rng.randint(0, 6)
        pos = sorted(rng.sample(range(1, 30), n))
        st = [[p, rng.randint(1, 15)] for p in pos]
        target = rng.randint(max(pos, default=0) + 1, 35)
        fuel = rng.randint(1, 15)
        assert s.minRefuelStops(target, fuel, st) == brute(target, fuel, st)


def test_872_leaf_similar_trees():
    s = sol("872-leaf-similar-trees", "leaf-similar-trees")
    r1 = build_tree([3, 5, 1, 6, 2, 9, 8, None, None, 7, 4])
    r2 = build_tree([3, 5, 1, 6, 7, 4, 2, None, None, None, None, None, None, 9, 8])
    assert s.leafSimilar(r1, r2) is True
    assert s.leafSimilar(build_tree([1, 2, 3]), build_tree([1, 3, 2])) is False
    assert s.leafSimilar(build_tree([1]), build_tree([1])) is True
    assert s.leafSimilar(build_tree([1]), build_tree([2])) is False
    assert s.leafSimilar(build_tree([1, 2]), build_tree([1, None, 2])) is True


def test_873_length_of_longest_fibonacci_subsequence():
    s = sol("873-length-of-longest-fibonacci-subsequence", "length-of-longest-fibonacci-subsequence")
    assert s.lenLongestFibSubseq([1, 2, 3, 4, 5, 6, 7, 8]) == 5
    assert s.lenLongestFibSubseq([1, 3, 7, 11, 12, 14, 18]) == 3
    assert s.lenLongestFibSubseq([1, 4, 10]) == 0

    def brute(arr):
        vals = set(arr)
        best = 0
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                a, b, c = arr[i], arr[j], 2
                while a + b in vals:
                    a, b, c = b, a + b, c + 1
                if c >= 3:
                    best = max(best, c)
        return best

    rng = random.Random(873)
    for _ in range(200):
        arr = sorted(rng.sample(range(1, 60), rng.randint(3, 15)))
        assert s.lenLongestFibSubseq(arr) == brute(arr)


def test_875_koko_eating_bananas():
    s = sol("875-koko-eating-bananas", "koko-eating-bananas")
    assert s.minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    assert s.minEatingSpeed([10**9], 10**9) == 1
    rng = random.Random(875)
    for _ in range(200):
        piles = [rng.randint(1, 30) for _ in range(rng.randint(1, 6))]
        h = rng.randint(len(piles), 40)
        k = next(k for k in range(1, 31) if sum(-(-p // k) for p in piles) <= h)
        assert s.minEatingSpeed(piles, h) == k


def test_876_middle_of_the_linked_list_existing():
    from helpers import build_list, list_to_values

    s = sol("908-middle-of-the-linked-list", "middle-of-the-linked-list")
    assert list_to_values(s.middleNode(build_list([1, 2, 3, 4, 5]))) == [3, 4, 5]
    assert list_to_values(s.middleNode(build_list([1, 2, 3, 4, 5, 6]))) == [4, 5, 6]


def test_878_nth_magical_number():
    s = sol("878-nth-magical-number", "nth-magical-number")
    assert s.nthMagicalNumber(1, 2, 3) == 2
    assert s.nthMagicalNumber(4, 2, 3) == 6
    assert s.nthMagicalNumber(10**9, 40000, 40000) == 999720007
    rng = random.Random(878)
    for _ in range(200):
        n, a, b = rng.randint(1, 30), rng.randint(2, 12), rng.randint(2, 12)
        got, x = 0, 0
        while got < n:
            x += 1
            got += x % a == 0 or x % b == 0
        assert s.nthMagicalNumber(n, a, b) == x % (10**9 + 7)
